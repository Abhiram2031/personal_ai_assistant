from fastapi import FastAPI
from dotenv import load_dotenv
from pathlib import Path

from .routes.github_routes import router as github_router
from .routes.gmail_routes import router as gmail_router

# Load environment variables
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(dotenv_path=BASE_DIR / ".env")

# Create FastAPI app
app = FastAPI(title="Personal AI Assistant")

# Register routers
app.include_router(github_router)
app.include_router(gmail_router)

# Root endpoint
@app.get("/")
def home():
    return {"message": "AI Assistant Backend Running"}
