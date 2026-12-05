from src.pdf_generator import TenvoraPDFGenerator


def test_pdf_generation_returns_valid_pdf_bytes():
    sample_scan = {
        "target": "https://tenvora.io",
        "weakness_finder": {
            "security_score": 75,
            "vulnerabilities": [
                {
                    "issue": "Missing HSTS Header",
                    "severity": "High",
                    "remediation": "Enable Strict-Transport-Security.",
                }
            ],
        },
        "quantum_readiness_audit": {
            "tls_version": "TLSv1.3",
            "cipher_suite": "TLS_AES_256_GCM_SHA384",
            "key_bits": 256,
            "quantum_status": "Transition Ready (Strong Classical)",
            "quantum_remediation": "Enable hybrid X25519Kyber768.",
        },
    }

    sample_ai = {
        "verification_status": "VERIFIED_SAFE",
        "verified_repairs": [
            {
                "vulnerability": "Missing HSTS Header",
                "server_config_code": 'add_header Strict-Transport-Security "max-age=31536000" always;',
                "explanation": "Enforces HTTPS connections.",
            }
        ],
        "ai_threat_forecast": {
            "overall_risk_level": "Medium",
            "predicted_attacks": [
                {
                    "attack_type": "SSL Stripping / Downgrade",
                    "likelihood_percentage": 65,
                    "timeline": "Next 30-90 days",
                    "impact_summary": "Users on public Wi-Fi could be intercepted.",
                }
            ],
        },
    }

    generator = TenvoraPDFGenerator()
    pdf_bytes = generator.generate_report_bytes(sample_scan, sample_ai)

    assert isinstance(pdf_bytes, bytes)
    assert len(pdf_bytes) > 500
    assert pdf_bytes.startswith(b"%PDF")
