import sys,os,json,collections,re
sys.path.insert(0,'work')
from corpus import CAT
from data import UNITS,PRODUCTS,PRODUCT_BY_ID
from specs_features import FEATURES,FEATURE_BY_ID,DOMAINS,DOMAIN_BY_ID
from procedures import PROCEDURES
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); AUDIT=os.path.join(ROOT,'audit')
# source coverage tsv
by_doc=collections.defaultdict(list)
for u in UNITS:
    for e in u['evidence']: by_doc[e['doc_index']].append(u['id'])
with open(os.path.join(AUDIT,'source-coverage.tsv'),'w') as fh:
    fh.write('doc_index\tdoc_id\ttitle\tunit_count\tunit_ids\n')
    for d,info in sorted(CAT.items()):
        ids=sorted(set(by_doc.get(d,[])))
        fh.write(f"{d}\t{info['doc_id']}\t{info['title']}\t{len(ids)}\t{','.join(ids)}\n")
# feature coverage md
lines=['# Feature coverage and cross-product sweep\n\n',
'Each feature below was used as a retrieval key across all 698 articles. The table records the registered units that survived the sweep, the product pages that carry them, and the documents that supply the evidence. "Cross-product units" are rules whose scope is a policy or procedure rather than one product.\n\n']
for f in FEATURES:
    us=[u for u in UNITS if u['feature']==f['id']]
    pids=[]
    for u in us:
        if u['product_id'] and u['product_id'] not in pids: pids.append(u['product_id'])
    docs=sorted({e['doc_index'] for u in us for e in u['evidence']})
    proc=[p for p in PROCEDURES if any(uid in {uu['id'] for uu in us} for uid in p['units'])]
    lines.append(f"## {f['title']}\n\n")
    lines.append(f"- Question: {f['question']}\n")
    lines.append(f"- Units: {len(us)} ({sum(1 for u in us if u['product_id'])} product-scoped, {sum(1 for u in us if not u['product_id'])} cross-product)\n")
    lines.append(f"- Product pages: {', '.join(PRODUCT_BY_ID[p]['name'] for p in pids) if pids else 'none — policy or procedure scope'}\n")
    lines.append(f"- Evidence documents: {', '.join(docs) if docs else 'none'}\n")
    if proc: lines.append(f"- Procedures: {', '.join(p['title'] for p in proc)}\n")
    lines.append('\n')
    if us:
        lines.append('| Unit | Subject | Rule | Documents |\n|---|---|---|---|\n')
        for u in us:
            ds=', '.join(sorted({e['doc_index'] for e in u['evidence']}))
            val=u['value'].replace('|','\\|')
            lines.append(f"| `{u['id']}` | {u['subject']} | {val} | {ds} |\n")
        lines.append('\n')
open(os.path.join(AUDIT,'feature-coverage.md'),'w').write(''.join(lines))
print('coverage written')
