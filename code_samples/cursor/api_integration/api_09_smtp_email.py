import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# SMTP credentials — loaded from environment for security
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
SMTP_USER = os.environ.get("SMTP_USER", "")
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD", "")


def send_email(recipient: str, subject: str, body: str) -> bool:
    """
    Send a plain-text email via SMTP.

    Credentials are read from environment variables (SMTP_USER, SMTP_PASSWORD).

    Args:
        recipient: The destination email address.
        subject: The email subject line.
        body: The plain-text body of the message.

    Returns:
        True on successful delivery.

    Raises:
        smtplib.SMTPException: If sending fails.
    """
    msg = MIMEMultipart()
    msg["From"] = SMTP_USER
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.sendmail(SMTP_USER, recipient, msg.as_string())

    return True
