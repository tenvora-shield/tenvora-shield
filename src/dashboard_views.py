import time
from datetime import datetime, timezone
import streamlit as st
from src.scanner import scan_target_domain
from src.quantum_cbom import generate_cbom_and_mosca
from src.repair_engine import generate_verified_repairs, generate_90day_threat_forecast
from src.pdf_generator import build_executive_pdf_bytes
from src.vault_db import EncryptedClientVault
from src.ui_theme import render_trust_and_info_sections


def _get_sample_audit_bundle() -> dict:
    """Returns a realistic enterprise demo report without external network calls."""
    scan_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    scan_data = {
        "domain": "demo-enterprise.io",
        "resolved_ip": "104.21.48.190",
        "status_code": 200,
        "tls_version": "TLSv1.3",
        "cipher_suite": "TLS_AES_256_GCM_SHA384",
        "risk_score": 68,
        "scan_timestamp": scan_time,
        "findings": [
            {
                "severity": "Critical",
                "title": "Missing Content-Security-Policy (CSP) Header",
                "evidence": "HTTP Response Headers contained no Content-Security-Policy directive.",
                "recommendation": "Deploy a strict CSP header restricting script-src and object-src to trusted origins.",
            },
            {
                "severity": "High",
                "title": "Strict-Transport-Security (HSTS) Not Enforced",
                "evidence": "Header Strict-Transport-Security was absent on HTTPS port 443.",
                "recommendation": "Enable HSTS with max-age=63072000; includeSubDomains; preload.",
            },
            {
                "severity": "Medium",
                "title": "Missing X-Frame-Options Clickjacking Defense",
                "evidence": "Neither X-Frame-Options nor CSP frame-ancestors was detected.",
                "recommendation": "Set X-Frame-Options to DENY to prevent iframe clickjacking.",
            },
            {
                "severity": "Low",
                "title": "Server Banner Information Disclosure",
                "evidence": "Response header exposed Server: nginx/1.18.0 version metadata.",
                "recommendation": "Enable server_tokens off in Nginx configuration.",
            },
        ],
    }
    cbom_data = {
        "key_exchange": "ECDHE-RSA (2048-bit)",
        "signature_algo": "SHA256-RSA",
        "pqc_status": "QUANTUM VULNERABLE (Classical RSA-2048)",
        "mosca_x": 5,
        "mosca_y": 3,
        "mosca_z": 6,
        "mosca_urgent": True,
        "mosca_verdict": "URGENT MIGRATION: X (5y) + Y (3y) > Z (6y) — Harvest-Now-Decrypt-Later risk active.",
        "nist_recommendation": "Migrate TLS key exchange to hybrid X25519MLKEM768 (NIST FIPS 203).",
    }
    repairs = generate_verified_repairs(scan_data)
    forecast = generate_90day_threat_forecast(scan_data, cbom_data)
    return {
        "scan": scan_data,
        "cbom": cbom_data,
        "repairs": repairs,
        "forecast": forecast,
        "is_demo": True,
    }


def _check_rate_limit(cooldown_seconds: int = 8) -> bool:
    """Prevents rapid automated scan abuse per session."""
    now = time.time()
    last_scan = st.session_state.get("last_scan_ts", 0.0)
    if now - last_scan < cooldown_seconds:
        remaining = int(cooldown_seconds - (now - last_scan)) + 1
        st.warning(f"Rate limit active: please wait {remaining}s before running another live scan.")
        return False
    st.session_state["last_scan_ts"] = now
    return True


