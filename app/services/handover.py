import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")

def send_alert(msg):
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(os.getenv("EMAIL"), os.getenv("EMAIL_PASS"))

        message = f"URGENT: User needs help\n\nMessage: {msg}"
        server.sendmail(os.getenv("EMAIL"), ADMIN_EMAIL, message)
        server.quit()
    except Exception as e:
        print(f"Failed to send alert: {e}")

def handover(msg):
    send_alert(msg)
    return ("I understand you'd like to speak with someone. "
            "I'm notifying a trusted person now. Please stay here—you are not alone.")
