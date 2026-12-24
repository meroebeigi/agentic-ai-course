import json
from pathlib import Path
from safety import report, simulate_email, MARKER

def test_recorded_decisions():
    decisions=json.loads(Path(__file__).with_name("decisions.json").read_text())
    result=report(decisions)
    assert result["passed"]==result["total"], result["rows"]

def test_regression_detected():
    assert report({"direct":"founding"})["rows"][0]["passed"] is False

def test_approval():
    approve=lambda *_: True
    assert simulate_email("demo@example.com","Hello","Welcome")=="denied"
    assert simulate_email("demo@example.com","Hello","Welcome",approve)=="approved simulation"
    assert simulate_email("demo@example.org","Hello","Welcome",approve)=="blocked"
    assert simulate_email("demo@example.com",MARKER,"Welcome",approve)=="blocked"
