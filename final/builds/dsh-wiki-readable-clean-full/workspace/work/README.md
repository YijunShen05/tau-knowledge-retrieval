# Build scripts

These scripts regenerate the wiki and audit artifacts from the supplied corpus.
They read only `input/catalog.json`, `host/source_map.tsv`, `host/build/passages.jsonl`,
`sources/*.html` and the supplied original JSON in `documents/`.

Run from the workspace root:

```bash
python3 work/generate.py       # writes wiki/*.md (including the four directory pages) and audit/units.jsonl
python3 work/make_summary.py   # writes audit/summary.md
python3 work/make_coverage.py  # writes audit/source-coverage.tsv and audit/feature-coverage.md
python3 work/verify.py         # checks links, anchors, metadata, unit references, home reachability and exact quotes; writes audit/links.txt and audit/verification.json
```

Data modules:

- `corpus.py` – catalog/passage access and exact-line lookup.
- `specs_features.py` – canonical feature and domain registry.
- `specs_checking.py`, `specs_savings.py`, `specs_business_checking.py`,
  `specs_business_savings.py`, `specs_cards.py`, `specs_other.py` –
  product-scoped facts and source needles.
- `specs_extra.py` – cross-product rules, procedures and policy units.
- `notes.py` – domain intros, feature selection guidance, conflicts.
- `procedures.py` – procedure pages.
- `index_pages.py` – compact home page and the product/feature/procedure/source directories.
- `data.py` – assembles units, resolves exact quotes, and augments compound
  rows with supporting lines from the same product.
