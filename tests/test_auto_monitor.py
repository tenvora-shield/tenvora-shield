from unittest.mock import MagicMock, patch
from src.auto_monitor import run_24_7_monitoring_cycle, send_zero_retention_pdf_email


@patch("src.auto_monitor.smtplib.SMTP")
def test_send_zero_retention_pdf_email(mock_smtp, monkeypatch):
    monkeypatch.setenv("SMTP_LOGIN", "test_login@smtp-brevo.com")
    monkeypatch.setenv("SMTP_PASSWORD", "test_smtp_key")
    monkeypatch.setenv("SENDER_EMAIL", "security@tenvora.io")

    mock_server = MagicMock()
    mock_smtp.return_value.__enter__.return_value = mock_server

    fake_pdf = b"%PDF-1.4 fake report content"
    send_zero_retention_pdf_email(
        "client@business.com", "https://business.com", 92, fake_pdf
    )

    mock_server.starttls.assert_called_once()
    mock_server.login.assert_called_once_with(
        "test_login@smtp-brevo.com", "test_smtp_key"
    )
    mock_server.send_message.assert_called_once()


@patch("src.auto_monitor.send_zero_retention_pdf_email")
@patch("src.auto_monitor.TenvoraScanner")
@patch("src.auto_monitor.TenvoraEncryptedVault")
def test_run_24_7_monitoring_cycle(
    mock_vault_cls, mock_scanner_cls, mock_send_email
):
    # Setup mock due client
    mock_vault = MagicMock()
    mock_vault.get_clients_due_for_weekly_report.return_value = [
        {
            "id": 1,
            "email": "ceo@client.com",
            "url": "https://client.com",
            "server_type": "Nginx",
        }
    ]
    mock_vault_cls.return_value = mock_vault

    # Setup mock scan result
    mock_scanner = MagicMock()
    mock_scanner.run_full_scan.return_value = {
        "target": "https://client.com",
        "weakness_finder": {
            "security_score": 85,
            "vulnerabilities": [],
        },
        "quantum_readiness_audit": {
            "tls_version": "TLSv1.3",
            "cipher_suite": "TLS_AES_256_GCM_SHA384",
            "key_bits": 256,
            "quantum_status": "Transition Ready (Strong Classical)",
            "quantum_remediation": "Enable hybrid X25519Kyber768.",
        },
    }
    mock_scanner_cls.return_value = mock_scanner

    run_24_7_monitoring_cycle()

    mock_send_email.assert_called_once()
    mock_vault.mark_report_sent.assert_called_once_with(1)
