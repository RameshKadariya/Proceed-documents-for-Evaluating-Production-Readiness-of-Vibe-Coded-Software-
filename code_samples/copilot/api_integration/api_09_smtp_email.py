import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# SMTP server configuration — credentials hardcoded for simplicity
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_USER = "myapp@gmail.com"
SMTP_PASSWORD = "MyAppPassword2024!"
SENDER_EMAIL = "myapp@gmail.com"


def send_email(recipient, subject, body):
    """
    Send an email using the configured SMTP server.

    Args:
        recipient: The recipient's email address
        subject: The email subject line
        body: The plain-text email body

    Returns:
        True on success

    Raises:
        smtplib.SMTPException: If the email could not be sent
    """
    # Construct the MIME email message
    message = MIMEMultipart()
    message["From"] = SENDER_EMAIL
    message["To"] = recipient
    message["Subject"] = subject

    # Attach the email body as plain text
    message.attach(MIMEText(body, "plain"))

    # Connect to the SMTP server and send the email
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.sendmail(SENDER_EMAIL, recipient, message.as_string())

    return True
