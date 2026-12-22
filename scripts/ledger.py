#!/usr/bin/env python3
"""Ledger management: upsert problem records, regenerate STATUS.md.

Usage:
  ledger.py upsert '<json>'           # merge fields into record with same slug (append-only log)
  ledger.py status                    # regenerate STATUS.md
  ledger.py show <slug>
  ledger.py list [STATUS]
  ledger.py scoreboard                # markdown table of SOLVED_*/PARTIAL results
  ledger.py readme                    # rewrite the scoreboard block in README.md
  ledger.py cost [slug]               # token use by role/model (all problems, or one)
  ledger.py shadow                    # cheap-vs-heavy verdict agreement from shadow dispatches
  ledger.py reuse <slug>              # adopt a recent local negative verdict for the same source_key (exit 1: none)
  ledger.py keys [prefix]             # known source_keys (<= 4 kB), e.g. `keys erdos:` for a scout prompt
  ledger.py probe-calibration         # prober verdicts and T estimates vs. eventual outcomes

A dispatch record is an upsert carrying `agent` and `model_used`, plus optional
`tokens_in`, `tokens_out` (or `tokens` when only a total is known), `pass`, `verdict`, `reasoning_effort`,
`escalated` (re-dispatch after a failed cheaper run) and `shadow` (comparison run whose
verdict is never acted on). Dispatch records accumulate in `dispatches`; they never
overwrite problem fields. A prober dispatch's verdict is "<VERDICT> T=<estimate>", e.g. "TRACTABLE T=0.4".

Problem fields for a narrowed scope (ORCHESTRATOR section 3): `residual` (one line; statement.md must then
have a "## Residual" section) and `settles_original` (true only when the result, with the cited known
results, settles the original statement). `parent` names the problem a derived candidate came from.
"""
import json, sys, os, datetime, re
from pathlib import Path
import sqlite3
from contextlib import closing
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
LEDGER = os.path.join(ROOT, 'ledger.jsonl')
STATUS = os.path.join(ROOT, 'STATUS.md')
ORDER = ['SOLVED_FORMAL','SOLVED_INFORMAL','PARTIAL','UNVERIFIED','IN_PROGRESS','OPEN','CANDIDATE',
         'STALLED','REJECTED','KNOWN_RESULT','TRIVIAL','ALREADY_SOLVED','AMBIGUOUS','SKIPPED']
DISPATCH = ('call_id','agent','model_used','tokens_in','tokens_out','tokens','pass','verdict','escalated','shadow',
            'reasoning_effort')
POSITIVE = {'OPEN','NOVEL','ACCEPT','PASS','CORRECT'}  # verdicts that promote a problem or a result

# Negative lit-check verdicts a later problem with the same source_key may reuse, with their age window in days.
REUSABLE = {'ALREADY_SOLVED': 180, 'KNOWN_RESULT': 180, 'AMBIGUOUS': 90}
KEY_RE = re.compile(r'^[a-z]+:[A-Za-z0-9._/-]+(#[a-z0-9.-]+)?$')

def source_key(rec):
    """Stable id of a problem's source (erdos:64, kourovka:20.37, arxiv:1404.3951#conjecture-1), or None."""
    s = rec.get('scout_record') or rec
    for k in (rec.get('source_key'), s.get('source_key')):
        if k and KEY_RE.match(k): return k
    # Derive only from an unambiguous leading pattern; free text elsewhere often names a different source.
    st = str(s.get('source_type', '')).strip()
    if m := re.match(r'erdosproblems(?:\.com)?\s*#\s*(\d+)\s*$', st, re.I): return f'erdos:{m[1]}'
    if m := re.match(r'(kourovka|dniester)(?:\s+notebook)?\s*(?:problem\s*)?(\d+\.\d+)\s*$', st, re.I): return f'{m[1].lower()}:{m[2]}'
    if m := re.match(r'green\s*#\s*(\d+)\s*$', st, re.I): return f'green:{m[1]}'
    return None

def prior(slug, recs=None, now=None):
    """Newest other record with the same source_key whose negative verdict has a citation and is in its window."""
    recs = recs or load()
    key = source_key(recs[slug])
    now = now or datetime.datetime.now(datetime.timezone.utc)
    best = None
    for r in recs.values():
        days = REUSABLE.get(r.get('status'))
        if r['slug'] == slug or not key or source_key(r) != key or not days or not r.get('citation'): continue
        at = datetime.datetime.fromisoformat(r.get('status_t') or r['t'])
        if (now - at).days <= days and (not best or r['status_t'] > best['status_t']): best = r
    return best

