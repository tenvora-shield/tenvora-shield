import socket
import ssl
from typing import Any, Dict, List


class QuantumCBOMEngine:
    """
    Generates a Cryptographic Bill of Materials (CBOM) and calculates
    Quantum Attack-Time Risk using Mosca's Theorem (X + Y > Z).
    """

    def __init__(self, timeout: int = 10):
        self.timeout = timeout
        # Conservative industry baseline for Cryptographically Relevant Quantum Computer (CRQC)
        self.estimated_crqc_years_z = 7

    def generate_cbom(self, hostname: str, port: int = 443) -> Dict[str, Any]:
        """
        Extracts TLS handshake and X.509 certificate cryptographic components
        into a structured Cryptographic Bill of Materials (CBOM).
        """
        context = ssl.create_default_context()
        assets: List[Dict[str, str]] = []

        try:
            with socket.create_connection((hostname, port), timeout=self.timeout) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    tls_version = ssock.version() or "Unknown"
                    cipher_name, _, key_bits = ssock.cipher()
                    cert = ssock.getpeercert()

                    # 1. Transport Protocol Asset
                    assets.append({
                        "component": "Transport Layer Protocol",
                        "algorithm": tls_version,
                        "key_strength": f"{key_bits}-bit",
                        "quantum_resistance": "Partial (Symmetric Safe)" if tls_version == "TLSv1.3" else "Vulnerable",
                    })

                    # 2. Symmetric Bulk Encryption Asset
                    is_aes256 = "256" in cipher_name or "CHACHA20" in cipher_name
                    assets.append({
                        "component": "Symmetric Data Encryption",
                        "algorithm": cipher_name,
                        "key_strength": f"{key_bits}-bit",
                        "quantum_resistance": "Quantum-Safe (Grover-Resistant)" if is_aes256 else "Weak (Upgrade to 256-bit)",
                    })

                    # 3. Key Exchange & Asymmetric Signature Asset
                    # Classical RSA/ECDHE key exchanges are vulnerable to Shor's Algorithm
                    has_pqc_hybrid = "KYBER" in cipher_name.upper() or "MLKEM" in cipher_name.upper()
                    assets.append({
                        "component": "Key Exchange & Public-Key Auth",
                        "algorithm": "Hybrid PQC (ML-KEM)" if has_pqc_hybrid else "Classical ECDHE / RSA",
                        "key_strength": "256-bit ECC / 2048-bit RSA",
                        "quantum_resistance": "Quantum-Safe (NIST PQC)" if has_pqc_hybrid else "Broken by Shor's Algorithm",
                    })

                    # 4. Certificate Expiry Metadata
                    not_after = cert.get("notAfter", "Unknown") if cert else "Unknown"
                    assets.append({
                        "component": "X.509 Leaf Certificate",
                        "algorithm": "SHA-256 with RSA/ECDSA",
                        "key_strength": f"Expires: {not_after}",
                        "quantum_resistance": "Requires ML-DSA (Dilithium) Migration",
                    })

                    return {
                        "target": hostname,
                        "cbom_standard": "CycloneDX-CBOM-1.6-Lite",
                        "total_crypto_assets": len(assets),
                        "pqc_ready": has_pqc_hybrid,
                        "assets": assets,
                    }

        except Exception as e:
            return {
                "target": hostname,
                "cbom_standard": "CycloneDX-CBOM-1.6-Lite",
                "total_crypto_assets": 0,
                "pqc_ready": False,
                "error": f"CBOM extraction failed: {str(e)}",
                "assets": [],
            }

    def evaluate_moscas_theorem(
        self,
        data_shelf_life_x: int = 7,
        migration_time_y: int = 2,
        pqc_ready: bool = False,
    ) -> Dict[str, Any]:
        """
        Applies Mosca's Theorem: X + Y > Z
        X = Data confidentiality shelf-life (years)
        Y = Time required to migrate to Post-Quantum Cryptography (years)
        Z = Estimated years until quantum computers break RSA/ECC
        """
        z = self.estimated_crqc_years_z
        total_exposure_window = data_shelf_life_x + migration_time_y
        time_margin = z - total_exposure_window

        if pqc_ready:
            status = "QUANTUM PROTECTED"
            urgency = "Low"
            verdict = "Your infrastructure already uses NIST Post-Quantum hybrid key exchange."
        elif total_exposure_window > z:
            status = "CRITICAL: HARVEST-NOW-DECRYPT-LATER EXPOSURE"
            urgency = "Immediate Action Required"
            verdict = (
                f"Mosca Violation (X={data_shelf_life_x}y + Y={migration_time_y}y = {total_exposure_window}y > Z={z}y). "
                f"Data encrypted today is already within the quantum decryption window by {abs(time_margin)} year(s)."
            )
        else:
            status = "MODERATE: MIGRATION WINDOW OPEN"
            urgency = "Plan Within 12 Months"
            verdict = (
                f"You have a {time_margin}-year buffer before your data shelf-life intersects "
                f"the estimated quantum threat horizon (Z={z}y)."
            )

        return {
            "formula": f"X ({data_shelf_life_x}y) + Y ({migration_time_y}y) vs Z ({z}y)",
            "shelf_life_x": data_shelf_life_x,
            "migration_time_y": migration_time_y,
            "quantum_horizon_z": z,
            "exposure_years": total_exposure_window,
            "status": status,
            "urgency": urgency,
            "verdict": verdict,
        }
