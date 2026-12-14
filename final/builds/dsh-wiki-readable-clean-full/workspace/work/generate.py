import sys, os, json, re, html, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corpus import CAT, BYDOC
from data import PRODUCTS, PRODUCT_BY_ID, UNITS, UNIT_BY_ID
from specs_features import FEATURES, FEATURE_BY_ID, DOMAINS, DOMAIN_BY_ID
from notes import DOMAIN_INTRO, FEATURE_CHOOSE, FEATURE_CONFLICTS, DOMAIN_EXTRA_FEATURES, DOMAIN_PROCEDURES, FEATURE_PRODUCT_SCOPE, FEATURE_ASK
from procedures import PROCEDURES
from index_pages import index_page, product_index_page, feature_index_page, procedure_index_page, source_index_page

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(ROOT, 'wiki')
AUDIT = os.path.join(ROOT, 'audit')
os.makedirs(WIKI, exist_ok=True); os.makedirs(AUDIT, exist_ok=True)

GROUPS = [
 ('Fees and pricing', ['F01','F02','F03','F31']),
 ('Interest and APY bonuses', ['F04','F05']),
 ('Moving money', ['F06','F07','F11','F23']),
 ('Cards, security and controls', ['F12','F13','F21','F26']),
 ('Credit and rewards', ['F14','F15','F16','F17','F18','F19','F20','F27','F32']),
 ('Buy now, pay later', ['F22']),
 ('Account lifecycle and servicing', ['F08','F09','F10','F24','F25','F28','F29','F30']),
]

def esc(s):
    s = str(s).replace('\n',' ').strip()
    s = s.replace('|','\\|')
    return s

def src_link(u):
    e = u['evidence'][0]
    sec = e['passage_id'][0]  # not used
    m = re.search(r'#s(\d+)$', e['url'])
    anchor = m.group(1) if m else '1'
    return f"[{e['doc_index']} §{anchor}](../{e['url']})"

def src_links(u):
    out=[]
    for e in u['evidence']:
        m=re.search(r'#s(\d+)$', e['url']); anchor=m.group(1) if m else '1'
        out.append(f"[{e['doc_index']} §{anchor}](../{e['url']})")
    return ', '.join(out)

def unit_kind(u):
    if u.get('strength') and u['strength'] != 'stated rule':
        return u['strength']
    return 'Rule'

def page_meta(pid, title, typ, aliases):
    return '---\n' + json.dumps({'id':pid,'title':title,'type':typ,'aliases':aliases}, ensure_ascii=False) + '\n---\n\n'

def nav(extra):
    if extra == "[Home](index.md)":
        return "[Home](index.md)\n\n"
    return f"[Home](index.md) · {extra}\n\n"

def product_units(p):
    return [UNIT_BY_ID[f"KU-{p['id'].upper()}-{i:02d}"] for i in range(1,len(p['facts'])+1)]

def prose(s):
    return str(s).replace('\n',' ').strip()

def cite(u):
    e=u['evidence'][0]
    m=re.search(r'#s(\d+)$', e['url'])
    anchor=m.group(1) if m else '1'
    return f"([{e['doc_index']} §{anchor}](../{e['url']}); `{u['id']}`)"

def rule_lead(u):
    tag=u.get('strength','')
    lead=f"**{prose(u['label'])}.** {prose(u['value'])}"
    if tag in ('Estimate','Unknown','Conflicting','Time-bound'):
        lead=f"*{tag}.* "+lead
    if u.get('conditions'):
        lead += ' Conditions: '+prose(u['conditions'])
    if u.get('exceptions'):
        lead += ' Exceptions: '+prose(u['exceptions'])
    return lead

