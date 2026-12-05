import pytest
from src.repair_engine import TenvoraRepairAndForecastEngine


@pytest.fixture
def sample_scan_report():
    return {
        "target": "https://example.com",
        "weakness_finder": {
            "status_code": 200,
            "security_score": 60,
            "vulnerabilities": [
                {
                    "issue": "Missing Content-Security-Policy (CSP)",
                    "severity": "High",
                    "remediation": "Implement CSP to prevent XSS.",
                }
            ],
        },
        "quantum_readiness_audit": {
            "tls_version": "TLSv1.3",
            "cipher_suite": "TLS_AES_256_GCM_SHA384",
            "key_bits": 256,
            "quantum_status": "Transition Ready (Strong Classical)",
        },
    }


def test_verified_safe_repair_generation(sample_scan_report):
    engine = TenvoraRepairAndForecastEngine()
    result = engine.generate_verified_repairs_and_forecast(
        sample_scan_report, server_type="Nginx"
    )

    assert result["verification_status"] == "VERIFIED_SAFE"
    assert len(result["verified_repairs"]) == 1
    assert "Content-Security-Policy" in result["verified_repairs"][0]["server_config_code"]
    assert result["ai_threat_forecast"]["overall_risk_level"] == "High"
    assert len(result["ai_threat_forecast"]["predicted_attacks"]) >= 1


def test_safety_gate_blocks_insecure_wildcards():
    engine = TenvoraRepairAndForecastEngine()
    insecure_data = {
        "verified_repairs": [
            {"server_config_code": "add_header Content-Security-Policy 'default-src *';"}
        ]
    }
    assert engine._verify_fix_safety(insecure_data) is False
