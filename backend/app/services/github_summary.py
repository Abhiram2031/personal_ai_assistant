def summarize_github_events(events):
    if not isinstance(events, list):
        return {
            "commits": 0,
            "pull_requests": 0,
            "issues": 0
        }

    commits = 0
    prs = 0
    issues = 0

    for event in events:
        event_type = event.get("type")

        if event_type == "PushEvent":
            commits += 1
        elif event_type == "PullRequestEvent":
            prs += 1
        elif event_type == "IssuesEvent":
            issues += 1

    return {
        "commits": commits,
        "pull_requests": prs,
        "issues": issues
    }