def product_page(p):
    slug = 'product-' + p['id']
    meta = page_meta(slug, p['name'], 'product', p['aliases'])
    dom = DOMAIN_BY_ID[p['domain']]
    lines=[meta, f"# {p['name']}\n\n"]
    lines.append(nav(f"[{dom['title']}](domain-{dom['slug']}.md) · [All products](product-index.md)"))
    lines.append(f"**Product family:** {dom['title']} · **Tier:** {p['tier']}\n\n")
    lines.append("**Question this page answers:** What rules, prices and limits apply to this product?\n\n")
    lines.append(p['summary']+'\n\n')
    lines.append("## Rules by area\n\n")
    lines.append("Rules are grouped by the feature area they answer. A single rule is stated as a paragraph; related rules are short bullets. Each rule keeps its exact source section and stable unit reference. Tags such as *Conflicting*, *Unknown*, *Estimate* or *Time-bound* mark source uncertainty or a bounded scope.\n\n")
    for gname, fids in GROUPS:
        rows=[]
        for fid in fids:
            us=[u for u in product_units(p) if u['feature']==fid]
            if not us: continue
            f=FEATURE_BY_ID[fid]
            rows.append(f"### [{f['title']}](feature-{f['slug']}.md)\n\n")
            if len(us)==1:
                u=us[0]
                rows.append(f"{rule_lead(u)} {cite(u)}\n\n")
            else:
                for u in us:
                    rows.append(f"- {rule_lead(u)} {cite(u)}\n")
                rows.append('\n')
        if rows:
            lines.append(f"## {gname}\n\n")
            lines.extend(rows)
    # unique rules
    all_units=product_units(p)
    feat_product_count={}
    for u in UNITS:
        if u['product_id']:
            feat_product_count.setdefault(u['feature'],set()).add(u['product_id'])
    unique=[u for u in all_units if len(feat_product_count.get(u['feature'],set()))==1]
    if unique:
        ufids=[]
        for u in unique:
            if u['feature'] not in ufids: ufids.append(u['feature'])
        lines.append("## Product-only features\n\nThese feature areas are documented for this product and have no other product membership in the corpus. The rules remain in the sections above; this is the single-product navigation list.\n\n")
        for fid in ufids:
            f=FEATURE_BY_ID[fid]
            us=[u for u in unique if u['feature']==fid]
            lines.append(f"- [{f['title']}](feature-{f['slug']}.md) — {', '.join(src_link(u) for u in us)}\n")
        lines.append('\n')
    if p['unknowns']:
        lines.append("## Open questions in the source\n\n")
        for x in p['unknowns']:
            lines.append(f"- {x}\n")
        lines.append('\n')
    # feature navigation
    lines.append("## Features on this page\n\n")
    seen=[]
    for u in all_units:
        if u['feature'] not in seen: seen.append(u['feature'])
    for fid in seen:
        f=FEATURE_BY_ID[fid]
        lines.append(f"- [{f['title']}](feature-{f['slug']}.md)\n")
    lines.append('\n')
    # cross-product features that apply by scope but are not in the product article
    scope_extra=[]
    for fid, pids in FEATURE_PRODUCT_SCOPE.items():
        if p['id'] in pids and fid not in seen: scope_extra.append(fid)
    if scope_extra:
        lines.append("## Cross-product features that apply here\n\nThese feature pages apply to this product by scope. The product article does not repeat their procedure rules, so open the feature page or procedure for the operative steps.\n\n")
        for fid in scope_extra:
            ff=FEATURE_BY_ID[fid]
            lines.append(f"- [{ff['title']}](feature-{ff['slug']}.md)\n")
        lines.append('\n')
    # related products
    sibs=[q for q in PRODUCTS if q['domain']==p['domain'] and q['id']!=p['id']]
    if sibs:
        lines.append(f"## Other {dom['title'].lower()}\n\n")
        for q in sibs:
            lines.append(f"- [{q['name']}](product-{q['id']}.md) — {q['tier']}\n")
        lines.append('\n')
    # sources
    lines.append("## Source articles for this product\n\n")
    for d in p['docs']:
        title=CAT[f'D{d:03d}']['title']
        lines.append(f"- [{esc(title)}](../sources/D{d:03d}.html#s1) — D{d:03d}\n")
    lines.append('\n')
    lines.append("## Audit\n\n")
    lines.append("- Rule ledger: `audit/units.jsonl` — every rule on this page is registered there.\n")
    lines.append("- Source review: `audit/summary.md`.\n")
    return ''.join(lines)

