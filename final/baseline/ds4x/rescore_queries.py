"""Replay the frozen baselines locally and compare strict and read-neutral scoring."""
import json
import os
from collections import Counter, defaultdict
from math import comb, prod
from pathlib import Path

from run import ARMS, BASE, OUT, REPO, SEEDS
os.environ.setdefault("TAU2_DATA_DIR", str(REPO / "data"))
os.environ.setdefault("LITELLM_LOCAL_MODEL_COST_MAP", "True")

from loguru import logger
from decision_guide import GROUNDED_TOOLS
from shards import read_task
from tau2.data_model.simulation import SimulationRun
from tau2.data_model.tasks import Task
from tau2.domains.banking_knowledge.environment import get_db
from tau2.domains.banking_knowledge.retrieval_toolkits import KnowledgeToolsWithKBSearch
from tau2.domains.banking_knowledge.tools import KnowledgeTools, KnowledgeUserTools
from tau2.environment.environment import Environment
from tau2.environment.toolkit import TOOL_TYPE_ATTR, ToolType
from tau2.evaluator.evaluator_action import ActionEvaluator
from tau2.evaluator.evaluator_env import EnvironmentEvaluator

TRAJECTORY_ONLY_TOOLS = {'wiki_source', 'wiki_search', 'wiki_read'} | GROUNDED_TOOLS
JOURNALS = {'agent_discoverable_tools': KnowledgeTools,
            'user_discoverable_tools': KnowledgeUserTools,
            'user_discoverable_tool_calls': KnowledgeUserTools}
MODES = ('official', 'extra_only', 'ignore_reads')


class ReplayEnvironment(Environment):
    def _has_tool(self, tool_name):
        return tool_name in TRAJECTORY_ONLY_TOOLS or super()._has_tool(tool_name)

    def _is_mutating_tool(self, tool_name):
        return tool_name not in TRAJECTORY_ONLY_TOOLS and super()._is_mutating_tool(tool_name)


def read_tool(owner, name):
    return getattr(getattr(owner, name, None), TOOL_TYPE_ATTR, None) == ToolType.READ


def read_action(action):
    name, args = action.name, action.arguments
    if name in ('unlock_discoverable_agent_tool', 'call_discoverable_agent_tool'):
        return read_tool(KnowledgeTools, args['agent_tool_name'])
    if name in ('give_discoverable_user_tool', 'call_discoverable_user_tool'):
        return read_tool(KnowledgeUserTools, args['discoverable_tool_name'])
    owner = KnowledgeUserTools if action.requestor == 'user' else KnowledgeToolsWithKBSearch
    return read_tool(owner, name) or name in TRAJECTORY_ONLY_TOOLS


def compare_states(actual, expected):
    # Both roles share the same transactional database in this domain.
    differences, reads = [], []
    for table in type(actual).model_fields:
        current, reference = getattr(actual, table), getattr(expected, table)
        if current == reference:
            continue
        if table not in JOURNALS:
            differences.append(table)
            continue
        assert current.notes == reference.notes
        for key in sorted(current.data.keys() | reference.data.keys()):
            a, e = current.data.get(key), reference.data.get(key)
            if a == e:
                continue
            records = [v for v in (a,e) if v is not None]
            if not all(read_tool(JOURNALS[table], v['tool_name']) for v in records):
                differences.append(table)
                continue
            kind = 'extra' if e is None else 'missing' if a is None else 'changed'
            reads.append(dict(table=table, tool=records[0]['tool_name'], difference=kind))
    return sorted(set(differences)), reads


