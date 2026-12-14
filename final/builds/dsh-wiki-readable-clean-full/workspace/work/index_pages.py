import re, urllib.parse
from corpus import CAT
from data import PRODUCTS, UNITS, PRODUCT_BY_ID
from specs_features import FEATURES, DOMAINS, DOMAIN_BY_ID
from procedures import PROCEDURES
from notes import DOMAIN_INTRO

def esc(s):
    s = str(s).replace('\n',' ').strip()
    return s.replace('|','\\|')

def page_meta(pid, title, typ, aliases):
    import json
    return '---\n' + json.dumps({'id':pid,'title':title,'type':typ,'aliases':aliases}, ensure_ascii=False) + '\n---\n\n'

def nav(extra):
    if extra == "[Home](index.md)":
        return "[Home](index.md)\n\n"
    return f"[Home](index.md) · {extra}\n\n"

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

def index_page():
    meta=page_meta('home','Rho-Bank policy wiki','index',['Rho-Bank wiki','Bank policy wiki'])
    lines=[meta, "# Rho-Bank policy wiki\n\n",
           "A source-backed reference built from 698 supplied Rho-Bank articles. This page is the compact starting directory; exhaustive lists live on child directory pages.\n\n",
           "**Scope:** English-language policy reference for a customer assistant. **Evidence:** the supplied originals; no outside knowledge. **Status:** compiled from the full 698-article corpus, with unresolved conflicts left visible.\n\n"]
    lines.append("## Start here\n\n")
    lines.append("| If you need… | Open |\n|---|---|\n")
    lines.append("| A specific product’s rules, fees and limits | [Product directory](product-index.md) |\n")
    lines.append("| To compare a feature across products | [Feature directory](feature-index.md) |\n")
    lines.append("| A step-by-step process | [Procedure directory](procedure-index.md) |\n")
    lines.append("| A source article or original JSON | [Source directory — all 698](source-index.md) |\n")
    lines.append('\n')
    lines.append("## Browse by domain\n\n")
    lines.append("| Domain | What it covers |\n|---|---|\n")
    for d in DOMAINS:
        lines.append(f"| [{esc(d['title'])}](domain-{d['slug']}.md) | {esc(DOMAIN_INTRO[d['id']].split('.')[0])}. |\n")
    lines.append('\n')
    lines.append("## How to use this wiki\n\n")
    lines.append("1. **Identify the product.** Product names are specific (Blue Account, Green Account (checking), Green Account (savings), Business Silver Rewards Card). Do not collapse accounts that share a colour.\n")
    lines.append("2. **Open the product page.** It carries the product’s fees, limits and exceptions with the source section beside each rule.\n")
    lines.append("3. **Open the feature page** when the customer is comparing products or when the rule depends on a relationship (linked checking, card bonus, referral). The same rule reference appears on both pages.\n")
    lines.append("4. **Open the original** before answering a specific policy question. Source links open the generated section page; the original JSON is linked beside it.\n")
    lines.append("5. **Treat unknowns as unknowns.** BNPL Bronze/Gold/Platinum/Silver and several business-savings values are placeholders in the originals. Do not fill them from the title or from another product.\n\n")
    lines.append("## Audit and verification\n\n")
    lines.append("The rule ledger is available as a [plain audit link](../audit/units.jsonl). The remaining audit artifacts are referenced as code paths: `audit/summary.md` (source review and conflicts), `audit/verification.json` (link and quote checks), `audit/source-coverage.tsv` and `audit/feature-coverage.md` (coverage reports).\n")
    lines.append('\n*The wiki is a summary of the supplied originals. If a visible rule and a source passage conflict, the source controls; the conflict is recorded in the audit summary.*\n')
    return ''.join(lines)

