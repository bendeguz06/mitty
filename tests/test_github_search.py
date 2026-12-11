import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import github_search  # noqa: E402


def test_battery_covers_arxiv_id_and_known_repos():
    cmds = [argv for _, argv in github_search.battery(["q-deformed commutator"], arxiv="2208.10005")]
    assert any('"2208.10005"' in argv for argv in cmds)
    known = [argv for argv in cmds if "--repo" in argv]
    assert known and all(r in argv for argv in known for r in github_search.KNOWN_REPOS)
    assert {argv[2] for argv in cmds} == {"repos", "code", "issues", "prs"}
    assert all("--json" in argv for argv in cmds)


def test_hits_are_logged():
    hit = {"repository": {"nameWithOwner": "a/b"}, "title": "proof of X", "url": "https://x", "state": "merged"}
    log, missed = github_search.sweep(["X"], runner=lambda argv: ([hit], None))
    assert missed == 0 and "a/b — proof of X" in log and "https://x" in log


def test_failure_is_reported_not_silent():
    log, missed = github_search.sweep(["X"], arxiv="1234.5678", runner=lambda argv: (None, "gh: not logged in"))
    assert missed == len(github_search.battery(["X"], "1234.5678"))
    assert "GitHub NOT SEARCHED" in log and "report this gap" in log
