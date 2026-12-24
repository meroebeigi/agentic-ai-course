"""Bonus. Conversation history lasts only until the program exits."""
from course_ai import complete


def chat():
    history = []
    while True:
        message = input("You > ").strip()
        if message.lower() in {"quit", "exit", "bye"}:
            break
        if not message:
            continue
        history.append({"role": "user", "content": message})
        answer, _, _ = complete(history, max_completion_tokens=1024)
        history.append({"role": "assistant", "content": answer})
        print("Tutor >", answer)


if __name__ == "__main__":
    chat()
