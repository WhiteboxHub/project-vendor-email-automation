 # Mass Email To Vendors From A Candidate

This script sends personalized job application emails to recipients from a CSV file, using multiple email accounts in rotation.
It also attaches your resume PDF to each email and updates the CSV with the sent_from information.

### Create an env and activate it and install the requirements.txt

### Create a .env file in the root folder with the following content:
```
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_ACCOUNTS_FILE=email_accounts.json
REPLY_TO_EMAIL=your_reply_to_email@example.com
```
### Create email_accounts.json Example format:


```
[
    {
        "EMAIL_USER": "your_email1@gmail.com",
        "EMAIL_PASS": "your_app_password_1"
    },
    {
        "EMAIL_USER": "your_email2@gmail.com",
        "EMAIL_PASS": "your_app_password_2"
    }
]
```

IMPORTANT: Use Google App Passwords if using Gmail (regular passwords won’t work).
Enable 2FA on your Google account, then generate an App Password in account settings

### Prepare Your Resume 

Add your resume

### Add vendoremails.csv 

### Change the sender name in main file , and the content also .

### Now run python main.py


### What the Script Does 

Reads email accounts from email_accounts.json

Loads email list from vendoremails.csv

Sends personalized job application email to each recipient

Attaches resumes/resume.pdf

Updates vendoremails.csv with sent_from column

Logs all sent emails in logs/sent_emails.csv

Switches email account after MAX_EMAILS_PER_ACCOUNT is reached