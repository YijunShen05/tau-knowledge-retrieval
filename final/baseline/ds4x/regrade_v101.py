"""Regrade the saved τ-Banking runs with the v1.0.1 evaluator."""

import argparse
import csv
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from math import comb, prod
from pathlib import Path
from unittest.mock import patch

from loguru import logger
from tau2.data_model.simulation import RewardInfo, SimulationRun
from tau2.data_model.tasks import RewardType
from tau2.evaluator.evaluator import EvaluationType, NLAssertionsEvaluator, evaluate_simulation
from tau2.registry import registry
from tau2.scripts.evaluate_trajectories import _build_eval_env_kwargs
from run import SEEDS
from shards import read_task


DOMAIN = "banking_knowledge"
RUNS = Path(__file__).resolve().parents[1] / "runs"
MIXED_BM25 = "Flash / GPT-5.2 (BM25)"
GROUPS = {
    "BM25": ("ds-flash-both-bm25-4x", "bm25"),
    "Wiki only": ("ds-flash-both-wiki-toolwiki-clarify-4x", "no_knowledge"),
    "BM25 + Wiki": ("ds-flash-both-bm25-wiki-toolwiki-clarify-4x", "bm25"),
    "Golden": ("ds-flash-both-golden-4x", "golden_retrieval"),
}


def saved_language_reward(simulation, task):
    checks = simulation.reward_info.nl_assertions or []
    expected = Counter(task.evaluation_criteria.nl_assertions or [])
    if Counter(check.nl_assertion for check in checks) != expected or not checks:
        raise ValueError("Saved language judgments are missing or the assertions changed")
    reward = prod(check.met for check in checks)
    if simulation.reward_info.reward_breakdown[RewardType.NL_ASSERTION] != reward:
        raise ValueError("Saved language judgments do not match the stored reward")
    return RewardInfo(
        reward=reward,
        nl_assertions=checks,
        reward_breakdown={RewardType.NL_ASSERTION: reward},
    )


def saved_simulations(group, task_ids):
    if group == MIXED_BM25:
        for task_id in task_ids:
            shard, routes = read_task(task_id, "bm25")
            if shard is None or set(routes) != set(range(4)):
                raise ValueError(f"Incomplete mixed-model shard for {task_id}")
            for raw in sorted(shard["simulations"], key=lambda sim: sim["trial"]):
                yield SimulationRun.model_validate(raw)
        return
    folder, _ = GROUPS[group]
    paths = sorted((RUNS / folder).glob("task_*/*/trajectory.json"))
    for path in paths:
        yield SimulationRun.model_validate_json(path.read_bytes())


def regrade_group(group):
    logger.remove()
    retrieval = "bm25" if group == MIXED_BM25 else GROUPS[group][1]
    tasks = {task.id: task for task in registry.get_tasks_loader(DOMAIN)(None)}
    if len(tasks) != 97:
        raise ValueError(f"Unexpected task catalog size: {len(tasks)}")
    rows = []
    for sim in saved_simulations(group, sorted(tasks)):
        task = tasks[sim.task_id]
        kwargs = _build_eval_env_kwargs(DOMAIN, task)
        kwargs["retrieval_variant"] = retrieval
        kwargs["task"] = task

        def reuse_judgment(*, task, full_trajectory):
            return saved_language_reward(sim, task)

        with patch.object(NLAssertionsEvaluator, "calculate_reward", side_effect=reuse_judgment):
            reward = evaluate_simulation(
                simulation=sim,
                task=task,
                evaluation_type=EvaluationType.ALL,
                solo_mode=False,
                domain=DOMAIN,
                env_kwargs=kwargs,
                strict_replay=False,
            )

        rows.append({
            "group": group,
            "task": sim.task_id,
            "trial": sim.trial,
            "seed": sim.seed,
            "old": int(sim.reward_info.reward),
            "regraded": int(reward.reward),
            "old_components": {key.value: val for key, val in (sim.reward_info.reward_breakdown or {}).items()},
            "regraded_components": {key.value: val for key, val in (reward.reward_breakdown or {}).items()},
        })
        if len(rows) % 97 == 0:
            print(f"{group}: {len(rows)}/{len(tasks) * 4}", flush=True)
    if Counter((row["task"], row["trial"], row["seed"]) for row in rows) != Counter(
        (task, trial, seed) for task in tasks for trial, seed in enumerate(SEEDS)
    ):
        raise ValueError(f"Unexpected trial coverage in {group}")
    return rows


def pass_metrics(rows, field):
    successes = {row["task"]: 0 for row in rows}
    for row in rows:
        successes[row["task"]] += row[field]
    return {
        f"pass{k}": 100 * sum(comb(count, k) for count in successes.values()) / (len(successes) * comb(4, k))
        for k in range(1, 5)
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mixed-bm25", action="store_true",
                        help="Regrade the earlier Flash agent / GPT-5.2 user BM25 run.")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    groups = [MIXED_BM25] if args.mixed_bm25 else list(GROUPS)
    if args.mixed_bm25:
        cohorts = [regrade_group(MIXED_BM25)]
    else:
        with ProcessPoolExecutor(max_workers=len(groups)) as executor:
            cohorts = list(executor.map(regrade_group, groups))

    paired_ids = {(row["task"], row["trial"], row["seed"]) for row in cohorts[0]}
    summary = {}
    for group, rows in zip(groups, cohorts, strict=True):
        if {(row["task"], row["trial"], row["seed"]) for row in rows} != paired_ids:
            raise ValueError(f"Seed mismatch in {group}")
        summary[group] = {
            "tasks": len({row["task"] for row in rows}),
            "trials": len(rows),
            "old": pass_metrics(rows, "old"),
            "regraded": pass_metrics(rows, "regraded"),
            "gained": sum(row["regraded"] > row["old"] for row in rows),
            "lost": sum(row["regraded"] < row["old"] for row in rows),
        }

    rows = [row for group_rows in cohorts for row in group_rows]
    with (args.output / "trials.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (args.output / "scores.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
