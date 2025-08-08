import json
import smtplib
import os
import csv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Load email accounts from JSON file
with open(os.getenv("EMAIL_ACCOUNTS_FILE"), 'r') as f:
    email_accounts = json.load(f)
    
    
sender_name = "Ramani Moganti"


current_account_index = 0
emails_sent_with_current_account = 0
MAX_EMAILS_PER_ACCOUNT = 100

SMTP_HOST = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT"))
REPLY_TO_EMAIL = os.getenv("REPLY_TO_EMAIL")

LOG_FILE = "logs/sent_emails.csv"
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

# Path to resume PDF
RESUME_PATH = os.path.join("resumes", "Ramani_resume.pdf")  # <-- Place your PDF file in the same directory as this script

# Subject and Body (updated body with LinkedIn link)
subject = "GenAI Engineer | USC | Seeking Opportunities"

text_body = """Hi,

My name is name, and content 

Best regards,
name
📞 phonjne number
✉ @gmail.com
🔗  add linkedinurl/"""

def get_next_email_account():
    global current_account_index, emails_sent_with_current_account
    if emails_sent_with_current_account >= MAX_EMAILS_PER_ACCOUNT:
        current_account_index = (current_account_index + 1) % len(email_accounts)
        emails_sent_with_current_account = 0
        print(f"\nSwitching to email account: {email_accounts[current_account_index]['EMAIL_USER']}\n")
    account = email_accounts[current_account_index]
    emails_sent_with_current_account += 1
    return account

def log_sent(email, sender_email):
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if f.tell() == 0:
            writer.writerow(["Sender Email", "Recipient Email", "Timestamp"])
        writer.writerow([sender_email, email, datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

def send_email(to_email):
    account = get_next_email_account()
    sender_email = account["EMAIL_USER"]
    msg = MIMEMultipart()
    msg["Subject"] = subject
    msg["From"] = f"{sender_name} <{sender_email}>"
    msg["To"] = to_email
    msg["Reply-To"] = REPLY_TO_EMAIL

    # Attach email body
    msg.attach(MIMEText(text_body, "plain"))

    # Attach resume PDF
    if os.path.exists(RESUME_PATH):
        with open(RESUME_PATH, "rb") as f:
            part = MIMEApplication(f.read(), Name=os.path.basename(RESUME_PATH))
        part['Content-Disposition'] = f'attachment; filename="{os.path.basename(RESUME_PATH)}"'
        msg.attach(part)
    else:
        print(f"⚠ Resume file not found: {RESUME_PATH}")

    # Send the email
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(account["EMAIL_USER"], account["EMAIL_PASS"])
        server.send_message(msg)

    return account["EMAIL_USER"]

def run():
    input_file = "vendoremails.csv"
    temp_file = "vendoremail_updated.csv"

    if not os.path.exists(input_file):
        print(f"{input_file} not found.")
        return

    updated_rows = []
    with open(input_file, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        fieldnames = reader.fieldnames
        if "sent_from" not in fieldnames:
            fieldnames.append("sent_from")  # add column if not present

        for row in reader:
            email = row.get("email", "").strip()
            if not email or '@' not in email:
                print(f"Skipping invalid email: {email}")
                row["sent_from"] = ""
                updated_rows.append(row)
                continue

            try:
                sender_email = send_email(email)
                log_sent(email, sender_email)
                print(f"Sent to {email} using {sender_email}")
                row["sent_from"] = sender_email
            except Exception as e:
                print(f"Failed to send to {email}: {e}")
                row["sent_from"] = ""

            updated_rows.append(row)

    # Write back to original file (safe with temp file)
    with open(temp_file, "w", newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(updated_rows)

    os.replace(temp_file, input_file)
    print(f"Updated CSV written to: {input_file}")

if __name__ == "__main__":
    run()












