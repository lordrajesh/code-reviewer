from ollama import Client
from config import OLLAMA_HOST, OLLAMA_MODEL

client = Client(host=OLLAMA_HOST)

def review_code(code: str, language: str) -> dict:
    """
    If code is provided — review it.
    If problem statement is provided — generate code for it.
    The LLM decides which mode based on input.
    """
    prompt = f"""You are an expert {language} developer and code reviewer.

Analyze the following input and decide what to do:
- If it looks like CODE → review it and provide:
  1. **Bugs Found** — actual errors or risky code
  2. **Suggestions** — improvements and best practices
  3. **Improved Code** — rewritten version with fixes
  4. **Explanation** — why you made those changes

- If it looks like a PROBLEM STATEMENT or QUESTION → generate code for it and provide:
  1. **Solution** — clean working code
  2. **Explanation** — how it works and why you chose this approach
  3. **Edge Cases** — what to watch out for

Input:
```{language}
{code}
```

Be specific and concise."""

    response = client.chat(
        model=OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )

    return {
        "review": response.message.content,
        "model_used": OLLAMA_MODEL,
        "language": language
    }