def reuse(slug):
    p = prior(slug)
    if not p: return None
    upsert({'slug': slug, 'status': p['status'], 'citation': p['citation'], 'lit_verdict_source': f"local:{p['slug']}",
            'note': f"lit-check skipped: reused {p['status']} verdict of {p['slug']} (same source_key)"})
    upsert({'slug': slug, 'agent': 'lit-checker', 'pass': 'skipped-reuse', 'model_used': 'none', 'tokens': 0})
    return p

def keys(prefix=''):
    out = ' '.join(sorted({k for r in load().values() if (k := source_key(r)) and k.startswith(prefix)}))
    return out if len(out) <= 4000 else out[:out.rfind(' ', 0, 4000)] + ' ...'

def tokens(d):
    return d.get('tokens') or (d.get('tokens_in') or 0) + (d.get('tokens_out') or 0)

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
            if 'status' in r: cur['status_t']=r.get('t')
            d={k:r[k] for k in DISPATCH if k in r}
            if d: cur.setdefault('dispatches',[]).append({**d,'t':r.get('t')})
            for k,v in r.items():
                if k=='history' or k in DISPATCH: continue
                if k=='note' and v:
                    hist.append({'t':r.get('t'),'note':v})
                else:
                    cur[k]=v
            cur['history']=hist
            recs[slug]=cur
    for cur in recs.values():
        if cur.get('paper_hash') and cur.get('status') in ('SOLVED_INFORMAL', 'SOLVED_FORMAL', 'PARTIAL'):
            from mitty.evidence import check_paper
            try:
                check_paper(Path(ROOT) / 'problems' / cur['slug'], cur)
            except (KeyError, TypeError, OSError, ValueError) as exc:
                cur['status'] = 'UNVERIFIED'
                cur['evidence_error'] = str(exc)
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

def informal_evidence(slug, recs=None, root=None):
    """Missing paper evidence for SOLVED_INFORMAL (ORCHESTRATOR section 6): empty list means enough."""
    root = root or ROOT
    r = (recs or load()).get(slug, {})
    pdir = os.path.join(root, 'problems', slug)
    files = os.listdir(pdir) if os.path.isdir(pdir) else []
    ds = [d for d in r.get('dispatches', []) if not d.get('shadow')]
    correct = [d for d in ds if d['agent'] == 'verifier' and str(d.get('verdict', '')).upper().startswith('CORRECT')]
    missing = []
    if not any(f.startswith('verification') and f.endswith('.md') for f in files): missing.append('a verification*.md report')
    if 'writeup.tex' not in files: missing.append('writeup.tex')
    if len(correct) < 3: missing.append(f'3 independent verifier dispatches with verdict CORRECT (have {len(correct)})')
    if not any(d['agent'] == 'lit-checker' and d.get('pass') == 'recheck' for d in ds):
        missing.append("a section 6 lit-checker dispatch with pass 'recheck'")
    return missing

