import datetime, sys, pathlib
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import ledger


@pytest.fixture
def led(tmp_path, monkeypatch):
    monkeypatch.setattr(ledger, "LEDGER", str(tmp_path / "ledger.jsonl"))
    monkeypatch.setattr(ledger, "STATUS", str(tmp_path / "STATUS.md"))
    return tmp_path


def test_source_key_only_from_explicit_or_leading_patterns():
    assert ledger.source_key({"source_type": "erdosproblems.com #123"}) == "erdos:123"
    assert ledger.source_key({"source_type": "Kourovka 19.37"}) == "kourovka:19.37"
    assert ledger.source_key({"source_type": "extending Kourovka 19.37"}) is None
    assert ledger.source_key({"arxiv_id": "1404.3951", "source_type": "arXiv paper, Conjecture 1"}) is None
    assert ledger.source_key({"scout_record": {"source_key": "arxiv:1404.3951#conjecture-1"}}) == "arxiv:1404.3951#conjecture-1"
    assert ledger.source_key({"source_key": "not a key"}) is None


def test_reuse_adopts_cited_negative_verdict(led):
    ledger.upsert({"slug": "a", "status": "CANDIDATE", "source_key": "erdos:1"})
    ledger.upsert({"slug": "a", "status": "ALREADY_SOLVED", "citation": "doi:10.1/x"})
    ledger.upsert({"slug": "b", "status": "CANDIDATE", "source_key": "erdos:1"})
    assert ledger.reuse("b")["slug"] == "a"
    b = ledger.load()["b"]
    assert b["status"] == "ALREADY_SOLVED" and b["lit_verdict_source"] == "local:a"
    assert b["dispatches"][-1]["pass"] == "skipped-reuse" and b["dispatches"][-1]["tokens"] == 0


def test_reuse_needs_citation_same_key_and_fresh_verdict(led):
    ledger.upsert({"slug": "a", "status": "AMBIGUOUS", "source_key": "erdos:1"})
    ledger.upsert({"slug": "c", "status": "ALREADY_SOLVED", "source_key": "erdos:2", "citation": "x"})
    ledger.upsert({"slug": "d", "status": "AMBIGUOUS", "source_key": "erdos:3", "citation": "x"})
    ledger.upsert({"slug": "b", "status": "CANDIDATE", "source_key": "erdos:1"})
    ledger.upsert({"slug": "e", "status": "CANDIDATE", "source_key": "erdos:3"})
    recs = ledger.load()
    assert ledger.prior("b", recs) is None
    later = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=91)
    assert ledger.prior("e", recs)["slug"] == "d" and ledger.prior("e", recs, now=later) is None


def test_keys_filters_by_prefix_and_caps_size(led):
    for i in range(600):
        ledger.upsert({"slug": f"p{i}", "status": "CANDIDATE", "source_key": f"erdos:{i}"})
    ledger.upsert({"slug": "k", "status": "CANDIDATE", "source_key": "kourovka:1.1"})
    assert ledger.keys("kourovka:") == "kourovka:1.1"
    out = ledger.keys("erdos:")
    assert len(out) <= 4004 and out.endswith(" ...") and "kourovka" not in out
