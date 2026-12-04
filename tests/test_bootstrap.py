"""Host-side dependency preparation: stamp logic and reporting without installing."""
import shutil
from pathlib import Path

from mitty import bootstrap

ROOT = Path(__file__).resolve().parents[1]


def test_venv_stamp_tracks_requirements(tmp_path):
    (tmp_path / "requirements.txt").write_text("sympy==1\n")
    assert not bootstrap.venv_current(tmp_path)
    (tmp_path / ".venv/bin").mkdir(parents=True)
    (tmp_path / ".venv/bin/python").write_text("")
    assert not bootstrap.venv_current(tmp_path)
    (tmp_path / ".venv" / bootstrap.STAMP).write_text(bootstrap.requirements_digest(tmp_path) + "\n")
    assert bootstrap.venv_current(tmp_path)
    (tmp_path / "requirements.txt").write_text("sympy==2\n")
    assert not bootstrap.venv_current(tmp_path)


def test_prepare_without_install_reports(tmp_path):
    (tmp_path / "ORCHESTRATOR.md").write_text("")
    (tmp_path / "scripts").mkdir()
    shutil.copy(ROOT / "scripts/doctor.py", tmp_path / "scripts/doctor.py")
    report = bootstrap.prepare(tmp_path, install=False)
    assert report["setup"] == "skipped"
    assert report["tools"]["venv"] is False
    assert "ready" in report["research_kernel"]
    text = bootstrap.summary(report)
    assert "missing:" in text and "venv" in text and "research kernel:" in text
