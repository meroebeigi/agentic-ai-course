"""Run the course examples and check the actual tool calls."""
from agents import model, support, review

cases = [
    ("Where is my order ORD-001?", "check_order_status", "ORD-001"),
    ("I bought a keyboard 45 days ago, can I return it?", "check_return_eligibility", 45),
    ("What are your store hours?", "get_store_hours", None),
    ("I bought headphones 2 weeks ago and they broke. Can I return them?", "check_return_eligibility", 14),
    ("What payment methods do you accept?", None, None),
]
applications = [
    ("Hi, my name is Sarah Chen. I have 5 years of experience in software development. "
     "I'm proficient in Python, React, and AWS. I've led a team of 3 developers and "
     "shipped two production applications. I'm looking for a senior developer role.",
     "Sarah Chen", 5, {"python", "react", "aws"}),
    ("My name is Jake. I just graduated and I know a bit of HTML and CSS. "
     "I'm looking for any job in tech.", "Jake", 0, {"html", "css"}),
]


def calls(history):
    # Collect the tool requests across all turns, including chained calls.
    return [call for msg in history for call in getattr(msg, "tool_calls", [])]


def run():
    # Check tool selection as well as the final answer so a guess cannot pass the test.
    llm = model()
    for i, (question, expected, value) in enumerate(cases):
        history = support(llm, question)
        used = calls(history)
        assert [c["name"] for c in used] == ([expected] if expected else [])
        if value is not None:
            assert value in used[0]["args"].values()
        if i == 0:
            first = history
            for msg in history[1:]:
                msg.pretty_print()
        else:
            print(question, "->", expected or "Direct reply")
            print(history[-1].content)
    followup = support(llm, "And when exactly will it arrive?", first)
    print(followup[-2].content if followup[-2].type == "human" else "Follow-up")
    print(followup[-1].content)
    assert "18" in followup[-1].content and "april" in followup[-1].content.lower()

    for application, name, years, skills in applications:
        result, history = review(llm, application)
        checked = {c["args"]["skill"].lower() for c in calls(history)}
        assert skills <= checked
        assert result.applicant_name == name and result.years_of_experience == years
        assert skills <= {skill.lower() for skill in result.skills}
        print(result.model_dump_json(indent=2))
    print("All Session 5 checks passed.")


if __name__ == "__main__":
    try:
        run()
    except Exception as error:
        print("Check failed.", type(error).__name__, getattr(error, "status_code", "") or "")
        raise SystemExit(1) from None
