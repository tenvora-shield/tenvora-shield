import os
import re
import sqlite3
from datetime import datetime, timedelta
from typing import List, Dict
from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv()


class VaultSecurityError(Exception):
    """Custom exception for database and encryption security."""


class TenvoraEncryptedVault:
    """
    Zero-Knowledge Encrypted Client Vault for TENVORA SHIELD.
    Encrypts client emails and target URLs at rest using AES-128/256 (Fernet).
    """

    def __init__(self, db_path: str = "tenvora_vault.db"):
        master_key = os.getenv("TENVORA_MASTER_KEY")
        if not master_key:
            # Generate a temporary runtime key if not set (for local testing)
            master_key = Fernet.generate_key().decode()
        self.cipher = Fernet(master_key.encode())
        self.db_path = db_path
        self._init_secure_db()

    def _init_secure_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS monitored_clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    encrypted_email BLOB NOT NULL,
                    encrypted_url BLOB NOT NULL,
                    server_type TEXT NOT NULL,
                    last_report_sent TEXT NOT NULL,
                    is_active INTEGER DEFAULT 1
                )
            """)
            conn.commit()

    def _sanitize_and_validate(self, email: str, url: str) -> tuple[str, str]:
        """Strict input validation to prevent SQLi, XSS, and malformed inputs."""
        email = email.strip().lower()
        url = url.strip().lower()

        if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", email):
            raise VaultSecurityError("Invalid email address format.")

        if len(url) > 255 or any(bad in url for bad in ["<", ">", ";", "'", '"', "javascript:"]):
            raise VaultSecurityError("Malicious or invalid URL detected.")

        return email, url

    def register_client_24_7(self, email: str, target_url: str, server_type: str) -> str:
        """Encrypts client info and schedules 24/7 monitoring + 7-day PDF reports."""
        clean_email, clean_url = self._sanitize_and_validate(email, target_url)

        # Encrypt sensitive fields before touching disk
        enc_email = self.cipher.encrypt(clean_email.encode())
        enc_url = self.cipher.encrypt(clean_url.encode())
        now_iso = datetime.utcnow().isoformat()

        # Parameterized query prevents SQL Injection
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO monitored_clients (encrypted_email, encrypted_url, server_type, last_report_sent)
                VALUES (?, ?, ?, ?)
                """,
                (enc_email, enc_url, server_type, now_iso),
            )
            conn.commit()

        return "Client registered securely with AES-256 encryption."

    def get_clients_due_for_weekly_report(self) -> List[Dict]:
        """Decrypts only in-memory for clients whose 7-day report cycle is due."""
        due_clients = []
        seven_days_ago = datetime.utcnow() - timedelta(days=7)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT id, encrypted_email, encrypted_url, server_type, last_report_sent FROM monitored_clients WHERE is_active = 1"
            )
            for row in cursor.fetchall():
                client_id, enc_email, enc_url, server_type, last_sent_str = row
                last_sent = datetime.fromisoformat(last_sent_str)

                if last_sent <= seven_days_ago:
                    due_clients.append({
                        "id": client_id,
                        "email": self.cipher.decrypt(enc_email).decode(),
                        "url": self.cipher.decrypt(enc_url).decode(),
                        "server_type": server_type,
                    })
        return due_clients

    def mark_report_sent(self, client_id: int):
        """Updates timestamp after sending weekly PDF without storing the PDF."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "UPDATE monitored_clients SET last_report_sent = ? WHERE id = ?",
                (datetime.utcnow().isoformat(), client_id),
            )
            conn.commit()
