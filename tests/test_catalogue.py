"""The shared catalogue against a local bare repository. No network and no model."""
import subprocess
import sys

import pytest

from mitty import catalogue, workflow
from mitty.catalogue import Catalogue, Offline, Refused
from tests.test_worker_workflow import GOOD, ROOT, lab  # noqa: F401


def git(*args):
    return subprocess.run(["git", *map(str, args)], check=True, capture_output=True, text=True).stdout


def problem(slug, n=3, t=.2, key=None, **extra):
    return catalogue.clean(dict(slug=slug, N=n, T=t, status="CANDIDATE", source_key=key,
                                scout_record=dict(statement="Show x+0=x.", source="https://example.org"), **extra))


@pytest.fixture
def labs(tmp_path):
    git("init", "-q", "--bare", tmp_path / "hub.git")
    found = []
    for name in ("a", "b"):
        git("init", "-q", tmp_path / name)
        git("-C", tmp_path / name, "remote", "add", "origin", tmp_path / "hub.git")
        found.append(Catalogue(tmp_path / name))
    found[0].write(lambda s: {"README.md": "shared\n"}, "init", create=True)
    return found


def test_publish_claim_release(labs):
    a, b = labs
    a.publish([problem("low", 1, .9), problem("high", 4, .05, "erdos:1")])
    b.sync()
    assert [r["slug"] for r in b.problems()] == ["high", "low"]
    assert a.claim("high")["lab"] == a.lab != b.lab
    with pytest.raises(Refused, match="claimed by"):
        b.claim("high")
    # The same source under another lab's slug is the same problem.
    with pytest.raises(Refused):
        b.claim("their-name", "erdos:1")
    assert a.claim("high")
    assert not b.release("high", "STALLED")
    assert a.release("high", "UNVERIFIED")
    assert b.claim("high")
    assert b.release("high", "STALLED")
    with pytest.raises(Refused, match="reported STALLED"):
        a.claim("high")


def test_expired_claims_do_not_block(labs, monkeypatch):
    a, b = labs
    a.publish([problem("p")])
    a.claim("p", hours=-1)
    assert b.claim("p")["lab"] == b.lab


def test_private_problems_are_never_claimed(labs):
    a, _ = labs
    before = git("-C", a.root, "ls-remote", "origin")
    assert a.claim("my-private-idea") is None
    assert git("-C", a.root, "ls-remote", "origin") == before


def test_lost_race_is_decided_again(labs, monkeypatch):
    a, b = labs
    a.publish([problem("p"), problem("q")])
    commit, raced = Catalogue.commit, []

    def late(self, changes, message):
        if self is a and not raced:
            raced.append(b.claim("p"))
        return commit(self, changes, message)

    monkeypatch.setattr(Catalogue, "commit", late)
    with pytest.raises(Refused, match=b.lab):
        a.claim("p")
    # A different problem survives the same race, and nothing is lost.
    raced.clear()
    monkeypatch.setattr(Catalogue, "commit", lambda self, c, m: commit(self, c, m) if self is b or raced
                        else (raced.append(b.sweep("green")), commit(self, c, m))[1])
    assert a.claim("q")
    b.sync()
    assert len(b.folder("claims")) == 2 and len(b.folder("coverage")) == 1


def test_parallel_processes_get_one_winner(labs):
    a, b = labs
    a.publish([problem("p")])
    code = ("import sys; from pathlib import Path; from mitty.catalogue import *\n"
            "try: Catalogue(Path(sys.argv[1])).claim('p'); print('won')\n"
            "except Refused: print('lost')")
    running = [subprocess.Popen([sys.executable, "-c", code, str(x.root)], cwd=ROOT, stdout=subprocess.PIPE,
                                text=True) for x in labs]
    assert sorted(p.communicate(timeout=60)[0].strip() for p in running) == ["lost", "won"]


def test_coverage(labs):
    a, b = labs
    a.sweep("open-problem-garden")
    with pytest.raises(Refused, match="is sweeping"):
        b.sweep("open-problem-garden")
    a.sweep("open-problem-garden", "graph theory pages 1-4", 12)
    with pytest.raises(Refused, match="pages 1-4"):
        b.sweep("open-problem-garden")
    path = "coverage/open-problem-garden.json"
    old = dict(a.files[path], swept="2020-01-01T00:00:00+00:00")
    a.write(lambda s: {path: old}, "age")
    b.sweep("open-problem-garden")


