from research import ask, saved, preference

if __name__ == "__main__":
    # Reuse thread A for the follow-up, then check an unrelated topic in B.
    preference("demo", "brief")
    for name, question in [("A", "Explain LangGraph memory"),
                           ("A", "Summarize that in one sentence."),
                           ("B", "What is the population of Mars?")]:
        print(question)
        result = ask(question, name, "demo")
        print(result["answer"], "\n")
        if result["evidence"] and not result["answer"].startswith("Simulated research"):
            raise SystemExit(1)
    print("Saved conversation lengths", len(saved("A")["history"]), len(saved("B")["history"]))
