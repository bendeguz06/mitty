#!/usr/bin/env python3
"""Ledger management: upsert problem records, regenerate STATUS.md.

Usage:
  ledger.py upsert '<json>'           # merge fields into record with same slug (append-only log)
  ledger.py status                    # regenerate STATUS.md
  ledger.py show <slug>
  ledger.py list [STATUS]
  ledger.py scoreboard                # markdown table of SOLVED_*/PARTIAL results
  ledger.py readme                    # rewrite the scoreboard block in README.md
"""
import json, sys, os, datetime
from pathlib import Path
import sqlite3
from contextlib import closing
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
LEDGER = os.path.join(ROOT, 'ledger.jsonl')
STATUS = os.path.join(ROOT, 'STATUS.md')
ORDER = ['SOLVED_FORMAL','SOLVED_INFORMAL','PARTIAL','UNVERIFIED','IN_PROGRESS','OPEN','CANDIDATE',
         'STALLED','REJECTED','KNOWN_RESULT','ALREADY_SOLVED','AMBIGUOUS','SKIPPED']

def load():
    recs = {}
    if os.path.exists(LEDGER):
        for line in open(LEDGER):
            line=line.strip()
            if not line: continue
            r=json.loads(line)
            slug=r['slug']
            cur=recs.get(slug,{})
            # history is append-only
            hist=cur.get('history',[])
            for k,v in r.items():
                if k=='history': continue
                if k=='note' and v:
                    hist.append({'t':r.get('t'),'note':v})
                else:
                    cur[k]=v
            cur['history']=hist
            recs[slug]=cur
    for cur in recs.values():
        if cur.get('status') == 'SOLVED_FORMAL' and cur.get('frozen_fingerprint'):
            try:
                checked_target(cur['slug'], cur['frozen_fingerprint'], solved=True)
            except (ValueError, sqlite3.Error):
                cur['status'] = 'UNVERIFIED'
    return recs


def checked_target(slug, fingerprint, solved):
    """The CLI and ledger share a single authoritative local proof store."""
    from mitty.research import current, declaration
    path = Path(ROOT) / '.mitty/research.sqlite3'
    if not isinstance(fingerprint, str) or not path.is_file():
        raise ValueError("A current frozen target and its research store are required")
    with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)) as db:
        db.row_factory = sqlite3.Row
        fp, record = current(db, slug, fingerprint)
        if record['id'] != record['problem']:
            raise ValueError("An intermediate lemma cannot promote its parent")
        if solved:
            declaration(db, fp)

def upsert(obj):
    status = obj.get('status')
    if status is not None and status not in ORDER + ['LITCHECK', 'POLICY']:
        raise ValueError("Unknown ledger status")
    if status == 'SOLVED_INFORMAL':
        raise ValueError("New solved claims require Lean verification")
    if 'frozen_fingerprint' in obj or status in ('SOLVED_FORMAL', 'IN_PROGRESS'):
        checked_target(obj['slug'], obj.get('frozen_fingerprint'), solved=status != 'IN_PROGRESS')
    obj['t']=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    with open(LEDGER,'a') as f: f.write(json.dumps(obj,ensure_ascii=False)+'\n')

