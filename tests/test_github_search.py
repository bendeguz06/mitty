import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import github_search  # noqa: E402


def test_battery_covers_arxiv_id_and_known_repos():
    cmds = [argv for _, argv in github_search.battery(["q-deformed commutator"], arxiv="2208.10005")]
    assert any('"2208.10005"' in argv for argv in cmds)
    known = [argv for argv in cmds if "--repo" in argv]
    orgs = [argv for argv in cmds if "--owner" in argv]
    assert orgs and all(o in argv for argv in orgs for o in github_search.KNOWN_OWNERS)
    assert not any("--repo" in argv and "--owner" in argv for argv in cmds)  # gh ANDs them
    assert known and all(r in argv for argv in known for r in github_search.KNOWN_REPOS)
    assert {argv[2] for argv in cmds} == {"repos", "code", "issues", "prs"}
    assert all("--json" in argv for argv in cmds)


def test_hits_are_logged():
    hit = {"repository": {"nameWithOwner": "a/b"}, "title": "proof of X", "url": "https://x", "state": "merged"}
    log, missed = github_search.sweep(["X"], runner=lambda argv: ([hit], None), zenodo_runner=None)
    assert missed == 0 and "a/b — proof of X" in log and "https://x" in log


def test_failure_is_reported_not_silent():
    log, missed = github_search.sweep(["X"], arxiv="1234.5678", runner=lambda argv: (None, "gh: not logged in"),
                                       zenodo_runner=lambda q: (None, "offline"))
    assert missed == len(github_search.battery(["X"], "1234.5678")) + 2
    assert "Zenodo NOT SEARCHED" in log
    assert "GitHub NOT SEARCHED" in log and "report this gap" in log


def test_zenodo_hits_logged():
    z = {"title": "Refutation of X", "date": "2026-12-02", "doi": "10.5281/zenodo.1", "url": "https://zenodo.org/records/1"}
    log, missed = github_search.sweep(["X"], runner=lambda argv: ([], None), zenodo_runner=lambda q: ([z], None))
    assert missed == 0 and "Zenodo sweep" in log and "Refutation of X (2026-12-02) doi:10.5281/zenodo.1" in log


def test_suggest_repos(tmp_path):
    for slug in ("p1", "p2", "p3"):
        d = tmp_path / "problems" / slug
        d.mkdir(parents=True)
        lines = ["  - new/agent-repo — proof of something https://x", f"  - {github_search.KNOWN_REPOS[0]} — y https://y"]
        if slug == "p1":
            lines.append("  - once/only — z https://z")
        (d / "github_search.md").write_text("\n".join(lines) + "\n")
    assert github_search.suggest_repos(tmp_path) == [("new/agent-repo", ["p1", "p2", "p3"])]


def test_own_repo_hits_excluded():
    hits = [{"repository": {"nameWithOwner": "me/lab"}, "title": "our PR", "url": "u1"},
            {"repository": {"nameWithOwner": "other/x"}, "title": "theirs", "url": "u2"}]
    log, _ = github_search.sweep(["X"], runner=lambda argv: (hits, None), zenodo_runner=None, own="me/lab")
    assert "our PR" not in log and "theirs" in log and "own repo, excluded" in log


def test_suggest_repos_refuses_other_flags(capsys):
    import pytest
    with pytest.raises(SystemExit):
        github_search.main(["--suggest-repos", "--out", "x.md"])
