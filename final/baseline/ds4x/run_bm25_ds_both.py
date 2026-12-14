"""Run DeepSeek Flash banking trials and score each completed retrieval condition offline."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextvars import ContextVar
from datetime import datetime, timezone
import fcntl
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from threading import Event, Lock
from time import monotonic
from uuid import uuid4

from run import BASE, PIN, REPO, SEEDS

REPO = Path(os.environ.get("TAU2_ROLLOUT_REPO", REPO)).resolve()
FRESH = BASE / "local-runs"

os.environ.setdefault("TAU2_DATA_DIR", str(REPO / "data"))
os.environ.setdefault("LITELLM_LOCAL_MODEL_COST_MAP", "True")

import native_deepseek
import httpx
from loguru import logger
from openai import OpenAI
from rescore_queries import rescore, summarize
from tau2.data_model.simulation import TextRunConfig
from tau2.domains.banking_knowledge.environment import get_tasks
from tau2.evaluator import evaluator_nl_assertions as nl
from tau2.evaluator.evaluator import EvaluationType
from tau2.runner import batch
from tau2.utils import llm_utils

OUT = FRESH / "ds-flash-both-bm25-4x"
RUNS = {"bm25": OUT, "golden_retrieval": FRESH / "ds-flash-both-golden-4x"}
DATA = REPO / "data" / "tau2" / "domains" / "banking_knowledge"
JUDGE = "openrouter/openai/gpt-4.1"
JUDGE_ARGS = {"temperature": 0.0}
SCORE_MODES = ("official", "extra_only")
ATTEMPTS = 2
DESIGN_EXTRAS = {}
CONFIG = TextRunConfig(
    domain="banking_knowledge", retrieval_config="bm25", agent="llm_agent",
    user="user_simulator", llm_agent=native_deepseek.MODEL, llm_user=native_deepseek.MODEL,
    llm_args_agent={"reasoning_effort": "high", "extra_body": {"thinking": {"type": "enabled"}}},
    llm_args_user={"extra_body": {"thinking": {"type": "disabled"}}},
    seed=123, num_trials=4, max_steps=200, max_errors=10, max_retries=0,
)
receipt = ContextVar("receipt_path")
trial_task = ContextVar("trial_task")
blocked = Event()
provider_stop_lock = Lock()


class DeadlineStream(httpx.SyncByteStream):
    """Enforce a total deadline even when the server sends keepalives."""

    def __init__(self, stream, request, deadline):
        self.stream = stream
        self.request = request
        self.deadline = deadline

    def __iter__(self):
        for data in self.stream:
            if monotonic() > self.deadline:
                raise httpx.ReadTimeout("DeepSeek response exceeded its total deadline", request=self.request)
            yield data

    def close(self):
        self.stream.close()


class DeadlineTransport(httpx.HTTPTransport):
    def __init__(self, seconds):
        super().__init__()
        self.seconds = seconds

    def handle_request(self, request):
        deadline = monotonic() + self.seconds
        response = super().handle_request(request)
        response.stream = DeadlineStream(response.stream, request, deadline)
        return response


def save(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    temporary.replace(path)


def freeze(catalog, config):
    commit = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()
    assert commit == PIN
    assert not subprocess.check_output(
        ["git", "-C", str(REPO), "status", "--porcelain", "--", "src/tau2", "data/tau2/domains/banking_knowledge"]
    )
    listed = {task["id"] for task in json.loads((DATA / "tasks.json").read_bytes())}
    assert len(catalog) == 97 and set(catalog) == listed and len(set(SEEDS)) == 4
    inputs = sorted([DATA / "db.json", DATA / "tasks.json", *DATA.glob("tasks/*.json"), *DATA.glob("documents/*.json")])
    digest = sha256()
    for path in inputs:
        digest.update(str(path.relative_to(DATA)).encode() + b"\0" + sha256(path.read_bytes()).digest())
    design = dict(
        task_ids=sorted(catalog), seeds=SEEDS, benchmark_commit=commit, dataset_sha256=digest.hexdigest(),
        config=config.model_dump(mode="json"), native_endpoint=native_deepseek.ENDPOINT,
        nl_judge=JUDGE, nl_judge_args=JUDGE_ARGS, scoring=list(SCORE_MODES), episodes=388,
    )
    design.update(DESIGN_EXTRAS)
    path = OUT / "design.json"
    if path.exists():
        previous = json.loads(path.read_bytes())
        if previous == design:
            return
        assert {k:v for k,v in previous.items() if k not in {"nl_judge","nl_judge_args"}} == {
            k:v for k,v in design.items() if k not in {"nl_judge","nl_judge_args"}
        }, "Run configuration changed beyond the judge"
        save(OUT / "design-prior-judge.json", previous)
    save(path, design)


def install_transport(request_deadline):
    for key in ("DEEPSEEK_API_KEY", "OPENROUTER_API_KEY"):
        if not os.environ.get(key):
            raise RuntimeError(f"Set {key} in your environment to run fresh trials")
    transport = DeadlineTransport(request_deadline)
    timeout = httpx.Timeout(min(request_deadline / 2, 100), connect=12)
    http_client = httpx.Client(transport=transport, timeout=timeout)
    native_deepseek.install(llm_utils, client=OpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"], base_url=native_deepseek.ENDPOINT,
        http_client=http_client, timeout=timeout, max_retries=1,
    ))
    nl.DEFAULT_LLM_NL_ASSERTIONS = JUDGE
    nl.DEFAULT_LLM_NL_ASSERTIONS_ARGS = JUDGE_ARGS
    complete = llm_utils.completion

    def record(*args, model, **kwargs):
        if model != native_deepseek.MODEL and (model != JUDGE or trial_task.get() != "task_102"):
            raise RuntimeError(f"Unexpected non-DeepSeek model: {model}")
        if blocked.is_set():
            raise RuntimeError("DeepSeek quota or authentication stop")
        try:
            response = complete(*args, model=model, **kwargs)
        except Exception as error:
            status = getattr(error, "status_code", None)
            if model == native_deepseek.MODEL and status in (401, 402, 403):
                with provider_stop_lock:
                    if not blocked.is_set():
                        save(OUT / "provider-stop.json", {"http_status": status, "provider": "deepseek"})
                        blocked.set()
            raise
        raw = response.to_dict()
        fields = {key: raw.get(key) for key in ("id", "model", "usage", "created")}
        fields["requested_model"] = model
        if model == JUDGE:
            fields["judge_response"] = raw
        with receipt.get().open("a") as stream:
            stream.write(json.dumps(fields, ensure_ascii=False) + "\n")
        return response

    llm_utils.completion = record


def trial_path(task_id, trial):
    return OUT / task_id / str(SEEDS[trial]) / "trajectory.json"


def read_receipts(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def run_trial(task, trial, config):
    path = trial_path(task.id, trial)
    if path.exists():
        return "already_saved"
    if blocked.is_set():
        return "quota_stop"
    folder = path.parent
    folder.mkdir(parents=True, exist_ok=True)
    for attempt in range(ATTEMPTS):
        if blocked.is_set():
            return "quota_stop"
        scratch = folder / "attempts" / uuid4().hex
        scratch.mkdir(parents=True)
        token = receipt.set(scratch / "receipts.jsonl")
        task_token = trial_task.set(task.id)
        try:
            sim = batch.run_single_task(
                config.model_copy(deep=True), task.model_copy(deep=True), seed=SEEDS[trial],
                evaluation_type=EvaluationType.ALL_WITH_NL_ASSERTIONS,
            )
            sim.trial = trial
            assert (sim.task_id, sim.seed) == (task.id, SEEDS[trial])
            raw = sim.model_dump(mode="json")
            save(scratch / "trajectory.json", raw)
            if sim.termination_reason == "infrastructure_error" or sim.reward_info is None:
                raise RuntimeError("Infrastructure error or absent reward")
            if "NL_ASSERTION" in task.evaluation_criteria.reward_basis and sim.reward_info.reward_breakdown:
                assert len(sim.reward_info.nl_assertions) == len(task.evaluation_criteria.nl_assertions)
            shutil.copyfile(receipt.get(), folder / "receipts.jsonl")
            (scratch / "trajectory.json").replace(path)
            print(f"{task.id} {SEEDS[trial]} {sim.termination_reason} {sim.reward_info.reward}", flush=True)
            return "saved"
        except Exception as error:
            cause = error.__cause__
            save(scratch / "failure.json", {
                "class": type(error).__name__,
                "cause": type(cause).__name__ if cause else None,
                "http_status": getattr(error, "status_code", None),
            })
            print(f"{task.id} {SEEDS[trial]} attempt {attempt + 1}: {type(error).__name__}", flush=True)
        finally:
            receipt.reset(token)
            trial_task.reset(task_token)
    return "unfinished"


def evaluate(catalog):
    rows = []
    for task_id, task in sorted(catalog.items()):
        for trial, seed in enumerate(SEEDS):
            path = trial_path(task_id, trial)
            raw = json.loads(path.read_bytes())
            assert (raw["task_id"], raw["trial"], raw["seed"]) == (task_id, trial, seed)
            assert raw["messages"] and raw["termination_reason"] != "infrastructure_error"
            calls = read_receipts(path.parent / "receipts.jsonl")
            models = {call["requested_model"] for call in calls}
            assert models == {native_deepseek.MODEL} or (
                task_id == "task_102" and models == {native_deepseek.MODEL, JUDGE}
            )
            if task_id == "task_102" and raw["reward_info"]["reward_breakdown"]:
                assert JUDGE in models
            rows.append(dict(trajectory=str(path.relative_to(OUT)), termination=raw["termination_reason"],
                             **rescore(task, raw, include_ignore_reads=False)))
    assert len(rows) == 388
    result = dict(
        summary=summarize(rows, len(SEEDS), SCORE_MODES),
        nl_judge=JUDGE,
        termination=dict(Counter(row["termination"] for row in rows)),
        database_differences_waived=sum(row["extra_only"] > row["official"] for row in rows),
        trials=rows,
    )
    save(OUT / "scores.json", result)
    print(json.dumps(result["summary"], ensure_ascii=False), flush=True)


def execute(workers, score_only, config, request_deadline):
    logger.remove()
    catalog = {task.id: task for task in get_tasks()}
    freeze(catalog, config)
    jobs = [(task.id, trial) for trial in range(len(SEEDS)) for task in catalog.values()]
    remaining = [(task, trial) for task, trial in jobs if not trial_path(task, trial).is_file()]

    def status(phase, saved, failed=0):
        save(OUT / "progress.json", dict(state=phase, saved=saved, expected=len(jobs), failures=failed,
                                       updated_at=datetime.now(timezone.utc).isoformat()))

    if remaining:
        if score_only:
            raise SystemExit(f"{len(remaining)} trials are missing")
        install_transport(request_deadline)
        complete = len(jobs) - len(remaining)
        failed = 0
        status("running", complete)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = [pool.submit(run_trial, catalog[task], trial, config) for task, trial in remaining]
            for future in as_completed(futures):
                outcome = future.result()
                complete += outcome in ("saved", "already_saved")
                failed += outcome == "unfinished"
                status("running", complete, failed)
        if complete < len(jobs):
            status("provider_stop" if blocked.is_set() else "incomplete", complete, failed)
            raise SystemExit(f"Saved {complete}/{len(jobs)}. See progress.json and preserved attempts.")
    status("scoring", len(jobs))
    evaluate(catalog)
    status("complete", len(jobs))


def main():
    global OUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--retrieval-config", choices=RUNS, default="bm25")
    parser.add_argument("--workers", type=int, default=12)
    parser.add_argument("--request-deadline", type=int, default=120)
    parser.add_argument("--score-only", action="store_true")
    args = parser.parse_args()
    if args.workers < 1 or args.request_deadline < 30:
        parser.error("--workers must be positive and --request-deadline at least 30 seconds")
    OUT = RUNS[args.retrieval_config]
    config = CONFIG.model_copy(update={"retrieval_config": args.retrieval_config})
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "run.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        execute(args.workers, args.score_only, config, args.request_deadline)


if __name__ == "__main__":
    main()
