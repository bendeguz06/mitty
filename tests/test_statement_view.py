import json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import statement_view  # noqa: E402

NP = ROOT / "scripts" / "new_problem.py"


def test_new_template_splits_at_marker(tmp_path):
    (tmp_path / "ORCHESTRATOR.md").write_text("x")
    args = ["--title", "T", "--source", "s", "--root", str(tmp_path)]
    r = subprocess.run([sys.executable, str(NP), "toy", "--statement", "Every n is fine.", *args], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    text = (tmp_path / "problems/toy/statement.md").read_text()
    view = statement_view.original(text + "\n## Residual (as of 2026-12-11)\nsecret\n")
    assert "Every n is fine." in view and "## Interpretation" in view
    assert "Known results" not in view and "secret" not in view and "Scores" not in view


def test_old_files_cut_at_first_context_heading():
    old = "# t\n## Exact statement\nP(n) for all n.\n## Interpretation\nn >= 1\n## Known partial results\n- REFUTATION: n=7\n"
    view = statement_view.original(old)
    assert "P(n)" in view and "n >= 1" in view and "REFUTATION" not in view


def test_parent_recorded_and_checked(tmp_path):
    (tmp_path / "ORCHESTRATOR.md").write_text("x")
    args = ["--title", "T", "--source", "s", "--statement", "x", "--root", str(tmp_path)]
    assert subprocess.run([sys.executable, str(NP), "child", "--parent", "nope", *args], capture_output=True).returncode == 2
    assert subprocess.run([sys.executable, str(NP), "mother", *args], capture_output=True).returncode == 0
    assert subprocess.run([sys.executable, str(NP), "child", "--parent", "mother", *args], capture_output=True).returncode == 0
    rec = json.loads((tmp_path / "ledger.jsonl").read_text().splitlines()[-1])
    assert rec["parent"] == "mother"
    assert "derived from `mother`" in (tmp_path / "problems/child/statement.md").read_text()
