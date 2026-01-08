import pandas as pd
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from dotenv import load_dotenv

load_dotenv() 

MY_EMAIL = os.getenv("EMAIL_USER")
MY_PASSWORD = os.getenv("EMAIL_PASS")
EXCEL_FILE = os.getenv("EXCEL_PATH")

def send_birthday_email(to_email, name):
    try:
        msg = MIMEMultipart()
        msg['From'] = MY_EMAIL
        msg['To'] = to_email
        msg['Subject'] = f"Happy Birthday, {name}!"

        body = f"Hi {name},\n\nWishing you a fantastic birthday!\n\nYours truly,\nRishi"
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(MY_EMAIL, MY_PASSWORD)
        server.sendmail(MY_EMAIL, to_email, msg.as_string())
        server.quit()
        print(f" Email sent to {name}")
    except Exception as e:
        print(f" Failed to send to {name}: {e}")

print("--- Starting ---")

try:
    df = pd.read_excel(EXCEL_FILE)
    today = datetime.now()
    
    for index, row in df.iterrows():
        try:
            bday = pd.to_datetime(row['Birthday'])
            if bday.month == today.month and bday.day == today.day:
                send_birthday_email(row['Email'], row['Name'])
        except Exception as e:
            print(f"Skipping row {index}: {e}")

except FileNotFoundError:
    print(f" Error: No file at {EXCEL_FILE}")
except Exception as e:
    print(f" Unexpected Error: {e}")

print("--- Ending ---")