def feature_page(f):
    slug='feature-'+f['slug']
    meta=page_meta(slug, f['title'], 'feature', [])
    lines=[meta, f"# {f['title']}\n\n", nav("[All features](feature-index.md)")]
    lines.append(f"**Question this page answers:** {f['question']}\n\n")
    lines.append(f["short"]+'\n\n')
    if FEATURE_ASK.get(f['id']):
        lines.append(f"**Ask first:** {FEATURE_ASK[f['id']]}\n\n")
    lines.append("## How to choose\n\n")
    for b in FEATURE_CHOOSE.get(f['id'],[]):
        lines.append(f"- {b}\n")
    lines.append('\n')
    us=[u for u in UNITS if u['feature']==f['id'] and u['product_id']]
    lines.append("## Rules by product family\n\n")
    if us:
        lines.append("Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.\n\n")
    else:
        lines.append("This is a cross-product procedure rather than a product-specific value. The registered rules are listed under Cross-product rules and exceptions below; the products this feature applies to are listed separately at the end.\n\n")
    for d in DOMAINS:
        dus=[u for u in us if u['domain']==d['id']]
        if not dus: continue
        lines.append(f"### [{d['title']}](domain-{d['slug']}.md)\n\n")
        lines.append("| Product | Rule | Detail | Applies to | Basis | Source | Ref |\n|---|---|---|---|---|---|---|\n")
        for u in dus:
            p=PRODUCT_BY_ID[u['product_id']]
            lines.append(f"| [{esc(p['name'])}](product-{p['id']}.md) | {esc(u['label'])} | {esc(u['value'])} | {esc(u['applicability'])} | {unit_kind(u)} | {src_link(u)} | `{u['id']}` |\n")
        lines.append('\n')
    extra=[u for u in UNITS if u['feature']==f['id'] and not u['product_id']]
    if extra:
        lines.append("## Cross-product rules and exceptions\n\n")
        for u in extra:
            lines.append(f"- **{esc(u['subject'])}.** {esc(u['value'])} Applies to: {esc(u['applicability'])}. ({src_link(u)}; `{u['id']}`)\n")
        lines.append('\n')
    if FEATURE_CONFLICTS.get(f['id']):
        lines.append("## Unresolved differences\n\n")
        for c in FEATURE_CONFLICTS[f['id']]:
            lines.append(f"- {c}\n")
        lines.append('\n')
    # products
    pids=[]
    for u in us:
        if u['product_id'] not in pids: pids.append(u['product_id'])
    if pids:
        lines.append("## Products with documented rules\n\n")
        for pid in pids:
            p=PRODUCT_BY_ID[pid]
            lines.append(f"- [{p['name']}](product-{p['id']}.md) — {p['tier']}\n")
        lines.append('\n')
    scope=[pid for pid in FEATURE_PRODUCT_SCOPE.get(f['id'],[]) if pid not in pids]
    if scope:
        lines.append("## Where this feature applies\n\nThese links establish scope, not a product-specific rule. The operative rule is above or in the linked procedure.\n\n")
        for pid in scope:
            p=PRODUCT_BY_ID[pid]
            lines.append(f"- [{p['name']}](product-{p['id']}.md) — {p['tier']}\n")
        lines.append('\n')
    # procedures
    rel=[]
    for proc in PROCEDURES:
        for uid in proc['units']:
            uu=UNIT_BY_ID.get(uid)
            if uu and uu['feature']==f['id']:
                rel.append(proc); break
    if rel:
        lines.append("## Procedures\n\n")
        for proc in rel:
            lines.append(f"- [{proc['title']}](procedure-{proc['slug']}.md)\n")
        lines.append('\n')
    lines.append("## Audit\n\n- Registered units: `audit/units.jsonl` — this feature's rules are registered there.\n- Source review: `audit/summary.md`.\n")
    return ''.join(lines)

