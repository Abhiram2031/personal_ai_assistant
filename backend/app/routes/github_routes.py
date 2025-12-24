from fastapi import APIRouter
from ..services.github_service import get_github_activity
from ..services.github_summary import summarize_github_events
from ..services.github_report import generate_daily_report
from ..services.ai_service import generate_ai_summary

router = APIRouter(
    prefix="/github",
    tags=["GitHub"]
)

@router.get("/activity/{username}")
def github_activity(username: str):
    return get_github_activity(username)

@router.get("/summary/{username}")
def github_summary(username: str):
    events = get_github_activity(username)
    return summarize_github_events(events)

@router.get("/daily-report/{username}")
def github_daily_report(username: str):
    events = get_github_activity(username)
    summary = summarize_github_events(events)
    return generate_daily_report(username, summary)

@router.get("/ai-summary/{username}")
def github_ai_summary(username: str):
    events = get_github_activity(username)
    summary = summarize_github_events(events)
    return generate_ai_summary(username, summary)