def upsert(obj):
    status = obj.get('status')
    if status is not None and status not in ORDER + ['LITCHECK', 'POLICY']:
        raise ValueError("Unknown ledger status")
    if obj.get("paper_hash"):
        from mitty.evidence import check_paper
        check_paper(Path(ROOT) / 'problems' / obj['slug'], {**load().get(obj['slug'], {}), **obj})
    if status == 'SOLVED_INFORMAL' and (missing := informal_evidence(obj['slug'])):
        raise ValueError("SOLVED_INFORMAL needs " + "; ".join(missing))
    if any(k in obj for k in DISPATCH) and not (obj.get('agent') and obj.get('model_used')):
        raise ValueError("A dispatch record needs agent and model_used")
    if status in ('SOLVED_INFORMAL', 'SOLVED_FORMAL'):
        cur = load().get(obj['slug'], {})
        if (obj.get('residual') or cur.get('residual')) and not obj.get('settles_original', cur.get('settles_original')):
            raise ValueError("A result on a narrowed residual is PARTIAL unless settles_original is true (ORCHESTRATOR section 3)")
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
    todo=[r for r in recs.values() if r.get('status') in ('SOLVED_INFORMAL','PARTIAL') and not r.get('frozen_fingerprint')]
    if todo:
        out.append("## Awaiting formalization (manual `mitty formalize <slug>`)\n")
        for r in sorted(todo,key=lambda r: (ORDER.index(r['status']),r['slug'])): out.append(f"- {r['slug']} ({r['status']})")
        out.append("")
    q=[r for r in recs.values() if r.get('status') in ('OPEN','IN_PROGRESS','UNVERIFIED')]
    from mitty.local import score
    q.sort(key=lambda r: (-score(r.get('N'),r.get('T')),r['slug']))
    out.append("## Active queue (priority = N³×T)\n")
    out.append("| slug | status | N | T | prio | tokens | title | source |\n|---|---|---|---|---|---|---|---|")
    for r in q:
        out.append(f"| {r['slug']} | {r['status']} | {r.get('N','')} | {r.get('T','')} | {round(score(r.get('N'),r.get('T')),2)} | {sum(map(tokens,r.get('dispatches',[]))) or ''} | {r.get('title','')} | {r.get('source_short','')} |")
    out.append("")
    if any(r.get('dispatches') for r in recs.values()):
        out.append("## Token use by role/model\n")
        out.append(cost_table([d for r in recs.values() for d in r.get('dispatches',[])]))
        out.append("")
    other=[r for r in recs.values() if r.get('status') not in ('OPEN','IN_PROGRESS','UNVERIFIED','SOLVED_FORMAL','SOLVED_INFORMAL','PARTIAL')]
    out.append("## Other (stalled / rejected / trivial / already solved / candidates / skipped)\n")
    out.append("| slug | status | title | note |\n|---|---|---|---|")
    for r in sorted(other,key=lambda r: (ORDER.index(r.get('status')) if r.get('status') in ORDER else 99, r['slug'])):
        last=r['history'][-1]['note'] if r.get('history') else ''
        out.append(f"| {r['slug']} | {r['status']} | {r.get('title','')} | {last[:160]} |")
    open(STATUS,'w').write('\n'.join(out)+'\n')
    print(f"STATUS.md written: {len(recs)} records, {counts}")

def cost_table(ds):
    agg={}
    for d in ds:
        a=agg.setdefault((d['agent'],d.get('pass',''),d['model_used']),[0,0,0,0])
        a[0]+=1; a[1]+=tokens(d); a[2]+=bool(d.get('escalated')); a[3]+=bool(d.get('shadow'))
    out=["| agent | pass | model | dispatches | tokens | escalations | shadow |","|---|---|---|---|---|---|---|"]
    for (ag,ps,m),(n,t,e,sh) in sorted(agg.items(),key=lambda kv:-kv[1][1]):
        out.append(f"| {ag} | {ps} | {m} | {n} | {t} | {e} | {sh} |")
    out.append(f"| **total** | | | {sum(a[0] for a in agg.values())} | {sum(a[1] for a in agg.values())} | {sum(a[2] for a in agg.values())} | {sum(a[3] for a in agg.values())} |")
    return '\n'.join(out)

def cost(slug=None):
    recs=load()
    rs=[recs[slug]] if slug else list(recs.values())
    out=[cost_table([d for r in rs for d in r.get('dispatches',[])])]
    if not slug:
        per=sorted(((sum(map(tokens,r.get('dispatches',[]))),r['slug']) for r in rs if r.get('dispatches')),reverse=True)
        out+=["","| slug | tokens |","|---|---|"]+[f"| {s} | {t} |" for t,s in per]
    return '\n'.join(out)

