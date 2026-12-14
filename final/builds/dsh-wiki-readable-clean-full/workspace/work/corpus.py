import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = {r['doc_index']: r for r in json.load(open(os.path.join(ROOT,'input/catalog.json')))}
ROWS = [json.loads(l) for l in open(os.path.join(ROOT,'host/build/passages.jsonl'))]
BYDOC = {}
for r in ROWS:
    BYDOC.setdefault(r['doc_index'], []).append(r)

def norm(s):
    s = s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"')
    s = s.replace('\u2014','-').replace('\u2013','-').replace('\u2011','-').replace('\u00a0',' ')
    return re.sub(r'\s+', ' ', s).strip()

def find(doc_index, needle, occurrence=0):
    """Return (passage_id, section_index, exact line) containing needle (normalized substring)."""
    n = norm(needle)
    hits = []
    for r in BYDOC[doc_index]:
        for line in r['text'].split('\n'):
            if n in norm(line):
                hits.append((r['passage_id'], r['section_index'], line.strip(), r['url']))
    if not hits:
        raise KeyError(f"NOT FOUND {doc_index}: {needle}")
    if len(hits) > 1:
        # prefer exact-ish shortest line, but report ambiguity only if asked
        pass
    return hits[min(occurrence, len(hits)-1)]

def url(doc_index, passage_id):
    for r in BYDOC[doc_index]:
        if r['passage_id'] == passage_id:
            return r['url']
    raise KeyError(passage_id)
