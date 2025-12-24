import os
import requests

GITHUB_API_URL = "https://api.github.com"

def get_github_activity(username: str):
    token = os.getenv("GITHUB_TOKEN")

    if not token:
        return {"error": "GitHub token not found in environment"}

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }

    url = f"{GITHUB_API_URL}/users/{username}/events/public"
    response = requests.get(url, headers=headers)

    # TEMP DEBUG (VERY IMPORTANT)
    if response.status_code != 200:
        return {
            "error": "GitHub API error",
            "status_code": response.status_code,
            "response": response.text
        }

    return response.json()