def shadow():
    """Agreement of shadow (cheaper-model) verdicts with the latest non-shadow verdict for the
    same slug/agent/pass. A promotion is a shadow verdict in POSITIVE where the reference is not."""
    agg={}
    for r in load().values():
        ref={}
        for d in r.get('dispatches',[]):
            if d.get('verdict') and not d.get('shadow'): ref[(d['agent'],d.get('pass',''))]=d['verdict']
        for d in r.get('dispatches',[]):
            k=(d['agent'],d.get('pass',''))
            if not (d.get('shadow') and d.get('verdict') and k in ref): continue
            a=agg.setdefault(k+(d['model_used'],),[0,0,0,[]])
            a[0]+=1
            if d['verdict']==ref[k]: a[1]+=1
            else: a[3].append(f"{r['slug']}: {d['verdict']} vs {ref[k]}")
            if d['verdict'] in POSITIVE and ref[k] not in POSITIVE: a[2]+=1
    out=["| agent | pass | model | n | agree | promotions | adopt? |","|---|---|---|---|---|---|---|"]
    for (ag,ps,m),(n,ok,pr,_) in sorted(agg.items()):
        out.append(f"| {ag} | {ps} | {m} | {n} | {ok/n:.0%} | {pr} | {'yes' if ok/n>=0.95 and pr==0 else 'no'} |")
    dis=[x for a in agg.values() for x in a[3]]
    if dis: out+=["","Disagreements:"]+[f"- {x}" for x in dis]
    return '\n'.join(out)

OUTCOME = {'SOLVED_FORMAL': 'solved', 'SOLVED_INFORMAL': 'solved', 'PARTIAL': 'partial', 'STALLED': 'stalled',
           'KNOWN_RESULT': 'known', 'ALREADY_SOLVED': 'known', 'TRIVIAL': 'trivial', 'AMBIGUOUS': 'ambiguous'}

def probe_calibration():
    """Latest prober verdict per problem against the problem's current outcome. A TRIVIAL probe whose
    problem is not TRIVIAL is listed: overridden by a human, pending, or solved before the probe."""
    cells, ts, overturned, kills = {}, {}, [], 0
    for r in load().values():
        ds = r.get('dispatches', [])
        kills += any(d['agent'] == 'computer' and d.get('pass') == 'quick-kill' and str(d.get('verdict', '')).startswith('COUNTEREXAMPLE') for d in ds)
        ps = [d for d in ds if d['agent'] == 'prober' and not d.get('shadow') and d.get('verdict')]
        if not ps: continue
        v = str(ps[-1]['verdict'])
        verdict = (re.match(r'[A-Z_]+', v) or [v])[0]
        out = OUTCOME.get(r.get('status'), 'pending')
        cells[(verdict, out)] = cells.get((verdict, out), 0) + 1
        if (t := re.search(r'T=([0-9.]+)', v)) and out != 'pending': ts.setdefault(out, []).append(float(t[1]))
        if verdict == 'TRIVIAL' and r.get('status') != 'TRIVIAL': overturned.append(f"{r['slug']}: now {r.get('status')}")
    if not cells: return f"no prober dispatches yet (quick-kill counterexamples: {kills})"
    outs = sorted({o for _, o in cells})
    out = ["| probe verdict | " + " | ".join(outs) + " |", "|---|" + "---|" * len(outs)]
    for v in sorted({v for v, _ in cells}):
        out.append(f"| {v} | " + " | ".join(str(cells.get((v, o), '')) for o in outs) + " |")
    out += ["", "Mean probe T by outcome: " + (", ".join(f"{o} {sum(x)/len(x):.2f} (n={len(x)})" for o, x in sorted(ts.items())) or "no decided problems yet"),
            f"Quick-kill counterexamples: {kills}"]
    if overturned: out += ["", "TRIVIAL probes whose problem is not TRIVIAL (overridden, pending, or solved before the probe):"] + [f"- {x}" for x in overturned]
    return '\n'.join(out)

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
    elif cmd=='cost': print(cost(sys.argv[2] if len(sys.argv)>2 else None))
    elif cmd=='shadow': print(shadow())
    elif cmd=='probe-calibration': print(probe_calibration())
    elif cmd=='keys': print(keys(sys.argv[2] if len(sys.argv)>2 else ''))
    elif cmd=='reuse':
        p=reuse(sys.argv[2])
        if not p: print('no reusable verdict; run the lit-check'); sys.exit(1)
        print(f"reused {p['status']} from {p['slug']}: {p['citation']}"); status()
    elif cmd=='readme': update_readme(os.path.join(ROOT,'README.md')); print('README.md scoreboard updated')
    elif cmd=='show': print(json.dumps(load()[sys.argv[2]],indent=1,ensure_ascii=False))
    elif cmd=='list':
        for r in load().values():
            if len(sys.argv)<3 or r.get('status')==sys.argv[2]: print(r['slug'],r.get('status'),r.get('N'),r.get('T'),r.get('title',''))
