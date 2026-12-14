"""Run the current product and tool Wikis with clarification and no decision notes."""

import argparse
import fcntl
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import subprocess

import run_bm25_ds_both as runner
from decision_guide import GROUNDED_TOOLS
from decision_support import TOOL_WIKI_BUILD, TOOL_WIKI_DIR
import wiki_adapter as wiki_pilot
from tau2.domains.banking_knowledge import environment, retrieval
from tau2.environment.toolkit import ToolType, is_tool

RUNS = runner.BASE / "runs"
PRODUCT_BUILD = runner.BASE.parent / "builds/dsh-wiki-readable-clean-full"
PRIOR = RUNS / "ds-flash-both-wiki-home-clarify-4x"
OUTPUTS = {
    "no_knowledge": runner.FRESH / "ds-flash-both-wiki-toolwiki-clarify-4x",
    "bm25": runner.FRESH / "ds-flash-both-bm25-wiki-toolwiki-clarify-4x",
}
TOOL_GUIDE = """## Banking tool Wiki

Use tool_wiki_read with tool-index.md to look up documented operations and tool procedures. Follow its page links to check who performs an operation, the relevant prerequisites, and documented inputs. Use wiki_source to open cited bank originals."""


def load(path):
    return json.loads(path.read_bytes())


def load_tool_pages():
    publication = load(TOOL_WIKI_BUILD / "publication.json")
    pages = {path.name: path.read_bytes() for path in sorted(TOOL_WIKI_DIR.glob("*.md"))}
    assert publication["files"] == {name: sha256(text).hexdigest() for name, text in pages.items()}
    assert "tool-index.md" in pages
    return publication["sha256"], {name: text.decode() for name, text in pages.items()}


def with_tool_reference(base, pages):
    class ToolsWithReference(base):
        @is_tool(ToolType.READ)
        def tool_wiki_read(self, page: str) -> str:
            """Read an operational reference page. Start with tool-index.md.

            Args:
                page: Exact tool reference page name from the directory.
            """
            if page not in pages:
                return json.dumps({"error": "Unknown tool wiki page.", "index": "tool-index.md"})
            return json.dumps({"path": page, "text": pages[page]}, ensure_ascii=False)

    return ToolsWithReference


def prepare(retrieval_config):
    workspace = PRODUCT_BUILD / "workspace"
    product = load(PRODUCT_BUILD / "publication.json")
    for name, expected in product["files"].items():
        assert sha256((workspace / name).read_bytes()).hexdigest() == expected, name
    tool_digest, pages = load_tool_pages()
    bm25 = retrieval_config == "bm25"
    intro = wiki_pilot.NOTE if bm25 else (
        "Use wiki_search and wiki_read to consult the bank product, feature, and procedure Wiki. "
        "Use wiki_source to open its cited originals."
    )
    clarification = (RUNS / "clarifywiki-075/clarification.txt").read_text().strip()
    addon = "\n\n".join((intro, clarification, wiki_pilot.wiki_home(PRODUCT_BUILD), TOOL_GUIDE))
    config = runner.CONFIG.model_copy(update={"retrieval_config": retrieval_config})
    baseline = load(RUNS / "ds-flash-both-bm25-4x/design.json")
    assert config.model_dump(mode="json") == dict(baseline["config"], retrieval_config=retrieval_config)
    assert list(baseline["seeds"]) == list(runner.SEEDS)
    retriever = subprocess.check_output(
        ["git", "-C", str(wiki_pilot.REFERENCE), "rev-parse", "HEAD"], text=True,
    ).strip()
    assert retriever == load(RUNS / OUTPUTS[retrieval_config].name / "design.json")["wiki_retriever_commit"]
    catalog = {task.id: task for task in environment.get_tasks()}
    assert sorted(catalog) == baseline["task_ids"]
    base = retrieval.KnowledgeToolsWithKBSearch if bm25 else retrieval.KnowledgeToolsPlain
    toolkit = wiki_pilot.build_wiki_toolkit(workspace, parse_yaml=True, base_toolkit=base)
    toolkit = with_tool_reference(toolkit, pages)
    if bm25:
        retrieval.KnowledgeToolsWithKBSearch = toolkit
    else:
        retrieval.KnowledgeToolsPlain = toolkit
    policy = environment.build_policy

    def with_wikis(*args, **kwargs):
        return policy(*args, **kwargs) + "\n\n" + addon

    environment.build_policy = with_wikis
    probe = environment.get_environment(retrieval_variant=retrieval_config, task=catalog["task_075"])
    exposed = {tool.name for tool in probe.get_tools()}
    additional = {"wiki_search", "wiki_read", "wiki_source", "tool_wiki_read"}
    assert additional <= exposed
    assert ("KB_search" in exposed) == bm25
    assert exposed.isdisjoint(GROUNDED_TOOLS - {"tool_wiki_read"})
    assert additional.isdisjoint(tool.name for tool in probe.get_user_tools())
    assert probe.get_policy().endswith(addon)
    assert json.loads(probe.tools.wiki_search("ATM fees"))["matched"] > 0
    assert json.loads(probe.tools.wiki_read(["index.md"]))[0]["text"]
    assert json.loads(probe.tools.wiki_source(["D001"]))["D001"]["id"].startswith("doc_")
    assert json.loads(probe.tools.tool_wiki_read("tool-index.md"))["text"]
    plan = dict(
        condition=("BM25 + " if bm25 else "") + "current product Wiki + internal tool Wiki + clarification",
        task_ids=sorted(catalog), episodes=len(catalog) * len(runner.SEEDS), seeds=runner.SEEDS,
        benchmark_commit=baseline["benchmark_commit"], dataset_sha256=baseline["dataset_sha256"],
        config=config.model_dump(mode="json"), native_endpoint=runner.native_deepseek.ENDPOINT,
        nl_judge=runner.JUDGE, nl_judge_args=runner.JUDGE_ARGS, scoring=list(runner.SCORE_MODES),
        wiki_snapshot=product["sha256"], tool_wiki_snapshot=tool_digest, wiki_retriever_commit=retriever,
        assistant_addition=addon, additional_tools=sorted(additional),
    )
    return config, addon, plan


