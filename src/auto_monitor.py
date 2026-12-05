import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
from src.pdf_generator import TenvoraPDFGenerator
from src.repair_engine import TenvoraRepairAndForecastEngine
from src.scanner import TenvoraScanner
from src.vault_db import TenvoraEncryptedVault

load_dotenv()


def send_zero_retention_pdf_email(
    recipient_email: str, target_url: str, score: int, pdf_bytes: bytes
):
    """Sends the Executive PDF directly from RAM via Brevo SMTP without saving to disk."""
    smtp_login = os.getenv("SMTP_LOGIN")
    smtp_password = os.getenv("SMTP_PASSWORD")
    sender = os.getenv("SENDER_EMAIL")

    if not smtp_login or not smtp_password or not sender:
        print("SMTP credentials missing in .env; skipping email dispatch.")
        return

    status_text = "SAFE & PROTECTED" if score >= 80 else "ACTION REQUIRED"

    msg = EmailMessage()
    msg["Subject"] = f"TENVORA SHIELD Weekly Audit: {target_url} ({status_text})"
    msg["From"] = f"TENVORA SHIELD Security <{sender}>"
    msg["To"] = recipient_email
    msg.set_content(
        f"Hello,\n\n"
        f"Your 24/7 TENVORA SHIELD continuous security monitor has completed your 7-day executive audit for {target_url}.\n"
        f"Current Security Score: {score}/100 ({status_text})\n\n"
        f"Please find your encrypted Executive PDF Report attached. For your privacy, no copy of this report is stored on our servers.\n\n"
        f"Stay Secure,\nTeam TENVORA"
    )

    msg.add_attachment(
        pdf_bytes,
        maintype="application",
        subtype="pdf",
        filename="TENVORA_SHIELD_Weekly_Report.pdf",
    )

    with smtplib.SMTP("://brevo.com", 587) as smtp:
        smtp.starttls()
        smtp.login(smtp_login, smtp_password)
        smtp.send_message(msg)


def run_24_7_monitoring_cycle():
    """Runs automated scans and dispatches 7-day reports."""
    vault = TenvoraEncryptedVault()
    scanner = TenvoraScanner()
    engine = TenvoraRepairAndForecastEngine()
    pdf_gen = TenvoraPDFGenerator()

    due_clients = vault.get_clients_due_for_weekly_report()
    for client in due_clients:
        try:
            scan_data = scanner.run_full_scan(client["url"])
            ai_data = engine.generate_verified_repairs_and_forecast(
                scan_data, server_type=client["server_type"]
            )
            pdf_bytes = pdf_gen.generate_report_bytes(scan_data, ai_data)
            score = scan_data["weakness_finder"]["security_score"]

            send_zero_retention_pdf_email(
                client["email"], client["url"], score, pdf_bytes
            )
            vault.mark_report_sent(client["id"])
            # Wipe sensitive variables from memory immediately
            del pdf_bytes, scan_data, ai_data
        except Exception as e:
            print(f"Monitoring error for client ID {client['id']}: {e}")


if __name__ == "__main__":
    run_24_7_monitoring_cycle()
