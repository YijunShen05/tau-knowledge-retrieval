import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corpus import CAT, find, BYDOC
from specs_features import FEATURES, FEATURE_BY_ID, DOMAINS, DOMAIN_BY_ID
import specs_checking, specs_savings, specs_business_checking, specs_business_savings, specs_cards, specs_other, specs_extra

PRODUCTS = []
for m in [specs_checking, specs_savings, specs_business_checking, specs_business_savings, specs_cards, specs_other]:
    PRODUCTS.extend(m.PRODUCTS)
PRODUCT_BY_ID = {p['id']: p for p in PRODUCTS}
PRODUCT_BY_NAME = {p['name']: p for p in PRODUCTS}

def ev(doc, needle):
    pid, sec, line, url = find(doc, needle)
    heading=''
    for r in BYDOC[doc]:
        if r['passage_id']==pid: heading=r['heading']; break
    return dict(doc_index=doc, doc_id=CAT[doc]['doc_id'], passage_id=pid, section_index=sec, heading=heading, quote=line, url=url)

def augment(unit, primary, value, extra_docs=None):
    import re as _re
    STOP=set('account accounts monthly annual fee fees free card cards credit debit plan plans program customer business personal reward rewards bonus bonuses limit limits minimum maximum available applied applies based within after before including source product products this that with from under over into your have will each when what where which their they more than also only other such same'.split())
    text=(unit['label']+' '+value).lower()
    kws=set()
    for w in _re.findall(r'[A-Za-z][A-Za-z-]{3,}', text):
        w=w.lower().strip('-')
        if len(w)>=4 and w not in STOP: kws.add(w)
    for w in _re.findall(r'\b[A-Z]{3,}\b', unit['label']+' '+value):
        kws.add(w.lower())
    toks=[t for t in _re.findall(r'\$?\d[\d,]*(?:\.\d+)?%?', value) if len(t)>=2]
    existing={e['quote'] for e in unit['evidence']}
    qtxt=' '.join(existing)
    for tok in toks:
        if tok in qtxt or tok.replace(',','') in qtxt.replace(',',''): continue
        docs=[primary['doc_index']] + [f'D{x:03d}' for x in (extra_docs or []) if f'D{x:03d}'!=primary['doc_index']]
        for dd in docs:
            for r in BYDOC[dd]:
                for line in r['text'].split('\n'):
                    line=line.strip()
                    if not line or tok not in line or line in existing: continue
                    ll=line.lower()
                    if kws and not any(k in ll for k in kws): continue
                    unit['evidence'].append(dict(doc_index=r['doc_index'],doc_id=CAT[r['doc_index']]['doc_id'],passage_id=r['passage_id'],section_index=r['section_index'],heading=r['heading'],quote=line,url=r['url']))
                    existing.add(line); qtxt+=' '+line
                    break
                if len(unit['evidence'])>=6: break
            if len(unit['evidence'])>=6: break
        if len(unit['evidence'])>=6: break


def clean_quote(q):
    import re as _re
    q=q.strip()
    q=_re.sub(r'^[-*]\s+','',q)
    q=_re.sub(r'^\d+[.)]\s+','',q)
    q=q.replace('**','').replace('__','').replace('`','')
    if q.startswith('|') and q.endswith('|'):
        q=' '.join(c.strip() for c in q.strip('|').split('|'))
    else:
        q=q.replace(' | ',' ')
    q=_re.sub(r'\s+',' ',q).strip()
    return q

def make_units():
    units = []
    for p in PRODUCTS:
        for i, f in enumerate(p['facts'], 1):
            uid = f"KU-{p['id'].upper()}-{i:02d}"
            evidence = [ev(f['doc'], f['needle'])]
            for d, n in f.get('extra', []):
                evidence.append(ev(d, n))
            unit=dict(
                id=uid,
                subject=p['name'],
                feature=f['feature'],
                feature_id=f['feature'],
                feature_name=FEATURE_BY_ID[f['feature']]['title'],
                feature_slug=FEATURE_BY_ID[f['feature']]['slug'],
                label=f['label'],
                value=f['value'],
                applicability=f.get('applicability', p['name']),
                product_id=p['id'],
                domain=p['domain'],
                evidence=evidence,
                conditions=f.get('conditions', ''),
                exceptions=f.get('exceptions', ''),
                strength=f.get('strength', 'stated rule'),
                unresolved=f.get('unresolved', ''),
            )
            augment(unit, evidence[0], unit['value'], p['docs'])
            units.append(unit)
    for u in specs_extra.UNITS:
        unit=dict(
            id=u['id'],
            subject=u['subject'],
            feature=u['feature'],
            feature_id=u['feature'],
            feature_name=FEATURE_BY_ID[u['feature']]['title'],
            feature_slug=FEATURE_BY_ID[u['feature']]['slug'],
            label=u.get('label', u['subject']),
            value=u['value'],
            applicability=u['applicability'],
            product_id='',
            domain=u.get('domain', ''),
            evidence=[ev(u['doc'], u['needle'])] + [ev(d,n) for d,n in u.get('extra',[])],
            conditions=u.get('conditions', ''),
            exceptions=u.get('exceptions', ''),
            strength=u.get('strength', 'stated rule'),
            unresolved=u.get('unresolved', ''),
        )
        augment(unit, unit['evidence'][0], unit['value'])
        units.append(unit)
    strengths = {
        'KU-RHO-BANK-PLUS-04':'Estimate',
        'KU-CHK-EVERGREEN-05':'Conflicting',
        'KU-SAV-BRONZE-07':'Conflicting',
        'KU-CHK-LIGHT-GREEN-06':'Conflicting',
        'KU-CARD-PLATINUM-01':'Conflicting',
        'KU-POL-067':'Time-bound','KU-POL-068':'Time-bound','KU-POL-069':'Time-bound','KU-POL-070':'Time-bound',
        'KU-EVERYONE-PAY-02':'Conflicting','KU-EVERYONE-PAY-04':'Conflicting','KU-EVERYONE-PAY-05':'Conflicting',
        'KU-EVERYONE-PAY-06':'Conflicting','KU-EVERYONE-PAY-07':'Conflicting','KU-EVERYONE-PAY-08':'Conflicting',
        'KU-SAV-GOLD-04':'Conflicting','KU-SAV-PLATINUM-03':'Conflicting','KU-SAV-PLATINUM-PLUS-03':'Conflicting',
        'KU-BCHK-SKY-BLUE-01':'Conflicting','KU-BCHK-BEIGE-08':'Conflicting','KU-BCHK-TRUE-BLUE-08':'Conflicting',
        'KU-BSAV-DIAMOND-VAULT-05':'Conflicting','KU-SAV-DIAMOND-ELITE-04':'Conflicting',
    }
    for u in units:
        if u['id'] in strengths:
            u['strength'] = strengths[u['id']]
        if u['feature']=='F22' and u.get('product_id') in ('bnpl-bronze','bnpl-gold','bnpl-platinum','bnpl-silver'):
            u['strength'] = 'Unknown'
        if u['id']=='KU-BNPL-DIAMOND-05':
            u['strength'] = 'Conflicting'
    for u in units:
        seen=set(); dedup=[]
        for e in u['evidence']:
            key=(e['doc_index'],e['passage_id'],e['quote'])
            if key in seen: continue
            seen.add(key); dedup.append(e)
        u['evidence']=dedup
    return units

UNITS = make_units()
UNIT_BY_ID = {u['id']: u for u in UNITS}
