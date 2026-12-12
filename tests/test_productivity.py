from productivity import PROMPTS,messages,report

def test_prompt_library():
    assert len(PROMPTS)==6
    assert messages("SQL review","SELECT 1")[1]["content"]=="SELECT 1"

def test_report_preserves_evidence():
    output=report("Summary","Revenue: 10","Review needed")
    assert "Revenue: 10" in output
    assert "review required" in output
