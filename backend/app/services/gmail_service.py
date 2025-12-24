import os
import pickle
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

# Read-only Gmail access (safe)
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def get_gmail_service():
    creds = None

    # token.pickle stores the user's access and refresh tokens
    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            creds = pickle.load(token)

    # If there are no valid credentials, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "backend/app/credentials.json",
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save the credentials for the next run
        with open("token.pickle", "wb") as token:
            pickle.dump(creds, token)

    return build("gmail", "v1", credentials=creds)
def get_gmail_summary():
    service = get_gmail_service()

    unread = service.users().messages().list(
        userId="me",
        q="is:unread"
    ).execute()

    important = service.users().messages().list(
        userId="me",
        q="is:important"
    ).execute()

    return {
        "unread_emails": unread.get("resultSizeEstimate", 0),
        "important_emails": important.get("resultSizeEstimate", 0)
    }
