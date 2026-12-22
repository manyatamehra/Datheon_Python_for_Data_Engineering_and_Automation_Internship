
import os
import smtplib
import logging

from email.message import EmailMessage


logger = logging.getLogger(__name__)


def send_email_report(summary):

    sender_email = os.getenv("SMTP_EMAIL")
    app_password = os.getenv("SMTP_APP_PASSWORD")
    recipient_email = os.getenv("RECIPIENT_EMAIL")

    
    if not sender_email or not app_password or not recipient_email:
        logger.error("Email credentials are missing.")
        print("Email notification skipped: credentials missing.")
        return False

    
    message = EmailMessage()

    message["Subject"] = "Datheon Pipeline Execution Report"
    message["From"] = sender_email
    message["To"] = recipient_email

    message.set_content(
        f"""
Datheon Automated Pipeline Report

Pipeline Status: {summary['status']}

Books Extracted: {summary['extracted_count']}
Books Cleaned: {summary['cleaned_count']}
Books Loaded: {summary['loaded_count']}

Thank you.
Datheon Automated Pipeline
"""
    )

    try:

        
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:

            server.login(sender_email, app_password)

            server.send_message(message)

        logger.info("Email report sent successfully.")
        print("Email notification sent successfully!")

        return True

    except Exception:
        logger.exception("Failed to send email report.")
        print("Email notification failed. Check the pipeline log.")
        return False