def status():
    recs=load()
    counts={}
    for r in recs.values(): counts[r.get('status','?')]=counts.get(r.get('status','?'),0)+1
    out=[]
    out.append(f"# STATUS — regenerated {datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='minutes')}\n")
    blocked=[r for r in recs.values() if r.get('blocked_on_human')]
    if blocked:
        out.append("## ⚠ QUESTIONS FOR THE HUMAN\n")
        for r in blocked: out.append(f"- **{r['slug']}**: {r['blocked_on_human']}")
        out.append("")
    out.append("## Counts per status\n")
    out.append("| status | count |\n|---|---|")
    for s in ORDER:
        if s in counts: out.append(f"| {s} | {counts[s]} |")
    for s in counts:
        if s not in ORDER: out.append(f"| {s} | {counts[s]} |")
    out.append("")
    res=[r for r in recs.values() if r.get('status') in ('SOLVED_FORMAL','SOLVED_INFORMAL','PARTIAL')]
    out.append("## Results (SOLVED_* / PARTIAL)\n")
    if not res: out.append("_none yet_")
    for r in sorted(res,key=lambda r: ORDER.index(r['status'])):
        out.append(f"- **[{r['status']}] {r['slug']}** — {r.get('result_summary','')} (verification: {r.get('verification_level','none')}) — `problems/{r['slug']}/`")
    out.append("")
    q=[r for r in recs.values() if r.get('status') in ('OPEN','IN_PROGRESS','UNVERIFIED')]
    q.sort(key=lambda r: -(r.get('N',0)*r.get('T',0)))
    out.append("## Active queue (priority = N×T)\n")
    out.append("| slug | status | N | T | prio | title | source |\n|---|---|---|---|---|---|---|")
    for r in q:
        out.append(f"| {r['slug']} | {r['status']} | {r.get('N','')} | {r.get('T','')} | {round(r.get('N',0)*r.get('T',0),2)} | {r.get('title','')} | {r.get('source_short','')} |")
    out.append("")
    other=[r for r in recs.values() if r.get('status') not in ('OPEN','IN_PROGRESS','UNVERIFIED','SOLVED_FORMAL','SOLVED_INFORMAL','PARTIAL')]
    out.append("## Other (stalled / rejected / already solved / candidates / skipped)\n")
    out.append("| slug | status | title | note |\n|---|---|---|---|")
    for r in sorted(other,key=lambda r: (ORDER.index(r.get('status')) if r.get('status') in ORDER else 99, r['slug'])):
        last=r['history'][-1]['note'] if r.get('history') else ''
        out.append(f"| {r['slug']} | {r['status']} | {r.get('title','')} | {last[:160]} |")
    open(STATUS,'w').write('\n'.join(out)+'\n')
    print(f"STATUS.md written: {len(recs)} records, {counts}")

def scoreboard():
    """Markdown table of SOLVED_* / PARTIAL results, for README.md."""
    recs=load()
    res=[r for r in recs.values() if r.get('status') in ('SOLVED_FORMAL','SOLVED_INFORMAL','PARTIAL')]
    res.sort(key=lambda r:(ORDER.index(r['status']),r['slug']))
    out=["| status | problem | result | verification |","|---|---|---|---|"]
    for r in res:
        summ=r.get('result_summary','').split('. ')[0].rstrip('.').replace('|','\\|')
        ver=r.get('verification_level','none')
        for tag,label in (('LEAN KERNEL','Lean 4 kernel'),('LEAN COMPLETE','Lean 4, 0 sorry'),('FORMAL (certificates)','Lean 4 certificates'),
                          ('DRAT','DRAT certificates + independent verifiers'),('independent','independent verifiers')):
            if tag in ver: ver=label; break
        else: ver=ver.split(';')[0][:60].replace('|','\\|')
        out.append(f"| {r['status']} | [`{r['slug']}`](problems/{r['slug']}/) | {summ[:220]} | {ver} |")
    return '\n'.join(out)

def update_readme(path):
    txt=open(path).read()
    a,b='<!-- scoreboard:start -->','<!-- scoreboard:end -->'
    i,j=txt.index(a)+len(a),txt.index(b)
    open(path,'w').write(txt[:i]+'\n'+scoreboard()+'\n'+txt[j:])

if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='upsert':
        for a in sys.argv[2:]: upsert(json.loads(a))
        status()
    elif cmd=='status': status()
    elif cmd=='scoreboard': print(scoreboard())
    elif cmd=='readme': update_readme(os.path.join(ROOT,'README.md')); print('README.md scoreboard updated')
    elif cmd=='show': print(json.dumps(load()[sys.argv[2]],indent=1,ensure_ascii=False))
    elif cmd=='list':
        for r in load().values():
            if len(sys.argv)<3 or r.get('status')==sys.argv[2]: print(r['slug'],r.get('status'),r.get('N'),r.get('T'),r.get('title',''))
