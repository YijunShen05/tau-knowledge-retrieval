"""Retrieval adapter used by the final banking Wiki conditions."""
from html import unescape
import json
import os
from pathlib import Path
import re
import sys

from run_bm25_ds_both import BASE, DATA

REFERENCE = Path(os.environ.get("LLM_WIKI_REPO", BASE / "dependencies/llm-wiki")).resolve()
sys.path.insert(0, str(REFERENCE))
NOTE = ("You can also consult the full bank product and feature wiki via wiki_search and wiki_read. "
        "Use wiki_source to open the original bank documents cited by the wiki. "
        "KB_search searches the full bank corpus.")


def wiki_home(build):
    index = (build / "workspace/wiki/index.md").read_text()
    if index.startswith("---\n"):
        index = index.split("\n---\n", 1)[1]
    questions = "\n## Start with a question\n"
    page_guide = "\n## How to read a page\n"
    # The existing full index also lists every product, feature, and source family.
    if "\n## All products\n" in index and questions in index and page_guide in index:
        index = questions + index.split(questions, 1)[1].split(page_guide, 1)[0]
    return (
        "## Bank Wiki home\n\n"
        "Use this directory to choose a Wiki page. For cross-product comparisons, start with a feature or "
        "family page. For the terms of a named product, open the product page. For an operation, look up "
        "the corresponding procedure. Wiki pages summarize bank policy and cite the original passages.\n\n"
        + index.strip() + "\n\n"
        "Use wiki_read with a page path above or with index.md for the full directory. "
        "Use wiki_search for topics not listed here."
    )


def load_wiki(workspace, *, parse_yaml=False):
    from llm_wiki_bench.wiki_retriever import WikiRetriever
    from yaml import safe_load

    class PublishedWikiRetriever(WikiRetriever):
        def _parse_page(self, stem, relative, text):
            page = super()._parse_page(stem, relative, text)
            if text.startswith("---\n"):
                fields = safe_load(text.split("---", 2)[1])
                page.aliases = fields.get("aliases", [])
                page.tags = fields.get("tags", [])
            return page

    reader = (PublishedWikiRetriever if parse_yaml else WikiRetriever)(workspace / "wiki")
    reader.load()
    return reader


def build_wiki_toolkit(workspace, *, parse_yaml=False, base_toolkit=None):
    from tau2.domains.banking_knowledge import retrieval
    from tau2.environment.toolkit import ToolType, is_tool

    sources = {}
    reader = load_wiki(workspace, parse_yaml=parse_yaml)
    for page in sorted((workspace / "sources").glob("D*.html")):
        html = page.read_text()
        title = unescape(re.search(r"<title>(.*?)</title>",html).group(1))
        doc_id = title.rsplit(" — ",1)[1]
        raw = (workspace / "documents" / (doc_id+".json")).read_bytes()
        assert raw == (DATA / "documents" / (doc_id + ".json")).read_bytes()
        doc = json.loads(raw)
        for ref in [page.stem,doc_id,*re.findall(r'<span class="sid">(S[0-9]+)</span>',html)]:
            assert ref not in sources
            sources[ref] = doc
    assert len(sources)==698*2+2974
    original = base_toolkit or retrieval.KnowledgeToolsWithKBSearch

    class WikiTools(original):
        @is_tool(ToolType.READ)
        def wiki_search(self, query: str) -> str:
            """Find product or feature navigation pages in the full bank wiki.

            Args:
                query: Product, fee, procedure, or feature to find.
            """
            return reader.execute_tool("wiki_search", {"query":query, "limit":10})

        @is_tool(ToolType.READ)
        def wiki_read(self, paths: list[str]) -> str:
            """Read linked wiki pages to locate original bank documents.

            Args:
                paths: Page paths returned by search or linked from a wiki page.
            """
            results = []
            for path in paths[:10]:
                name = path.removeprefix("./").split("#",1)[0]
                if name in ("index.md","/"):
                    results.append({"path":"index.md","type":"file","text":(workspace/"wiki/index.md").read_text()})
                else:
                    results.extend(reader.read([name]))
            return json.dumps(results,ensure_ascii=False)

        @is_tool(ToolType.READ)
        def wiki_source(self, refs: list[str]) -> str:
            """Read full original bank documents cited by wiki pages.

            Args:
                refs: Source references from the wiki, e.g. D001, S0001, a source link, or an original document ID.
            """
            results = {}
            for ref in refs[:10]:
                match = re.search(r"\bD\d{3}\b|\bS\d{4}\b", ref)
                key = match.group() if match else ref
                results[key] = sources.get(key, "Unknown source reference.")
            return json.dumps(results, ensure_ascii=False)

    return WikiTools
