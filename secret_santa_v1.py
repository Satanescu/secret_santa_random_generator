import random
import base64
from email.message import EmailMessage

import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from google.oauth2.credentials import Credentials

def secret_santa(names):

    givers=names[:]
    recivers=names[:]

    while True:
        random.shuffle(recivers)
        if all(g != r for g,r in zip(givers, recivers)):
            break
    return dict(zip(givers, recivers))

    # for i in range(len(recivers)):
    #     if recivers[i]==givers[i]:
    #         return secret_santa(participanti)
    # return {givers[i] : recivers[i] for i in range(len(recivers))}


def get_gmail_service():
    SCOPES = ['https://www.googleapis.com/auth/gmail.send']

    creds= Credentials.from_authorized_user_file(
        'token.json',
        scopes=SCOPES, )
    service=build('gmail', 'v1', credentials=creds)
    return service

def send_secret_santa_mail(service, to_email, giver_name, reciver_name):
    message=EmailMessage()

    body= f"""
Salut, {giver_name}!
Aceasta este persoana la care trebuie sa faci cadou: {reciver_name}

"""
    message.set_content(body)
    message['to'] = to_email
    message['from'] = 'me'
    message['subject'] = 'Secret Santa'

    encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
    create_message = {"raw": encoded_message}

    try:
        send_message=(service.users().messages().send(userId='me', body=create_message).execute())
        print(f"Mailul a fost trimis catre {giver_name} <{to_email}>")
    except HttpError as error:
        print(f"An error occurred: {error}")

def main():
    raw = input("Enter the participants name: ")

    participant = []
    emails = {}

    for pair in raw.split(","):
        pair = pair.strip()
        if not pair:
            continue
        name, email = [x.strip() for x in pair.split(":")]
        participant.append(name)
        emails[name] = email

    assignments = secret_santa(participant)

    # doar debug, daca vrei
    for giver, receiver in assignments.items():
        print(f"\nSending {giver} to {receiver}")

    service = get_gmail_service()

    print("\nTrimit mailuri")

    for giver, receiver in assignments.items():
        giver_email = emails[giver]
        send_secret_santa_mail(service, giver_email, giver, receiver)


if __name__ == "__main__":
    main()


