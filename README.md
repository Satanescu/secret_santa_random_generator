# secret_santa_random_generator

This project automates the Secret Santa process by generating random giver-receiver pairs and sending each participant a personalized email using the Gmail API with OAuth 2.0 Desktop authentication.

The application runs locally, requires no passwords, and uses secure Google authorization.

🧩 How the Project Works
1. User Input

The program asks the user to enter participants in this format:

name:email, name:email, name:email


Example:

ana:ana@gmail.com, raul:raul@gmail.com, maria:maria@gmail.com


The code:

splits each entry at the comma

extracts the name and email

stores names in a list

stores emails in a dictionary

2. Secret Santa Pair Generation

The function:

def secret_santa(names):


creates two identical lists of participants:

givers

receivers

It then randomly shuffles the receivers list until no giver is matched with themselves.
The result is returned as a dictionary:

{
  "Ana": "Raul",
  "Raul": "Maria",
  "Maria": "Ana"
}


Every person gives a gift to exactly one unique participant.

3. Gmail API Authentication

Email sending is handled using:

Google API Python Client

OAuth 2.0 Desktop App flow

Two files are used:

✔ client_secret_XXXXX.json

Downloaded from Google Cloud Console → identifies your app.

✔ token.json

Generated automatically after you log in through the browser.
This file stores your access token, so you do not need to log in again.

4. Sending Emails to All Participants

For each Secret Santa pair, the script creates a personalized message:

Hello Ana!
You will be giving a gift to: Raul


Email sending is done using:

service.users().messages().send(...)


The message is encoded in base64 as required by the Gmail API.

Each participant receives an automatic email from your Gmail account (authorized through OAuth).

📁 Project Structure
secret_santa/
│
├── secret_santa_v1.py       # main script (Secret Santa + Gmail sending)
├── quickstart.py            # used once to generate token.json
├── client_secret_XXXX.json  # OAuth credentials from Google Cloud
├── token.json               # generated token after login
└── README.md

🚀 Setup Instructions
1. Google Cloud Setup

Go to: https://console.cloud.google.com/apis/credentials

Create an OAuth 2.0 Client ID → Desktop App

Download client_secret_XXXX.json

Place it in the project folder

Add your Gmail address as a Test User in the OAuth Consent Screen

Run:

python quickstart.py


A browser window will open → log in → allow Gmail access

token.json will be created → required for sending emails

2. Running the Secret Santa Script

After authentication is set up:

python secret_santa_v1.py


Enter the participants when prompted.

The script will:

generate valid Secret Santa pairs

display them in the console

send an email to each participant automatically
