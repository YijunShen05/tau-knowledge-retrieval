"""Aggregate saved provider token receipts, including completed and retried calls."""
from collections import defaultdict
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ("prompt_tokens", "completion_tokens", "prompt_cache_hit_tokens", "prompt_cache_miss_tokens")


def load(path):
    return json.loads(path.read_bytes())


def receipts(files):
    results = {}
    for path in files:
        for line in path.read_text().splitlines():
            row = json.loads(line)
            assert row["id"] and row["requested_model"] and isinstance(row["usage"], dict)
            value = row["requested_model"], row["usage"]
            assert row["id"] not in results or results[row["id"]] == value
            results[row["id"]] = value
    return results


def by_model(rows):
    usage = defaultdict(lambda: dict(calls=0, **{key: 0 for key in FIELDS}))
    for model, tokens in rows.values():
        stats = usage[model]
        stats["calls"] += 1
        for field in FIELDS:
            stats[field] += tokens.get(field) or 0
    return usage


def main():
    scores = load(ROOT / "scores.json")
    design = load(ROOT / "design.json")
    assert len(scores["trials"]) == design["episodes"] == 388
    accepted = receipts((ROOT / row["trajectory"]).parent / "receipts.jsonl" for row in scores["trials"])
    all_calls = receipts(ROOT.glob("task_*/*/attempts/*/receipts.jsonl"))
    assert accepted.keys() <= all_calls.keys()
    result = dict(episodes=len(scores["trials"]), accepted=by_model(accepted), all_attempts=by_model(all_calls))
    (ROOT / "usage.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
