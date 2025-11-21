from __future__ import print_function

import os.path
import google.auth.transport.requests
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

# Gmail scope pentru trimitere email
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

def main():
    creds = None

    # Dacă există token.json, îl încărcăm
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    # Dacă nu există, pornim flow-ul de autorizare
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(google.auth.transport.requests.Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "client_secret_779882511013-ermo0evbmtmr0pqsot1otj6gh8v817dj.apps.googleusercontent.com.json", SCOPES)
            creds = flow.run_local_server(port=0)

        # Salvăm token-ul pentru viitor
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    print("Autorizare completă. token.json creat cu succes.")

if __name__ == "__main__":
    main()
