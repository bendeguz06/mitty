import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import ledger

WITNESS = "myers-perry-single-spin-thermo-volumetric-inequality"
UPSTREAM = "lattice-sensitivity-zd-colorings"


@pytest.fixture
def checkpoint(tmp_path, monkeypatch):
    subprocess.run(
        [sys.executable, str(ROOT / "scripts/restore_research_store.py"),
         str(ROOT / "backups/research-store-2026-12-04.sql.gz"),
         "--store", str(tmp_path / ".mitty/research.sqlite3")],
        check=True,
    )
    monkeypatch.setattr(ledger, "ROOT", str(tmp_path))


def test_scoreboard_lists_results(checkpoint):
    table = ledger.scoreboard()
    assert "| status | problem |" in table
    assert WITNESS in table and UPSTREAM not in table
    assert "CANDIDATE" not in table and "OPEN |" not in table


def test_readme_markers_updated(tmp_path, checkpoint):
    readme = tmp_path / "README.md"
    readme.write_text("head\n<!-- scoreboard:start -->\nSTALE_PLACEHOLDER_ROW\n<!-- scoreboard:end -->\ntail\n")
    ledger.update_readme(str(readme))
    txt = readme.read_text()
    assert "STALE_PLACEHOLDER_ROW" not in txt
    assert WITNESS in txt and UPSTREAM not in txt
    assert txt.startswith("head\n<!-- scoreboard:start -->\n") and txt.endswith("<!-- scoreboard:end -->\ntail\n")
