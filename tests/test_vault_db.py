import sqlite3
from datetime import datetime, timedelta
import pytest
from cryptography.fernet import Fernet
from src.vault_db import TenvoraEncryptedVault, VaultSecurityError


@pytest.fixture
def temp_vault(tmp_path, monkeypatch):
    # Set a valid temporary AES master key for testing
    test_key = Fernet.generate_key().decode()
    monkeypatch.setenv("TENVORA_MASTER_KEY", test_key)
    db_file = tmp_path / "test_tenvora.db"
    return TenvoraEncryptedVault(db_path=str(db_file))


def test_client_data_is_encrypted_at_rest(temp_vault):
    secret_email = "founder@startup.com"
    secret_url = "https://startup.com"

    temp_vault.register_client_24_7(secret_email, secret_url, "Nginx")

    # Read raw database bytes directly to verify zero plaintext exposure
    with sqlite3.connect(temp_vault.db_path) as conn:
        row = conn.execute(
            "SELECT encrypted_email, encrypted_url FROM monitored_clients"
        ).fetchone()

    assert secret_email.encode() not in row[0]
    assert secret_url.encode() not in row[1]


def test_blocks_malicious_inputs_and_invalid_emails(temp_vault):
    with pytest.raises(VaultSecurityError):
        temp_vault.register_client_24_7("not-an-email", "https://example.com", "Nginx")

    with pytest.raises(VaultSecurityError):
        temp_vault.register_client_24_7(
            "admin@example.com", "https://example.com'; DROP TABLE monitored_clients;--", "Nginx"
        )


def test_weekly_report_due_logic(temp_vault):
    temp_vault.register_client_24_7("owner@site.com", "https://site.com", "Apache")

    # Should NOT be due immediately after registration
    assert len(temp_vault.get_clients_due_for_weekly_report()) == 0

    # Simulate 8 days passing by backdating last_report_sent
    eight_days_ago = (datetime.utcnow() - timedelta(days=8)).isoformat()
    with sqlite3.connect(temp_vault.db_path) as conn:
        conn.execute("UPDATE monitored_clients SET last_report_sent = ?", (eight_days_ago,))
        conn.commit()

    due = temp_vault.get_clients_due_for_weekly_report()
    assert len(due) == 1
    assert due[0]["email"] == "owner@site.com"
    assert due[0]["url"] == "https://site.com"
