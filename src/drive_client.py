from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CREDENTIALS_PATH = PROJECT_ROOT / ".secrets" / "credentials.json"

def check_credentials() -> bool:
    return CREDENTIALS_PATH.is_file()
    
if __name__ == "__main__":
    print("Credentials available:", check_credentials())

#auth g-drive

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Read-only access to Google Drive.
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

# Store OAuth tokens outside GitHub.
TOKEN_PATH = PROJECT_ROOT / ".secrets" / "token.json"

def authenticate_drive():
    if not check_credentials():
        raise FileNotFoundError("Google OAuth credentials file not found.")

    creds = None

    # Reuse previously saved authentication credentials.
    if TOKEN_PATH.is_file():
        creds = Credentials.from_authorized_user_file(
            str(TOKEN_PATH), SCOPES
        )

    # Authenticate if existing credentials are missing or invalid.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_PATH), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save credentials for future runs.
        TOKEN_PATH.write_text(creds.to_json(), encoding="utf-8")
        TOKEN_PATH.chmod(0o600)

    return creds

def get_drive_service():
    """Create an authenticated Google Drive API client."""
    creds = authenticate_drive()

    service = build(
        "drive",
        "v3",
        credentials=creds
    )

    return service

def get_file_metadata(service, file_id: str) -> dict:
    """Retrieve basic metadata for a Google Drive file."""

    metadata = (
        service.files()
        .get(
            fileId=file_id,
            fields="id,name,mimeType,size"
        )
        .execute()
    )

    return metadata

def download_csv(service, file_id: str, metadata: dict) -> str:
    """Retrieve CSV content from Google Drive."""

    mime_type = metadata.get("mimeType")

    if mime_type == "application/vnd.google-apps.spreadsheet":
        request = service.files().export_media(
            fileId=file_id,
            mimeType="text/csv"
        )

    elif mime_type == "text/csv":
        request = service.files().get_media(
            fileId=file_id
        )

    else:
        raise ValueError(f"Unsupported file type: {mime_type}")

    csv_bytes = request.execute()

    return csv_bytes.decode("utf-8-sig")

   
# file_id = "1h60vDBSNZz5_o00qDUvcU1uLpwZZd0d-XmmCw9QaPxg" #FileID after d/... for copied file link from drive
if __name__ == "__main__":
    service = get_drive_service()

    file_id = "1h60vDBSNZz5_o00qDUvcU1uLpwZZd0d-XmmCw9QaPxg"

    metadata = get_file_metadata(service, file_id)
    csv_content = download_csv(service, file_id, metadata)

    print("File retrieved successfully")
    print("Content type:", type(csv_content))
    print("Characters retrieved:", len(csv_content))