def save_usage(out):
    summary = run_path(str(PRIOR / "summarize_usage.py"))
    scores = load(out / "scores.json")
    accepted = summary["receipts"]((out / row["trajectory"]).parent / "receipts.jsonl"
                                   for row in scores["trials"])
    all_calls = summary["receipts"](out.glob("task_*/*/attempts/*/receipts.jsonl"))
    assert accepted.keys() <= all_calls.keys()
    runner.save(out / "usage.json", dict(
        episodes=len(scores["trials"]), accepted=summary["by_model"](accepted),
        all_attempts=summary["by_model"](all_calls),
    ))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-bm25", action="store_true")
    parser.add_argument("--workers", type=int, default=12)
    parser.add_argument("--request-deadline", type=int, default=120)
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--score-only", action="store_true")
    args = parser.parse_args()
    if args.workers < 1 or args.request_deadline < 30:
        parser.error("Workers must be positive and request deadline must be at least 30 seconds.")
    retrieval_config = "bm25" if args.include_bm25 else "no_knowledge"
    out = OUTPUTS[retrieval_config]
    out.mkdir(parents=True, exist_ok=True)
    with (out / "run.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        config, addon, plan = prepare(retrieval_config)
        plan.update(workers=args.workers, request_deadline=args.request_deadline)
        plan_hash = sha256(json.dumps(plan, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        runner.save(out / "preflight.json", dict(plan, plan_sha256=plan_hash))
        print(f"Verified {plan['episodes']} episodes. Plan {plan_hash}. {plan['condition']}.", flush=True)
        if args.prepare_only:
            return
        approval = load(out / "batch-confirmation.json")
        if approval.get("plan_sha256") != plan_hash or not approval.get("user_reply", "").strip():
            raise ValueError("Confirm the prepared plan in batch-confirmation.json first")
        runner.OUT = out
        extras = ("condition", "workers", "request_deadline", "wiki_snapshot", "tool_wiki_snapshot",
                  "wiki_retriever_commit", "assistant_addition", "additional_tools")
        runner.DESIGN_EXTRAS = {key: plan[key] for key in extras}
        runner.DESIGN_EXTRAS.update(preflight_sha256=plan_hash)
        catalog = {task.id: task for task in environment.get_tasks()}
        runner.freeze(catalog, config)
        design = load(out / "design.json")
        assert all(design[key] == value for key, value in plan.items())
        original_evaluate = runner.evaluate

        def evaluate(catalog):
            for task_id in catalog:
                for index in range(len(runner.SEEDS)):
                    raw = load(runner.trial_path(task_id, index))
                    assert raw["policy"].endswith(addon)
            original_evaluate(catalog)
            save_usage(out)

        runner.evaluate = evaluate
        runner.execute(args.workers, args.score_only, config, args.request_deadline)


if __name__ == "__main__":
    main()
