from research import *
from unittest.mock import Mock
from langgraph.checkpoint.memory import InMemorySaver

def check_failures():
    # Mock each failure sequence to check both the attempt count and the final fallback.
    facts = search_mock_knowledge("memory")
    for title, effects, count, expected in [
        ("Temporary failure", [TemporarySearchError(), TemporarySearchError(), facts], 3, "Simulated research"),
        ("Permanent error", [InvalidSearchRequest()], 1, "nonempty"),
        ("Retry limit", [TemporarySearchError()] * 3, 3, "unavailable")]:
        lookup = Mock(side_effect=effects)
        writer = Mock(return_value="A checkpoint resumes the conversation [1].")
        result = build(InMemorySaver(), lookup, writer).invoke({"question": "memory"}, thread(title))
        assert lookup.call_count == count and expected in result["answer"]
        assert writer.call_count == int(title == "Temporary failure")
        print(title, "-", count, "attempt(s) -", result["answer"].splitlines()[0])
    invalid = build(InMemorySaver(), write=lambda _: "Unverified [99]")
    assert "Insufficient" in invalid.invoke({"question": "memory"}, thread("bad"))["answer"]
    print("Invalid citation rejected.")

check_failures()