def domain_page(d):
    slug='domain-'+d['slug']
    meta=page_meta(slug, d['title'], 'domain', [d['title']+' products'])
    lines=[meta, f"# {d['title']}\n\n", nav("[All products](product-index.md) · [All features](feature-index.md)")]
    lines.append(f"**Question this domain answers:** Which products belong here, what do they share, and where do they differ?\n\n")
    lines.append(DOMAIN_INTRO[d['id']]+'\n\n')
    prods=[p for p in PRODUCTS if p['domain']==d['id']]
    if prods:
        lines.append("## Products\n\n")
        lines.append("| Product | Tier | What it is |\n|---|---|---|\n")
        for p in prods:
            lines.append(f"| [{esc(p['name'])}](product-{p['id']}.md) | {esc(p['tier'])} | {esc(p['summary'])} |\n")
        lines.append('\n')
    # features with memberships
    fids=[]
    for u in UNITS:
        if u['product_id'] and PRODUCT_BY_ID[u['product_id']]['domain']==d['id'] and u['feature'] not in fids:
            fids.append(u['feature'])
    # include cross-cutting features represented by extra units? Only supported memberships.
    if fids:
        lines.append("## Feature map\n\nOnly features with a supported membership in this domain are shown. A feature that exists only on a single product still has a row because the rule is documented.\n\n")
        lines.append("| Feature | Products in this domain | Why it matters |\n|---|---|---|\n")
        for fid in fids:
            f=FEATURE_BY_ID[fid]
            ps=[]
            for u in UNITS:
                if u['feature']==fid and u['product_id'] and PRODUCT_BY_ID[u['product_id']]['domain']==d['id'] and u['product_id'] not in ps:
                    ps.append(u['product_id'])
            names=', '.join(f"[{PRODUCT_BY_ID[x]['name']}](product-{x}.md)" for x in ps)
            lines.append(f"| [{esc(f['title'])}](feature-{f['slug']}.md) | {names} | {esc(f['short'])} |\n")
        lines.append('\n')
    extra_fids=[x for x in DOMAIN_EXTRA_FEATURES.get(d['id'],[]) if x not in fids]
    if extra_fids:
        lines.append("## Cross-cutting feature pages\n\nThese features apply in this domain but are not tied to one product row above.\n\n")
        for fid in extra_fids:
            ff=FEATURE_BY_ID[fid]
            lines.append(f"- [{ff['title']}](feature-{ff['slug']}.md) — {ff['short']}\n")
        lines.append('\n')
    proc_slugs=DOMAIN_PROCEDURES.get(d['id'],[])
    if proc_slugs:
        lines.append("## Procedures\n\n")
        by_slug={pr['slug']:pr for pr in PROCEDURES}
        for ps in proc_slugs:
            pr=by_slug[ps]
            lines.append(f"- [{pr['title']}](procedure-{pr['slug']}.md)\n")
        lines.append('\n')
    # cross-cutting units in this domain
    extra=[u for u in UNITS if not u['product_id'] and u.get('domain')==d['id']]
    if extra:
        lines.append("## Cross-cutting rules\n\n")
        for u in extra:
            lines.append(f"- **{esc(u['subject'])}.** {esc(u['value'])} ({src_link(u)}; `{u['id']}`)\n")
        lines.append('\n')
    lines.append("## Audit\n\n- Domain membership is derived from the product registry; the rule ledger is `audit/units.jsonl`.\n")
    return ''.join(lines)