def test_leaves_the_checkout_alone(labs):
    a, _ = labs
    (a.root / "file").write_text("draft")
    git("-C", a.root, "add", "file")
    head, status = git("-C", a.root, "symbolic-ref", "HEAD"), git("-C", a.root, "status", "--short", "file")
    a.publish([problem("p")])
    assert git("-C", a.root, "symbolic-ref", "HEAD") == head
    assert git("-C", a.root, "status", "--short", "file") == status


def test_bad_shared_records_are_dropped(labs):
    a, _ = labs
    good = problem("good")
    a.write(lambda s: {"problems/x.json": dict(good, slug="../../etc"), "problems/y.json": dict(good, N=99),
                       "problems/z.json": dict(good, N="5"), "problems/good.json": good}, "mixed")
    assert [r["slug"] for r in a.problems()] == ["good"]


def test_missing_branch_and_unreachable_remote(tmp_path, capsys):
    git("init", "-q", tmp_path)
    assert catalogue.connect(tmp_path) is None
    git("-C", tmp_path, "remote", "add", "origin", tmp_path / "nowhere")
    assert catalogue.connect(tmp_path) is None
    assert "Continuing" in capsys.readouterr().err
    with pytest.raises(Offline):
        Catalogue(tmp_path).claim("p")


@pytest.fixture
def joined(lab, labs, tmp_path):  # noqa: F811
    """The offline lab fixture as a third checkout of the same hub."""
    git("init", "-q", tmp_path)
    git("-C", tmp_path, "remote", "add", "origin", tmp_path / "hub.git")
    return lab, labs[0], Catalogue(tmp_path)


def test_hunt_adopts_claims_and_releases(joined, tmp_path):
    (run, calls, answers, ledger), other, mine = joined
    other.publish([problem("taken", 5, .5), problem("free", 3, .5)])
    other.claim("taken")
    run("hunt", "--backend", "codex", "--mode", "publication", "--limit", "2", "--no-budget", "--dry-run")
    assert not ledger.load()
    run("hunt", "--backend", "codex", "--mode", "publication", "--limit", "2", "--no-budget")
    records = ledger.load()
    assert len(calls) == len(GOOD)
    assert records["free"]["status"] == "SOLVED_INFORMAL" and records["taken"]["status"] == "CANDIDATE"
    mine.sync()
    assert mine.files["claims/free.json"]["outcome"] == "SOLVED_INFORMAL"
    assert mine.files["claims/taken.json"]["lab"] == other.lab
    # A shared outcome is a lead. It never becomes a status in another lab's ledger.
    other.sync()
    assert "reported SOLVED_INFORMAL" in other.busy(other.problem("free"))


def test_local_hunt_does_not_claim(joined, tmp_path):
    (run, calls, _, ledger), other, mine = joined
    other.publish([problem("free")])
    run("hunt")
    mine.sync()
    assert not calls and "free" in ledger.load() and not mine.folder("claims")


def test_publish_shares_typed_problems_only_by_name(tmp_path):
    ledger = workflow.script(ROOT, "ledger")
    scouted = {k: problem("s")[k] for k in ("slug", "N", "T", "status", "scout_record")}
    typed = dict(slug="typed", status="CANDIDATE", source_short="user", local_submission=True)
    chosen, skipped = catalogue.shareable(ledger, {"s": scouted, "typed": typed}, [])
    assert [r["slug"] for r in chosen] == ["s"] and len(skipped) == 1


def test_drafts_are_not_offered_but_can_be_claimed_by_name(labs):
    a, b = labs
    a.publish([dict(problem("draft"), status="UNVERIFIED"), problem("open")])
    b.sync()
    assert [r["slug"] for r in b.problems() if not b.busy(r)] == ["open"]
    ledger = workflow.script(ROOT, "ledger")
    assert list(catalogue.adopt(b, ledger, {}, keep=False)) == ["open"]
    assert b.claim("draft")