def rescore(task, raw, *, include_ignore_reads=True):
    sim = SimulationRun.model_validate(raw)
    info = sim.reward_info
    assert info is not None and sim.termination_reason != 'infrastructure_error'
    if sim.termination_reason not in ('user_stop', 'agent_stop'):
        assert info.reward == 0 and not info.reward_breakdown
        row = dict(task=task.id, trial=sim.trial, seed=sim.seed, official=0,
                   extra_only=0, basis=[], read_log_differences=[],
                   other_db_differences=[], waived_missing_actions=[])
        if include_ignore_reads:
            row['ignore_reads'] = 0
        return row
    basis = {b.value for b in task.evaluation_criteria.reward_basis}
    scores = {k.value: int(v) for k,v in info.reward_breakdown.items()}
    assert basis == scores.keys() and prod(scores.values()) == info.reward
    reads, remaining, skipped = [], [], []
    extra, neutral = scores.copy(), scores.copy()
    if 'DB' in basis:
        environments = []
        def construct(**kwargs):
            db = get_db()
            # Replayed reads never need a search index. All mutations use official tools.
            env = ReplayEnvironment(domain_name='banking_knowledge', policy='',
                                    tools=KnowledgeToolsWithKBSearch(db, None),
                                    user_tools=KnowledgeUserTools(db))
            assert env.tools.db is env.user_tools.db
            environments.append(env)
            return env
        replay = EnvironmentEvaluator.calculate_reward(construct, task, sim.messages)
        assert replay.db_check == info.db_check and scores['DB'] == replay.db_check.db_match
        remaining, reads = compare_states(*(env.tools.db for env in environments))
        assert (not remaining and not reads) == bool(scores['DB'])
        extra['DB'] = int(not remaining and all(
            row["difference"] == "extra" and row["table"] == "agent_discoverable_tools"
            for row in reads
        ))
        neutral['DB'] = int(not remaining)
    if 'ACTION' in basis:
        checks = ActionEvaluator.calculate_reward(task, sim.messages).action_checks
        assert [c.action_match for c in checks] == [c.action_match for c in info.action_checks]
        assert scores['ACTION'] == all(c.action_match for c in checks)
        for c in checks:
            if include_ignore_reads and not c.action_match and read_action(c.action):
                skipped.append(dict(action=c.action.name,arguments=c.action.arguments))
        if include_ignore_reads:
            neutral['ACTION'] = int(all(c.action_match or read_action(c.action) for c in checks))
    if 'NL_ASSERTION' in basis:
        assert scores['NL_ASSERTION'] == prod(v.met for v in info.nl_assertions)
    row = dict(task=task.id, trial=sim.trial, seed=sim.seed, official=int(info.reward),
               extra_only=prod(extra.values()), ignore_reads=prod(neutral.values()),
               basis=sorted(basis), read_log_differences=reads, other_db_differences=remaining,
               waived_missing_actions=skipped)
    assert row['official'] <= row['extra_only'] <= row['ignore_reads']
    if not include_ignore_reads:
        del row['ignore_reads']
    return row


def summarize(rows,n, modes=MODES):
    by_task = defaultdict(list)
    for row in rows:
        by_task[row['task']].append(row)
    assert all(len(group)==len({r['seed'] for r in group})==n for group in by_task.values())
    summary = {}
    for mode in modes:
        counts = [sum(r[mode] for r in group) for group in by_task.values()]
        summary[mode] = dict(passes=sum(counts),episodes=len(rows),tasks=len(counts),
                             pass_power_pct={k:round(100*sum(comb(c,k) for c in counts)/(len(counts)*comb(n,k)),4)
                                             for k in range(1,n+1)})
    return summary


def main():
    logger.remove()
    verified = json.loads((OUT/'full-verified.json').read_bytes())
    assert len(verified)==97
    rows, pilot = [], []
    for tid, by_arm in sorted(verified.items()):
        for arm in ARMS:
            data, routes = read_task(tid,arm)
            task = Task.model_validate(data['tasks'][0])
            accepted = [s for s in data['simulations'] if s['termination_reason']!='infrastructure_error']
            assert sorted((s['trial'],s['seed']) for s in accepted)==list(enumerate(SEEDS))
            for sim in sorted(accepted,key=lambda s:s['trial']):
                row = rescore(task,sim)
                assert row['official']==by_arm[arm]['rewards'][sim['trial']]
                rows.append(dict(arm=arm,route=routes[sim['trial']],**row))
    assert len(rows)==776
    comparison = BASE/'runs/fullwiki-075/comparison.json'
    task = Task.model_validate_json((REPO/'data/tau2/domains/banking_knowledge/tasks/task_075.json').read_bytes())
    for r in json.loads(comparison.read_bytes())['rows']:
        sim = json.loads((comparison.parent/r['trajectory']).read_bytes())
        row = rescore(task,sim)
        assert (row['task'],row['seed'],row['official'])==(task.id,r['seed'],r['reward'])
        pilot.append(dict(arm=r['arm'],**row))
    assert len(pilot)==9
    result = dict(
        definitions={'official':'Recorded reward, strict basis reproduced offline using saved language verdicts.',
                     'extra_only':'Disregard surplus agent-side read-only tool log rows. User-side logs and all expected query logs/actions remain required.',
                     'ignore_reads':'Disregard read-only tool logs on both sides and read-only requirements in action scoring. Keep every business-state difference, non-read action and stored language verdict.'},
        full={arm:summarize([r for r in rows if r['arm']==arm],4) for arm in ARMS},
        paired_075={arm:summarize([r for r in pilot if r['arm']==arm],3) for arm in ('bm25','small','full')},
        baseline_rows=rows,paired_075_rows=pilot)
    path = OUT/'query-rescore.json'
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result['full'],indent=2))
    print('075:',result['paired_075'])


if __name__=='__main__':
    main()
