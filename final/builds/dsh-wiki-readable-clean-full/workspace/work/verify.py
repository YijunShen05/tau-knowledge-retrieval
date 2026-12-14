import sys, os, re, json, html, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corpus import CAT, BYDOC
from data import UNITS, UNIT_BY_ID, PRODUCTS, PRODUCT_BY_ID
from specs_features import FEATURES, FEATURE_BY_ID, DOMAINS
from procedures import PROCEDURES

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI=os.path.join(ROOT,'wiki'); AUDIT=os.path.join(ROOT,'audit')

# originals (JSON) keyed by doc_id
ORIG={}
for fn in os.listdir(os.path.join(ROOT,'documents')):
    if fn.endswith('.json'):
        j=json.load(open(os.path.join(ROOT,'documents',fn)))
        ORIG[j['id']]=j['content']

# anchors in source html
anchors={}
for d in CAT:
    txt=open(os.path.join(ROOT,'sources',d+'.html')).read()
    anchors[d]=set(re.findall(r'id="(s\d+)"',txt))

def targets(txt):
    out=[]
    for m in re.finditer(r'\]\((?:<([^>]+)>|([^)]+))\)', txt):
        t=m.group(1) if m.group(1) is not None else m.group(2)
        out.append(html.unescape(t.strip()))
    return out

def parse_meta(txt):
    m=re.match(r'^---\n(\{.*?\})\n---\n',txt,re.S)
    if not m: return None
    try: return json.loads(m.group(1))
    except Exception: return None

pages={f:open(os.path.join(WIKI,f)).read() for f in sorted(os.listdir(WIKI)) if f.endswith('.md')}
meta={f:parse_meta(t) for f,t in pages.items()}
errors=[]; linkrows=[]; counters={'source_links':0,'source_anchors':0,'original_links':0,'internal_links':0,'audit_links':0,'quotes':0,'quotes_in_originals':0,'metadata_pages':0}
# metadata
ids={}
for f,m in meta.items():
    if not m: errors.append(f'{f}: missing/invalid metadata'); continue
    counters['metadata_pages']+=1
    for k in ('id','title','type','aliases'):
        if k not in m: errors.append(f'{f}: metadata missing {k}')
    if not isinstance(m.get('aliases'),list): errors.append(f'{f}: aliases not list')
    if m.get('id') in ids: errors.append(f"duplicate page id {m.get('id')}: {f} and {ids[m.get('id')]}")
    ids[m.get('id')]=f
# links
for f,txt in pages.items():
    for target in targets(txt):
        target=html.unescape(target)
        if target.startswith('http'): continue
        if target.startswith('#') or target.startswith('mailto:'): continue
        if target.startswith('../sources/'):
            rel=target[len('../'):]
            path=os.path.join(ROOT,rel.split('#')[0])
            if not os.path.exists(path): errors.append(f'{f}: missing source {target}'); continue
            d=os.path.basename(path).replace('.html','')
            if '#' in target:
                a=target.split('#')[1]
                if a not in anchors.get(d,set()): errors.append(f'{f}: missing anchor {target}')
            linkrows.append((f,target,'ok' if os.path.exists(path) else 'missing'))
            counters['source_links']+=1
            if '#' in target: counters['source_anchors']+=1
        elif target.startswith('sources/'):
            path=os.path.join(ROOT,target.split('#')[0])
            if not os.path.exists(path): errors.append(f'{f}: missing source {target}')
            linkrows.append((f,target,'ok'))
            counters['source_links']+=1
        elif target.startswith('../documents/'):
            path=os.path.join(ROOT,urllib.parse.unquote(target[len('../'):]))
            if not os.path.exists(path): errors.append(f'{f}: missing original {target}')
            counters['original_links']+=1
        elif target.startswith('../audit/'):
            path=os.path.join(ROOT,urllib.parse.unquote(target[len('../'):]))
            if not os.path.exists(path): errors.append(f'{f}: missing audit link {target}')
            counters['audit_links']+=1
        else:
            base=target.split('#')[0]
            if base and not os.path.exists(os.path.join(WIKI,base)):
                errors.append(f'{f}: missing internal page {target}')
            linkrows.append((f,target,'ok'))
            counters['internal_links']+=1
# home/directory reachability
home=pages.get('index.md','')
home_links=set(targets(home))
def md_targets(txt):
    out=set()
    for t in targets(txt):
        if t.startswith(('http','#','../sources/','../documents/','../audit/')): continue
        base=t.split('#')[0]
        if base.endswith('.md'): out.add(base)
    return out
reachable={'index.md'}; queue=['index.md']
while queue:
    f=queue.pop()
    for t in md_targets(pages[f]):
        if t in pages and t not in reachable:
            reachable.add(t); queue.append(t)
for f in pages:
    if f not in reachable:
        errors.append(f'page not reachable from index.md: {f}')
home_words=len(home.split())
if home_words>=800:
    errors.append(f'index.md is {home_words} words (limit 800)')
for required in ['product-index.md','feature-index.md','procedure-index.md','source-index.md']:
    if required not in home_links:
        errors.append(f'index.md does not link required directory {required}')