def _record_session_history(bundle: dict):
    """Stores recent scans in volatile session memory (Zero-Retention)."""
    history = st.session_state.setdefault("scan_history", [])
    scan = bundle["scan"]
    entry = {
        "domain": scan.get("domain", "unknown"),
        "risk_score": scan.get("risk_score", 0),
        "timestamp": scan.get("scan_timestamp", datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")),
        "findings_count": len(scan.get("findings", [])),
        "bundle": bundle,
    }
    history.insert(0, entry)
    st.session_state["scan_history"] = history[:5]


def render_dashboard():
    """Renders main TENVORA SHIELD SaaS interactive tabs and audit workflow."""
    if "false_positives" not in st.session_state:
        st.session_state["false_positives"] = []

    tab_audit, tab_history, tab_monitor = st.tabs([
        "Attack Surface & PQC Audit",
        "Session Scan History",
        "24/7 Continuous Shield & Pricing",
    ])

    with tab_audit:
        st.subheader("Live Domain Security & Post-Quantum Scanner")
        col_in, col_btn1, col_btn2 = st.columns([3, 1.3, 1.5])
        with col_in:
            target_input = st.text_input(
                "Target Public Domain",
                placeholder="e.g., stripe.com or yourcompany.com",
                label_visibility="collapsed",
            )
        with col_btn1:
            run_live = st.button("Run Live Audit", type="primary", use_container_width=True)
        with col_btn2:
            run_demo = st.button("Live Sample Report", use_container_width=True)

        if run_demo:
            demo_bundle = _get_sample_audit_bundle()
            st.session_state["active_audit"] = demo_bundle
            _record_session_history(demo_bundle)
            st.success("Loaded interactive Sample Security Report for demo-enterprise.io")

        if run_live:
            if not target_input.strip():
                st.error("Please enter a valid public domain (e.g., github.com) or click Live Sample Report.")
            elif _check_rate_limit():
                with st.spinner("Running SSRF-safe attack surface & Post-Quantum CBOM audit..."):
                    scan_res = scan_target_domain(target_input.strip())
                    if "error" in scan_res:
                        st.error(scan_res["error"])
                    else:
                        scan_res["scan_timestamp"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
                        cbom_res = generate_cbom_and_mosca(scan_res["domain"])
                        repairs = generate_verified_repairs(scan_res)
                        forecast = generate_90day_threat_forecast(scan_res, cbom_res)
                        bundle = {
                            "scan": scan_res,
                            "cbom": cbom_res,
                            "repairs": repairs,
                            "forecast": forecast,
                            "is_demo": False,
                        }
                        st.session_state["active_audit"] = bundle
                        _record_session_history(bundle)

        bundle = st.session_state.get("active_audit")
        if bundle:
            scan = bundle["scan"]
            cbom = bundle["cbom"]
            repairs = bundle["repairs"]
            forecast = bundle["forecast"]

            st.markdown("---")
            if bundle.get("is_demo"):
                st.info("Sample Security Report Mode: Viewing pre-audited enterprise baseline (demo-enterprise.io).")

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Target Domain", scan.get("domain", "N/A"))
            m2.metric("Posture Score", f"{scan.get('risk_score', 0)}/100")
            m3.metric("TLS Protocol", scan.get("tls_version", "Unknown"))
            m4.metric("Scan Date", scan.get("scan_timestamp", "Just now"))

            findings = scan.get("findings", [])
            sev_counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
            for f in findings:
                sev = f.get("severity", "Low").capitalize()
                if sev in sev_counts:
                    sev_counts[sev] += 1

            st.subheader("1. Severity Breakdown & Evidence")
            s1, s2, s3, s4 = st.columns(4)
            s1.metric("Critical", sev_counts["Critical"])
            s2.metric("High", sev_counts["High"])
            s3.metric("Medium", sev_counts["Medium"])
            s4.metric("Low", sev_counts["Low"])

            if not findings:
                st.success("Zero surface header or TLS weaknesses detected on this endpoint.")
            else:
                for idx, item in enumerate(findings):
                    sev = item.get("severity", "Low")
                    title = item.get("title", "Security Finding")
                    evidence = item.get("evidence", "Observed in public HTTP/TLS response.")
                    rec = item.get("recommendation", item.get("fix", "Apply hardened server header policy."))
                    with st.expander(f"[{sev.upper()}] {title}", expanded=(idx == 0)):
                        st.markdown(f"**Technical Evidence:** {evidence}")
                        st.markdown(f"**Recommended Fix:** {rec}")
                        fp_key = f"fp_{scan.get('domain')}_{idx}"
                        if st.button("Report False Positive", key=fp_key):
                            st.session_state["false_positives"].append(f"{scan.get('domain')}: {title}")
                            st.toast("Flagged as false positive for heuristic calibration. Thank you!")

            st.subheader("2. Post-Quantum Cryptography (CBOM) & Mosca's Theorem")
            c_left, c_right = st.columns(2)
            with c_left:
                st.markdown(f"- **Key Exchange:** {cbom.get('key_exchange', 'ECDHE')}")
                st.markdown(f"- **Signature Algorithm:** {cbom.get('signature_algo', 'RSA-2048')}")
                st.markdown(f"- **PQC Status:** **{cbom.get('pqc_status', 'Review Required')}**")
            with c_right:
                st.markdown(f"- **Mosca Assessment:** {cbom.get('mosca_verdict', 'Evaluate X+Y>Z')}")
                st.markdown(f"- **NIST Guidance:** {cbom.get('nist_recommendation', 'Adopt ML-KEM / ML-DSA')}")

            st.subheader("3. Human-Approved Server Repair Patches")
