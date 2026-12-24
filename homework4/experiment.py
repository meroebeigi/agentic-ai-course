from course_ai import complete

system_prompt = "You are a strict math tutor. Do not answer questions unrelated to Mathematics."
prompt = "What is the area of denmark"
trials = [
    ("Baseline", 0.2, 1.0, 120),
    ("Higher temperature", 0.9, 1.0, 120),
    ("Lower top_p", 0.2, 0.4, 120),
    ("Short token limit", 0.2, 1.0, 8),
]

for name, temperature, top_p, limit in trials:
    answer, reason, tokens = complete(
        [{"role": "system", "content": system_prompt}, {"role": "user", "content": prompt}],
        temperature=temperature, top_p=top_p, max_completion_tokens=limit
    )
    print(f"{name} ({tokens} tokens, {reason})")
    print(answer, end="\n\n")
