import os
import base64
import email
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Step 1: Set the Gmail API access scope
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

# Step 2: Authentication function
def authenticate_gmail():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    else:
        flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return build('gmail', 'v1', credentials=creds)

# Step 3: Read unread emails and download PDF/DOCX attachments
def save_attachments(service):
    results = service.users().messages().list(userId='me', labelIds=['INBOX'], q="is:unread").execute()
    messages = results.get('messages', [])

    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
        headers = msg_data['payload']['headers']
        from_email = next((h['value'] for h in headers if h['name'] == 'From'), '')

        parts = msg_data['payload'].get('parts', [])
        for part in parts:
            filename = part.get("filename")
            body = part.get("body", {})
            data = body.get("data")
            if filename and data and (filename.endswith('.pdf') or filename.endswith('.docx')):
                file_data = base64.urlsafe_b64decode(data)
                filepath = os.path.join("downloads", filename)
                with open(filepath, "wb") as f:
                    f.write(file_data)
                print(f"Downloaded {filename} from {from_email}")

# Step 4: Run the main code
if __name__ == '__main__':
    os.makedirs("downloads", exist_ok=True)
    service = authenticate_gmail()
    save_attachments(service)