def procedure_page(proc):
    slug='procedure-'+proc['slug']
    meta=page_meta(slug, proc['title'], 'procedure', [proc['scope']])
    lines=[meta, f"# {proc['title']}\n\n", nav("[Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)")]
    lines.append(f"**Scope:** {proc['scope']}\n\n**Question this procedure answers:** {proc['question']}\n\n")
    lines.append(proc['intro']+'\n\n')
    lines.append("## Steps\n\n")
    for i,s in enumerate(proc['steps'],1):
        lines.append(f"{i}. {s}\n")
    lines.append('\n## Conditions\n\n')
    for c in proc['conditions']: lines.append(f"- {c}\n")
    if proc['exceptions']:
        lines.append('\n## Exceptions and limits\n\n')
        for c in proc['exceptions']: lines.append(f"- {c}\n")
    if proc['units']:
        lines.append('\n## Rules used\n\n')
        lines.append("| Rule | Detail | Applicability | Source | Ref |\n|---|---|---|---|---|\n")
        for uid in proc['units']:
            u=UNIT_BY_ID[uid]
            lines.append(f"| {esc(u['subject'])} | {esc(u['value'])} | {esc(u['applicability'])} | {src_link(u)} | `{u['id']}` |\n")
    lines.append('\n## Source articles\n\n')
    for d in proc['docs']:
        title=CAT[f'D{d:03d}']['title']
        lines.append(f"- [{esc(title)}](../sources/D{d:03d}.html#s1) — D{d:03d}\n")
    if proc['notes']:
        lines.append('\n## Notes\n\n')
        for n in proc['notes']: lines.append(f"- {n}\n")
    lines.append('\n## Audit\n\n- Source review: `audit/summary.md`.\n')
    return ''.join(lines)

FAMILY_LABELS = {
 'bank_accounts_bank_accounts_(general)':'General bank account policies',
 'checking_accounts_checking_accounts_(general)':'General checking policies',
 'credit_cards_credit_cards_(general)':'General credit card policies',
 'credit_cards_credit_card_account_logistics':'Credit card account servicing',
 'credit_cards_credit_card_replacements':'Credit card replacements',
 'business_savings_accounts_joint_business_holders_+_user_roles':'Business joint holders and user roles',
 'business_savings_accounts_automatic_sweep_program':'Automatic Sweep program',
 'personal_subscriptions_rho_bank_plus':'Rho Bank Plus',
 'customer_support_special_support_codes':'Internal support codes',
 'everyone_pay_everyone_pay':'Everyone Pay core service',
 'everyone_pay_qr_transfers':'Everyone Pay QR transfers',
 'everyone_pay_scheduled_payments':'Everyone Pay scheduled payments',
 'everyone_pay_sending_limits':'Everyone Pay sending limits',
 'everyone_pay_split-the-bill':'Everyone Pay Split-the-Bill',
 'everyone_pay_user_blocking':'Everyone Pay user blocking',
 'buy_now_pay_later_bnpl_management_dashboard':'BNPL Management Dashboard',
}

def family_label(fam, docs):
    if fam in FAMILY_LABELS: return FAMILY_LABELS[fam]
    for p in PRODUCTS:
        if any(int(d[1:]) in p['docs'] for d in docs):
            return p['name']
    return fam.replace('_',' ').title()

def write_pages():
    pages={}
    pages['index.md']=index_page()
    pages['product-index.md']=product_index_page()
    pages['feature-index.md']=feature_index_page()
    pages['procedure-index.md']=procedure_index_page()
    pages['source-index.md']=source_index_page()
    for p in PRODUCTS:
        pages[f"product-{p['id']}.md"]=product_page(p)
    for f in FEATURES:
        pages[f"feature-{f['slug']}.md"]=feature_page(f)
    for d in DOMAINS:
        pages[f"domain-{d['slug']}.md"]=domain_page(d)
    for proc in PROCEDURES:
        pages[f"procedure-{proc['slug']}.md"]=procedure_page(proc)
    for name,content in pages.items():
        with open(os.path.join(WIKI,name),'w') as fh:
            fh.write(content)
    return pages

def write_audit():
    with open(os.path.join(AUDIT,'units.jsonl'),'w') as fh:
        for u in UNITS:
            rec={k:u[k] for k in ['id','subject','value','applicability','evidence']}
            rec['feature']=u['feature_name']; rec['feature_id']=u['feature_id']; rec['feature_slug']=u['feature_slug']; rec['label']=u['label']
            rec['product_id']=u['product_id']; rec['domain']=u['domain']
            rec['conditions']=u['conditions']; rec['exceptions']=u['exceptions']
            rec['strength']=u['strength']; rec['unresolved']=u['unresolved']
            fh.write(json.dumps(rec,ensure_ascii=False)+'\n')

if __name__=='__main__':
    pages=write_pages(); write_audit()
    print('pages',len(pages),'units',len(UNITS))
