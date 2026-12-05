import ipaddress
import socket
import ssl
from typing import Any, Dict
from urllib.parse import urlparse
import requests


class SecurityScannerError(Exception):
    """Custom exception for scanner validation and network errors."""


class TenvoraScanner:
    """
    Core Scanning Engine for TENVORA SHIELD.
    Performs non-intrusive Weakness Finding and Quantum Readiness Audits.
    """

    def __init__(self, timeout: int = 10):
        self.timeout = timeout
        self.headers = {
            "User-Agent": "TenvoraShield-SecurityAuditor/1.0 (+https://tenvora.io)"
        }

    def _validate_and_resolve_url(self, target_url: str) -> tuple[str, str]:
        """
        Validates URL format and prevents SSRF attacks by blocking private/local IPs.
        """
        if not target_url.startswith(("http://", "https://")):
            target_url = f"https://{target_url}"

        parsed = urlparse(target_url)
        hostname = parsed.hostname

        if not hostname:
            raise SecurityScannerError("Invalid URL provided.")

        try:
            ip_str = socket.gethostbyname(hostname)
            ip_obj = ipaddress.ip_address(ip_str)

            # SSRF Protection: Block internal, loopback, and reserved IP addresses
            if (
                ip_obj.is_private
                or ip_obj.is_loopback
                or ip_obj.is_reserved
                or ip_obj.is_multicast
            ):
                raise SecurityScannerError(
                    "Scanning private or internal networks is strictly prohibited."
                )

            return target_url, hostname
        except socket.gaierror:
            raise SecurityScannerError(f"Could not resolve domain: {hostname}")

    def check_weaknesses(self, target_url: str) -> Dict[str, Any]:
        """
        Checks HTTP security headers and basic server exposure.
        """
        findings = []
        score = 100

        try:
            response = requests.get(
                target_url,
                headers=self.headers,
                timeout=self.timeout,
                allow_redirects=True,
            )
            resp_headers = {k.lower(): v for k, v in response.headers.items()}

            # Essential Security Headers Check
            security_headers = {
                "strict-transport-security": (
                    "Missing HSTS Header",
                    "High",
                    20,
                    "Add Strict-Transport-Security header to enforce HTTPS.",
                ),
                "content-security-policy": (
                    "Missing Content-Security-Policy (CSP)",
                    "High",
                    20,
                    "Implement CSP to prevent XSS and data injection attacks.",
                ),
                "x-frame-options": (
                    "Missing X-Frame-Options",
                    "Medium",
                    15,
                    "Set X-Frame-Options to DENY or SAMEORIGIN to prevent Clickjacking.",
                ),
                "x-content-type-options": (
                    "Missing X-Content-Type-Options",
                    "Low",
                    10,
                    "Set X-Content-Type-Options to 'nosniff'.",
                ),
            }

            for header, (title, severity, penalty, fix) in security_headers.items():
                if header not in resp_headers:
                    score -= penalty
                    findings.append({
                        "issue": title,
                        "severity": severity,
                        "remediation": fix,
                    })

            # Check for Information Disclosure
            if "server" in resp_headers:
                findings.append({
                    "issue": f"Server Banner Exposed ({resp_headers['server']})",
                    "severity": "Low",
                    "remediation": "Hide server version headers to reduce reconnaissance info.",
                })
                score -= 5

            return {
                "status_code": response.status_code,
                "security_score": max(score, 0),
                "vulnerabilities": findings,
            }

        except requests.RequestException as e:
            raise SecurityScannerError(f"HTTP request failed: {str(e)}")

    def audit_quantum_readiness(self, hostname: str, port: int = 443) -> Dict[str, Any]:
        """
        Evaluates TLS version and Cipher suite against Post-Quantum Cryptography (PQC) readiness.
        """
        context = ssl.create_default_context()
        try:
            with socket.create_connection((hostname, port), timeout=self.timeout) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    tls_version = ssock.version()
                    cipher_name, _, secret_bits = ssock.cipher()

                    # Evaluate Quantum Readiness
                    is_tls_13 = tls_version == "TLSv1.3"
                    is_strong_cipher = secret_bits >= 256

                    if is_tls_13 and is_strong_cipher:
                        readiness = "Transition Ready (Strong Classical)"
                        recommendation = (
                            "TLS 1.3 and 256-bit encryption detected. Next step: "
                            "Enable hybrid post-quantum key exchange (X25519Kyber768) on your web server."
                        )
                    else:
                        readiness = "Vulnerable to Quantum Decryption (Harvest Now, Decrypt Later)"
                        recommendation = (
                            "Upgrade to TLS 1.3 with AES-256-GCM immediately and plan migration "
                            "to NIST Post-Quantum Cryptography (ML-KEM / Kyber) standards."
                        )

                    return {
                        "tls_version": tls_version,
                        "cipher_suite": cipher_name,
                        "key_bits": secret_bits,
                        "quantum_status": readiness,
                        "quantum_remediation": recommendation,
                    }
        except Exception as e:
            return {
                "quantum_status": "Audit Failed",
                "error": f"Could not establish SSL/TLS connection: {str(e)}",
            }

    def run_full_scan(self, raw_url: str) -> Dict[str, Any]:
        """
        Master function to run both Weakness Finder and Quantum Audit safely.
        """
        clean_url, hostname = self._validate_and_resolve_url(raw_url)
        weakness_report = self.check_weaknesses(clean_url)
        quantum_report = self.audit_quantum_readiness(hostname)

        return {
            "target": clean_url,
            "weakness_finder": weakness_report,
            "quantum_readiness_audit": quantum_report,
        }


if __name__ == "__main__":
    # Quick local test
    scanner = TenvoraScanner()
    try:
        result = scanner.run_full_scan("example.com")
        import json
        print(json.dumps(result, indent=4))
    except SecurityScannerError as err:
        print(f"Scan Blocked/Failed: {err}")