def product_index_page():
    meta=page_meta('product-index','Product directory','index',['All products','Product index'])
    lines=[meta, "# Product directory\n\n", nav("[Feature directory](feature-index.md) · [Procedure directory](procedure-index.md) · [Source directory](source-index.md)")]
    lines.append("All 57 documented products, grouped by product-family domain. Open a product page for its rules, fees, limits and exact source sections.\n\n")
    for d in DOMAINS:
        prods=[p for p in PRODUCTS if p['domain']==d['id']]
        if not prods: continue
        lines.append(f"## [{esc(d['title'])}](domain-{d['slug']}.md)\n\n")
        lines.append("| Product | Tier | What it is |\n|---|---|---|\n")
        for p in prods:
            lines.append(f"| [{esc(p['name'])}](product-{p['id']}.md) | {esc(p['tier'])} | {esc(p['summary'])} |\n")
        lines.append('\n')
    lines.append("## Related directories\n\n- [Feature directory](feature-index.md) — compare a rule across products.\n- [Procedure directory](procedure-index.md) — step-by-step processes.\n- [Source directory](source-index.md) — all 698 originals.\n")
    return ''.join(lines)

def feature_index_page():
    meta=page_meta('feature-index','Feature directory','index',['All features','Feature index'])
    lines=[meta, "# Feature directory\n\n", nav("[Product directory](product-index.md) · [Procedure directory](procedure-index.md) · [Source directory](source-index.md)")]
    lines.append("The 32 cross-product features used to compare products. Each feature page states its question, the discriminator to ask first, the supported product rules and the unresolved differences.\n\n")
    lines.append("| Feature | Question it answers | Product memberships |\n|---|---|---:|\n")
    for f in FEATURES:
        pm=len({u['product_id'] for u in UNITS if u['feature']==f['id'] and u['product_id']})
        lines.append(f"| [{esc(f['title'])}](feature-{f['slug']}.md) | {esc(f['question'])} | {pm} |\n")
    lines.append('\n## Related directories\n\n- [Product directory](product-index.md) — all 57 products.\n- [Procedure directory](procedure-index.md) — step-by-step processes.\n- [Source directory](source-index.md) — all 698 originals.\n')
    return ''.join(lines)

def procedure_index_page():
    meta=page_meta('procedure-index','Procedure directory','index',['All procedures','Procedure index'])
    lines=[meta, "# Procedure directory\n\n", nav("[Product directory](product-index.md) · [Feature directory](feature-index.md) · [Source directory](source-index.md)")]
    lines.append("Step-by-step operational pages. Each procedure states its scope, conditions, exceptions, the rules it uses and its source articles.\n\n")
    lines.append("| Procedure | Scope | Question it answers |\n|---|---|---|\n")
    for proc in PROCEDURES:
        lines.append(f"| [{esc(proc['title'])}](procedure-{proc['slug']}.md) | {esc(proc['scope'])} | {esc(proc['question'])} |\n")
    lines.append('\n## Related directories\n\n- [Product directory](product-index.md) — all 57 products.\n- [Feature directory](feature-index.md) — cross-product comparisons.\n- [Source directory](source-index.md) — all 698 originals.\n')
    return ''.join(lines)

def source_index_page():
    meta=page_meta('source-index','Source directory — all 698 articles','index',['All sources','Source index','698 originals'])
    lines=[meta, "# Source directory — all 698 articles\n\n", nav("[Product directory](product-index.md) · [Feature directory](feature-index.md) · [Procedure directory](procedure-index.md)")]
    lines.append("Every supplied article is linked twice: the generated section page (with the `#s1` anchor used by rule citations) and the original JSON under `documents/`. Product pages also link the exact sections used for each rule.\n\n")
    fams={}
    for d,info in CAT.items():
        did=info['doc_id']
        m=re.match(r'doc_(.+?)_\d+$',did)
        fam=m.group(1) if m else 'other'
        fams.setdefault(fam,[]).append(d)
    for fam in sorted(fams):
        ds=sorted(fams[fam])
        lines.append(f"## {family_label(fam, ds)} ({len(ds)})\n\n")
        for d in ds:
            did=CAT[d]['doc_id']
            lines.append(f"- [{esc(CAT[d]['title'])}](../sources/{d}.html#s1) — {d} — [original JSON](<../documents/{did}.json>)\n")
        lines.append('\n')
    lines.append("## Related directories\n\n- [Product directory](product-index.md) — all 57 products.\n- [Feature directory](feature-index.md) — cross-product comparisons.\n- [Procedure directory](procedure-index.md) — step-by-step processes.\n")
    return ''.join(lines)
