import imaplib
import email
import time
import requests
import os

EMAIL = os.environ["securitecompte2026@gmail.com"]
APP_PASSWORD = os.environ["cxbezohbklluehba"]
BOT_TOKEN = os.environ["8369511313:AAEIIZNKCqriKeAV3otafj7GJPXG6n1kLvg"]
CHAT_ID = os.environ["6742891476"]

IMAP_SERVER = "imap.gmail.com"
CHECK_INTERVAL = 60

KEYWORDS = [
    "login", "password", "security",
    "new device", "suspicious",
    "attempt", "access", "verification"
]

def send_alert(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})

def check_email():
    mail = imaplib.IMAP4_SSL(IMAP_SERVER)
    mail.login(EMAIL, APP_PASSWORD)
    mail.select("inbox")

    _, data = mail.search(None, "UNSEEN")
    for num in data[0].split():
        _, msg_data = mail.fetch(num, "(RFC822)")
        msg = email.message_from_bytes(msg_data[0][1])

        subject = (msg["subject"] or "").lower()
        sender = msg["from"]

        if any(k in subject for k in KEYWORDS):
            send_alert(
                f"⚠️ تنبيه أمني\n"
                f"📩 العنوان: {msg['subject']}\n"
                f"👤 المرسل: {sender}"
            )

    mail.logout()

while True:
    try:
        check_email()
    except Exception as e:
        send_alert(f"❗ خطأ:\n{e}")
    time.sleep(CHECK_INTERVAL)
