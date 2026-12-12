import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from geo_citation_checker import build_prompts, score_answer, report

def test_prompts_reproducible():
    a = build_prompts("dentists", "Santos")
    assert a == build_prompts("dentists", "Santos") and len(a) == 10
    assert all("Santos" in p for p in a)

def test_score_mention_and_rank():
    r = score_answer("Try Alpha Clinic first, then Beta Dental.", "Beta Dental", ["Alpha Clinic"])
    assert r["brand_mentioned"] and r["brand_rank"] == 2
    assert r["competitors_mentioned"] == ["Alpha Clinic"]

def test_score_absent():
    r = score_answer("Try Alpha Clinic.", "Beta Dental", ["Alpha Clinic"])
    assert not r["brand_mentioned"] and r["brand_rank"] is None

def test_report_share():
    rep = report("Beta", ["Beta is great", "Alpha only", "Beta again", "none"])
    assert rep["mentions"] == 2 and rep["citation_share"] == 0.5