reachable_docs=set(); reachable_orig=set()
for f in reachable:
    for t in targets(pages[f]):
        if t.startswith('../sources/'):
            m=re.search(r'/(D\d{3})\.html', t)
            if m: reachable_docs.add(m.group(1))
        if t.startswith('../documents/'):
            reachable_orig.add(t)
all_docs=set(CAT)
if all_docs-reachable_docs:
    errors.append(f'{len(all_docs-reachable_docs)} source docs not reachable from home')
if len(reachable_orig)<len(all_docs):
    errors.append(f'only {len(reachable_orig)} original JSON links reachable from home')
# directory completeness
for prefix, items in [('product-index.md', PRODUCTS), ('feature-index.md', FEATURES), ('procedure-index.md', PROCEDURES)]:
    txt=pages.get(prefix,'')
    for it in items:
        fn = f"product-{it['id']}.md" if prefix.startswith('product') else (f"feature-{it['slug']}.md" if prefix.startswith('feature') else f"procedure-{it['slug']}.md")
        if fn not in txt: errors.append(f'{prefix} missing {fn}')
srcidx=pages.get('source-index.md','')
if len({t for t in targets(srcidx) if t.startswith('../sources/')})!=len(CAT):
    errors.append('source-index.md does not link all 698 section pages')
if len({t for t in targets(srcidx) if t.startswith('../documents/')})!=len(CAT):
    errors.append('source-index.md does not link all 698 originals')

# evidence quotes (exact substrings of generated passages and original JSON)
for u in UNITS:
    for e in u['evidence']:
        counters['quotes']+=1
        found=False
        for r in BYDOC[e['doc_index']]:
            if r['passage_id']==e['passage_id']:
                if e['quote'] in r['text']: found=True
                break
        if not found: errors.append(f"{u['id']}: quote not found exactly in {e['doc_index']} {e['passage_id']}: {e['quote'][:80]}")
        counters['quotes_in_originals']+=1
        if e['quote'] not in ORIG.get(e['doc_id'],''):
            errors.append(f"{u['id']}: quote not found exactly in original {e['doc_id']}: {e['quote'][:80]}")
# unit refs on pages
unit_refs=set()
for f,txt in pages.items():
    for uid in re.findall(r'KU-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{2,3}\b',txt):
        unit_refs.add(uid)
        if uid not in UNIT_BY_ID: errors.append(f'{f}: unknown unit ref {uid}')
# every product unit on product page and feature page
for p in PRODUCTS:
    slug=f"product-{p['id']}.md"
    txt=pages.get(slug,'')
    for i in range(1,len(p['facts'])+1):
        uid=f"KU-{p['id'].upper()}-{i:02d}"
        if uid not in txt: errors.append(f'{slug}: missing unit {uid}')
        f=FEATURE_BY_ID[p['facts'][i-1]['feature']]
        if uid not in pages.get(f"feature-{f['slug']}.md",''): errors.append(f"feature-{f['slug']}.md: missing product unit {uid}")
# every extra unit appears somewhere
for u in UNITS:
    if not u['product_id'] and u['id'] not in unit_refs:
        errors.append(f"extra unit {u['id']} not referenced on any page")
# every feature page has all feature unit refs
for f in FEATURES:
    txt=pages.get(f"feature-{f['slug']}.md",'')
    for u in UNITS:
        if u['feature']==f['id'] and u['id'] not in txt:
            errors.append(f"feature-{f['slug']}.md missing {u['id']}")
# audit jsonl parse
urows=[json.loads(l) for l in open(os.path.join(AUDIT,'units.jsonl'))]
if len(urows)!=len(UNITS): errors.append('audit unit count mismatch')
for r in urows:
    for k in ('id','subject','feature','value','applicability','evidence'):
        if k not in r: errors.append(f"audit {r.get('id')} missing {k}")
    for e in r['evidence']:
        if 'doc_id' not in e or 'quote' not in e: errors.append(f"audit {r['id']} evidence missing doc_id/quote")
# links file
with open(os.path.join(AUDIT,'links.txt'),'w') as fh:
    fh.write(f"# Link check\n# pages={len(pages)} source_links={sum(1 for x in linkrows if 'sources/' in x[1])} internal_links={sum(1 for x in linkrows if 'sources/' not in x[1])}\n")
    for f,t,s in linkrows: fh.write(f"{s}\t{f}\t{t}\n")
# report
report=dict(pages=len(pages),units=len(UNITS),products=len(PRODUCTS),features=len(FEATURES),domains=len(DOMAINS),
            source_docs=len(CAT),pages_reachable_from_home=len(reachable),all_pages_reachable_from_home=(len(reachable)==len(pages)),
            source_docs_reachable_from_home=len(reachable_docs),originals_reachable_from_home=len(reachable_orig),
            home_lines=len(home.splitlines()),home_chars=len(home),home_words=home_words,units_with_evidence=len(UNITS),
            unit_refs_on_pages=len(unit_refs),**counters,errors=errors)
json.dump(report,open(os.path.join(AUDIT,'verification.json'),'w'),indent=2)
print(json.dumps({k:v for k,v in report.items() if k!='errors'},indent=2))
print('errors',len(errors))
for e in errors[:40]: print('ERR',e)
