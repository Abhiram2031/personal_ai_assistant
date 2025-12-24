import os
from openai import OpenAI, RateLimitError

def generate_ai_summary(username: str, summary: dict):
    api_key = os.getenv("OPENAI_API_KEY")

    # Safety check
    if not api_key:
        return {
            "username": username,
            "ai_summary": "AI service is not configured (missing OpenAI API key)."
        }

    client = OpenAI(api_key=api_key)

    commits = summary.get("commits", 0)
    prs = summary.get("pull_requests", 0)
    issues = summary.get("issues", 0)

    prompt = f"""
You are an AI productivity coach for a software developer.

Today's GitHub activity:
- Commits: {commits}
- Pull Requests: {prs}
- Issues: {issues}

Summarize productivity and suggest one improvement.
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=120
        )

        ai_text = response.choices[0].message.content

    except RateLimitError:
        ai_text = (
            f"You had {commits} commits, {prs} PRs, and {issues} issues today. "
            f"Try batching work and reducing context switching tomorrow."
        )

    return {
        "username": username,
        "ai_summary": ai_text
    }
