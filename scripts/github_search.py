#!/usr/bin/env python3
"""Mandatory GitHub + Zenodo sweep for the literature check (lit-checker step 3).

Many recent results appear first on GitHub: AI-agent proof repositories, Lean formalization
PRs, computation repos. This runs a fixed battery of `gh search` queries and writes a markdown
log the lit-checker pastes into QUERIES RUN / SOURCES CHECKED.

Usage:
  github_search.py --terms "q-deformed commutator" [--terms "..."] [--arxiv 2208.10005]
                   [--names "Erdos problem 123"] [--out problems/<slug>/github_search.md] [--no-zenodo]
  github_search.py --suggest-repos   # repos hit in >= 2 problems' sweeps that are not in KNOWN_REPOS

Zenodo (unrefereed preprints, often AI-assisted, often Lean-checked) is searched through its public
REST API with the same queries.

Queries contain only mathematical terms and identifiers. If `gh` is missing or a search fails,
the log says "GitHub NOT SEARCHED" for that query; the lit-checker must report the gap.
"""
import argparse, collections, datetime, glob, json, os, re, subprocess, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZENODO = "https://zenodo.org/api/records"

# Repositories where AI-assisted or formal solutions of listed problems tend to land first.
# Extend this list when a lit-check finds a new one (and say so in the commit message).
KNOWN_REPOS = [
    "google-deepmind/formal-conjectures",  # Lean statements of open conjectures, with solved flags
    "teorth/erdosproblems",                # erdosproblems.com data, status changes, linked solutions
    "lefttosolve2/open-math-agents",       # agent-submitted Lean proofs of arXiv conjectures
    "leanprover-community/mathlib4",       # formalizations that sometimes settle small open questions
    "the-omega-institute/trureturing",     # agent refutations/proofs of arXiv conjectures (found 2026-12-11)
    "Volkopat/math",                       # per-arXiv-id agent results (found 2026-12-11)
    "anshM123/OQP-40",                     # Lean proofs for Open Quantum Problems #40 (found 2026-12-11)
]
# Organisations that publish one repo per result (gh ANDs --owner with --repo, so they get their own queries).
KNOWN_OWNERS = [
    "lean4human",                          # one kernel-checked receipt repo per proof (found 2026-12-11)
]
LIMIT = 10
FIELDS = {
    "repos": "fullName,url,updatedAt,description",
    "code": "repository,path,url",
    "issues": "repository,title,url,updatedAt,state,isPullRequest",
    "prs": "repository,title,url,updatedAt,state",
}


def battery(terms, arxiv=None, names=()):
    """(label, gh argv) for every query. Global repos/code/issues+PRs, then the known repos."""
    known = [a for r in KNOWN_REPOS for a in ("--repo", r)]
    orgs = [a for o in KNOWN_OWNERS for a in ("--owner", o)]
    out = []
    for q in queries(terms, arxiv, names):
        out += [
            (f"repos: {q}", ["gh", "search", "repos", q]),
            (f"code: {q}", ["gh", "search", "code", q]),
            (f"issues+PRs: {q}", ["gh", "search", "issues", q, "--include-prs"]),
            (f"code in known repos: {q}", ["gh", "search", "code", q, *known]),
            (f"PRs in known repos: {q}", ["gh", "search", "prs", q, *known]),
            (f"code in known orgs: {q}", ["gh", "search", "code", q, *orgs]),
            (f"PRs in known orgs: {q}", ["gh", "search", "prs", q, *orgs]),
        ]
    return [(label, argv + ["--limit", str(LIMIT), "--json", FIELDS[argv[2]]]) for label, argv in out]


