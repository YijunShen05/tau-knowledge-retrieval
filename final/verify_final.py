"""Verify the final report from the published files, offline. Requires Python 3.10+."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent
RUNS = ROOT / "baseline/runs"
BUILD = ROOT / "builds"
EVIDENCE = ROOT.parent / "evidence/final"
GROUPS = {
    "BM25": "ds-flash-both-bm25-4x",
    "Wiki only": "ds-flash-both-wiki-toolwiki-clarify-4x",
    "BM25 + Wiki": "ds-flash-both-bm25-wiki-toolwiki-clarify-4x",
    "Gold": "ds-flash-both-golden-4x",
}
TOOLS = ["KB_search", "wiki_search", "wiki_read", "wiki_source", "tool_wiki_read"]


def read(path):
    return json.loads(path.read_bytes())


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def score_map(path):
    data = rows(path)
    result = {(r["group"].replace("Golden", "Gold"), r["task"], int(r["seed"])):
              (int(r["trial"]), int(r["old"]), int(r["regraded"])) for r in data}
    assert len(result) == len(data), "Duplicate trial"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", type=Path, help="Optional independent v1.0.1 trials.csv")
    parser.add_argument("--write-index", action="store_true")
    args = parser.parse_args()
    for name, count in [("dsh-wiki-readable-clean-full", 818), ("dsh-tool-wiki-internal", 74)]:
        build = BUILD / name
        folder = build / "workspace"
        if count == 74:
            folder /= "wiki"
        manifest = read(build / "publication.json")["files"]
        assert len(manifest) == count
        for path, digest in manifest.items():
            assert hashlib.sha256((folder / path).read_bytes()).hexdigest() == digest, path
        print(name, count, "hashes verified")

    scores = score_map(RUNS / "regrade-v1.0.1/trials.csv")
    if args.replay:
        assert scores == score_map(args.replay), "Replay mismatch"
    calls = {(r["condition"], r["task"], int(r["seed"])): [int(r[k]) for k in TOOLS]
             for r in rows(EVIDENCE / "lookup-calls.csv")}
    assert len(scores) == len(calls) == 1552 and scores.keys() == calls.keys()
    tasks = sorted({k[1] for k in scores})
    assert len(tasks) == 97
    exposure = defaultdict(list)
    for r in rows(BUILD / "presentation-analysis/article-and-wiki-exposure.csv"):
        g = {"Search only": "BM25", "Wiki only": "Wiki only", "Search + Wiki": "BM25 + Wiki"}[r["condition"]]
        assert (g, r["task"], int(r["seed"])) in calls
        exposure[g].append([int(r[k]) for k in ("original_articles", "policy_pages_including_home",
                                                 "tool_guide_pages", "total_distinct_items")])
    per_task = {}
    for group, folder in GROUPS.items():
        design = read(RUNS / folder / "design.json")
        count = Counter()
        lookups = []
        assert design["task_ids"] == tasks and len(set(design["seeds"])) == 4
        for task in tasks:
            for trial, seed in enumerate(design["seeds"]):
                key = group, task, seed
                sim = read(RUNS / folder / task / str(seed) / "trajectory.json")
                assert (sim["task_id"], sim["seed"], sim["trial"]) == (task, seed, trial)
                assert scores[key][:2] == (trial, int(sim["reward_info"]["reward"]))
                usage = Counter(c["name"] for m in sim["messages"] for c in m.get("tool_calls", []))
                assert [usage[t] for t in TOOLS] == calls[key], key
                lookups.append(sum(calls[key]))
                count[task] += scores[key][2]
        per_task[group] = count
        n, all_four = sum(count.values()), sum(n == 4 for n in count.values())
        print(f"{group:14} {n}/388  pass¹ {n/388:.2%}   {all_four}/97  pass⁴ {all_four/97:.2%}")
        if group in exposure:
            assert len(exposure[group]) == 388
            print(f"  Lookups {mean(lookups):.2f} / {median(lookups):g}, median items",
                  [median(col) for col in zip(*exposure[group])])
    b, w, c, _ = per_task.values()
    print("BM25 + Wiki swept, by BM25 successes:", sorted(Counter(b[t] for t in tasks if c[t] == 4).items()))
    print("Solved by combination but neither alone:", [t for t in tasks if c[t] and not b[t] and not w[t]])
    print("At least one success, BM25 vs combined:", sum(bool(b[t]) for t in tasks), sum(bool(c[t]) for t in tasks))
    supplement = RUNS / "flash-gpt52-combo-101-4x"
    extra = read(supplement / "scores.json")["trials"]
    assert len(extra) == 4
    for r in extra:
        messages = read(supplement / "task_101" / str(r["seed"]) / "trajectory.json")["messages"]
        submitted = [[i, c["arguments"]["account_type"]] for i, m in enumerate(messages)
                     for c in m.get("tool_calls", []) if c["name"] == "submit_referral"]
        assert r["customer_submissions"] == submitted
    print("Task 101 supplement verified separately.")
    if args.write_index:
        lines = ["# Final results by task", "",
                 "Each cell links to the four recorded trials. Counts use v1.0.1. Gold supplies designated articles.",
                 "", "| Task | BM25 | Wiki only | BM25 + Wiki | Gold |", "| --- | ---: | ---: | ---: | ---: |"]
        for task in tasks:
            cells = [f"[{per_task[g][task]}/4](final/baseline/runs/{d}/{task}/)" for g, d in GROUPS.items()]
            lines.append("| " + task + " | " + " | ".join(cells) + " |")
        (ROOT.parent / "FINAL_RESULTS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
