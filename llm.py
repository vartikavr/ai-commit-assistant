from openai import OpenAI

# Ollama OpenAI-compatible endpoint (local)
client = OpenAI(
    base_url="http://localhost:11434/v1",  # Ollama local server
    api_key="not-needed",                  # no key required for local server
)

def generate_commit(diff: str) -> str:
    prompt = f"""
You are an AI generating git commit messages.

Instructions:
1. Only summarize **actual changes in the diff**.
2. Follow **Conventional Commits**: feat, fix, docs.
3. **Keep under 70 characters**.
4. **Do NOT invent new features or files**.
5. If a file is removed, use wording like 'remove <file>'.
6. Output ONLY the commit message, no explanations.

Diff:
{diff}
"""

    response = client.chat.completions.create(
        model="phi3:mini",                     # Ollama model
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=60                          # add max_tokens
    )

    # The OpenAI-compatible output from Ollama is like OpenAI ChatCompletion
    commit_msg = response.choices[0].message.content.strip()
    return commit_msg.splitlines()[0]  # ensures a single line