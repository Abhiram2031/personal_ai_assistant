def generate_daily_report(username: str, summary: dict):
    commits = summary.get("commits", 0)
    prs = summary.get("pull_requests", 0)
    issues = summary.get("issues", 0)

    report = (
        f"Today {username} made {commits} commits, "
        f"opened {prs} pull requests, "
        f"and worked on {issues} issues."
    )

    return {
        "username": username,
        "report": report
    }
