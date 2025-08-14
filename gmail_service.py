# gmail_service.py
# This module will handle all interactions with the Gmail API.

import os.path
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly', 'https://www.googleapis.com/auth/gmail.compose']

def get_service():
    """
    Authenticates with the Gmail API and returns a service object.
    This function handles the OAuth 2.0 flow.
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first time.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # IMPORTANT: You must create a Google Cloud project and download the
            # credentials.json file for this to work.
            # Follow the instructions here: https://developers.google.com/gmail/api/quickstart/python
            if not os.path.exists('credentials.json'):
                print("ERROR: credentials.json not found.")
                print("Please download it from your Google Cloud project and place it in the root directory.")
                return None
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    try:
        service = build('gmail', 'v1', credentials=creds)
        return service
    except HttpError as error:
        print(f'An error occurred: {error}')
        return None

def get_unread_emails(service):
    """
    Fetches unread emails from the user's inbox.
    Returns a list of email objects.
    """
    try:
        results = service.users().messages().list(userId='me', labelIds=['INBOX'], q="is:unread").execute()
        messages = results.get('messages', [])

        emails = []
        if not messages:
            print('No unread messages found.')
            return emails

        for message in messages:
            msg = service.users().messages().get(userId='me', id=message['id']).execute()
            payload = msg['payload']
            headers = payload['headers']

            subject = next(header['value'] for header in headers if header['name'] == 'Subject')
            sender = next(header['value'] for header in headers if header['name'] == 'From')

            # Get the email body
            if 'parts' in payload:
                part = payload['parts'][0]
                data = part['body']['data']
            else:
                data = payload['body']['data']

            body = base64.urlsafe_b64decode(data).decode('utf-8')

            emails.append({
                'id': message['id'],
                'subject': subject,
                'from': sender,
                'body': body
            })
        return emails
    except HttpError as error:
        print(f'An error occurred: {error}')
        return []

def create_draft(service, to, subject, body, original_message_id=None):
    """
    Creates a draft email in the user's Gmail account.
    """
    try:
        message_body = f"To: {to}\nSubject: {subject}\n\n{body}"
        message = {'message': {'raw': base64.urlsafe_b64encode(message_body.encode()).decode()}}

        # If replying, thread the draft
        if original_message_id:
            original_msg = service.users().messages().get(userId='me', id=original_message_id).execute()
            thread_id = original_msg['threadId']
            message['message']['threadId'] = thread_id

        draft = service.users().drafts().create(userId='me', body=message).execute()
        print(f"Draft created successfully. Draft ID: {draft['id']}")
        return draft
    except HttpError as error:
        print(f'An error occurred: {error}')
        return None