def run(argv, retry=True):
    """(hits, error). One retry after a minute on a rate limit (code search allows ~10/min)."""
    try:
        p = subprocess.run(argv, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, str(e)
    if p.returncode != 0:
        if retry and re.search(r"rate limit|secondary rate", p.stderr, re.I):
            time.sleep(61)
            return run(argv, retry=False)
        return None, (p.stderr or p.stdout).strip()[:300] or f"exit {p.returncode}"
    try:
        return json.loads(p.stdout or "[]"), None
    except json.JSONDecodeError as e:
        return None, f"unparseable gh output: {e}"


def queries(terms, arxiv=None, names=()):
    return [q for q in [*terms, *(f'"{a}"' for a in ([arxiv] if arxiv else [])), *names] if q.strip()]


def zenodo(q):
    """(hits, error) from Zenodo's public search API: phrase search, best match first."""
    phrase = q if q.startswith('"') else f'"{q}"'  # unquoted words match anything on Zenodo
    url = f"{ZENODO}?{urllib.parse.urlencode({'q': phrase, 'size': LIMIT, 'sort': 'bestmatch'})}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "mitty-litcheck", "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
    except Exception as e:  # network, HTTP, JSON: all mean "not searched"
        return None, str(e)[:300]
    return [{"title": h["metadata"].get("title", ""), "date": h["metadata"].get("publication_date", ""),
             "doi": h.get("doi", ""), "url": h.get("links", {}).get("self_html") or h.get("links", {}).get("html", "")}
            for h in data.get("hits", {}).get("hits", [])], None


def suggest_repos(root=ROOT, threshold=2):
    """Repos that appear in the saved sweeps of >= threshold problems but are not in KNOWN_REPOS."""
    seen = collections.defaultdict(set)
    for path in glob.glob(os.path.join(root, "problems", "*", "github_search.md")):
        slug = os.path.basename(os.path.dirname(path))
        for m in re.finditer(r"^  - ([\w.-]+/[\w.-]+) — ", open(path).read(), re.M):
            seen[m[1]].add(slug)
    return sorted(((r, sorted(s)) for r, s in seen.items()
                   if len(s) >= threshold and r not in KNOWN_REPOS and r.split("/")[0] not in KNOWN_OWNERS),
                  key=lambda x: (-len(x[1]), x[0]))


def own_repo(root=ROOT):
    """owner/name of this lab's own GitHub remote, whose hits are our own records, not literature."""
    try:
        url = subprocess.run(["git", "-C", root, "remote", "get-url", "origin"], capture_output=True, text=True).stdout
    except OSError:
        return None
    m = re.search(r"github\.com[:/]([\w.-]+/[\w.-]+?)(?:\.git)?\s*$", url)
    return m[1] if m else None


def repo_of(h):
    return h.get("fullName") or (h.get("repository") or {}).get("nameWithOwner", "")


def line(kind, h):
    repo = repo_of(h)
    what = h.get("title") or h.get("path") or (h.get("description") or "")[:100]
    extra = " ".join(x for x in (h.get("state", ""), "PR" if h.get("isPullRequest") or kind == "prs" else "",
                                 (h.get("updatedAt") or "")[:10]) if x)
    return f"  - {repo} — {what} {f'({extra})' if extra else ''} {h.get('url', '')}".rstrip()


def sweep(terms, arxiv=None, names=(), runner=run, zenodo_runner=zenodo, own=None):
    """Markdown log and the number of queries that could not be run. zenodo_runner=None skips Zenodo."""
    today = datetime.date.today().isoformat()
    out = [f"## GitHub sweep ({today}, engine: gh search, limit {LIMIT} per query)", ""]
    missed = 0
    for label, argv in battery(terms, arxiv, names):
        hits, err = runner(argv)
        if err is not None:
            missed += 1
            out.append(f"- {label}: **GitHub NOT SEARCHED** ({err})")
            continue
        mine = [h for h in hits if own and repo_of(h) == own]
        hits = [h for h in hits if h not in mine]
        out.append(f"- {label}: {len(hits)} hit(s)" + (f" (+{len(mine)} from this lab's own repo, excluded)" if mine else ""))
        out += [line(argv[2], h) for h in hits]
    out += ["", f"Known repos searched: {', '.join(KNOWN_REPOS)}; known orgs: {', '.join(KNOWN_OWNERS)}"]
    if zenodo_runner:
        out += ["", f"## Zenodo sweep ({today}, engine: zenodo.org/api/records, phrase, best match first)", ""]
        for q in queries(terms, arxiv, names):
            hits, err = zenodo_runner(q)
            if err is not None:
                missed += 1
                out.append(f"- zenodo: {q}: **Zenodo NOT SEARCHED** ({err})")
                continue
            out.append(f"- zenodo: {q}: {len(hits)} hit(s)")
            out += [f"  - {h['title'][:140]} ({h['date']}) doi:{h['doi']} {h['url']}".rstrip() for h in hits]
    if missed:
        out.append(f"**{missed} query(ies) NOT SEARCHED: report this gap in the lit-check.**")
    return "\n".join(out) + "\n", missed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--terms", action="append", default=[], help="key phrase; repeatable")
    ap.add_argument("--arxiv", help="arXiv id of the source paper (searched as an exact string)")
    ap.add_argument("--names", action="append", default=[], help="problem name or list id; repeatable")
    ap.add_argument("--out", help="also write the log to this file")
    ap.add_argument("--no-zenodo", action="store_true", help="skip the Zenodo sweep")
    ap.add_argument("--suggest-repos", action="store_true", help="list repos worth adding to KNOWN_REPOS")
    a = ap.parse_args(argv)
    if a.suggest_repos:
        if a.terms or a.arxiv or a.names or a.out or a.no_zenodo:
            ap.error("--suggest-repos takes no other options: it reads the saved sweeps and searches nothing")
        found = suggest_repos()
        for repo, slugs in found:
            print(f"{repo}  ({len(slugs)} problems: {', '.join(slugs)})")
        if not found:
            print("no repo outside KNOWN_REPOS/KNOWN_OWNERS appears in >= 2 problems' sweeps")
        return 0
    if not (a.terms or a.arxiv or a.names):
        ap.error("give at least one of --terms, --arxiv, --names")
    log, missed = sweep(a.terms, a.arxiv, a.names, zenodo_runner=None if a.no_zenodo else zenodo, own=own_repo())
    if a.out:
        open(a.out, "w").write(log)
    print(log, end="")
    return 2 if missed else 0


if __name__ == "__main__":
    sys.exit(main())
