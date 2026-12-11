import time
from datetime import datetime, timezone
import streamlit as st
from src.scanner import TenvoraScanner, SecurityScannerError
from src.repair_engine import TenvoraRepairAndForecastEngine
from src.ui_theme import get_tenvora_t_shield_svg
from src.trust_pages import render_audit_results, render_history_view, render_pricing_view, render_about_view

def _get_sample_audit_bundle() -> dict:
    scan_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    vulns = list((
        {"severity": "Critical", "issue": "Missing Content-Security-Policy (CSP) Header", "remediation": "Deploy strict CSP header to block XSS."},
        {"severity": "High", "issue": "Strict-Transport-Security (HSTS) Not Enforced", "remediation": "Enable HSTS max-age=63072000; includeSubDomains."},
        {"severity": "Medium", "issue": "Missing X-Frame-Options Clickjacking Defense", "remediation": "Set X-Frame-Options: DENY."},
        {"severity": "Low", "issue": "Server Version Banner Disclosure (nginx/1.18.0)", "remediation": "Add server_tokens off; in Nginx."},
    ))
    scan_data = {
        "target": "demo-enterprise.io",
        "scan_timestamp": scan_time,
        "weakness_finder": {"security_score": 68, "vulnerabilities": vulns},
        "quantum_readiness_audit": {"tls_version": "TLSv1.3", "cipher_suite": "TLS_AES_256_GCM_SHA384", "key_bits": 2048, "quantum_status": "QUANTUM VULNERABLE (RSA-2048)", "quantum_remediation": "Migrate to hybrid X25519MLKEM768."},
    }
    ai_data = {
        "verification_status": "VERIFIED SAFE",
        "ai_threat_forecast": {"overall_risk_level": "HIGH", "predicted_attacks": list(({"attack_type": "Cross-Site Scripting (XSS)", "likelihood_percentage": 84, "timeline": "Next 30 Days", "impact_summary": "Unrestricted inline scripts can hijack sessions."},))},
        "verified_repairs": list(({"vulnerability": "Missing CSP & HSTS", "explanation": "Enforces HTTPS and browser script safety.", "server_config_code": "add_header Strict-Transport-Security 'max-age=63072000' always;"},)),
    }
    return {"scan_data": scan_data, "ai_data": ai_data, "is_demo": True}

def _check_rate_limit(cooldown_seconds: int = 8) -> bool:
    now = time.time()
    last_scan = st.session_state.get("last_scan_ts", 0.0)
    if now - last_scan < cooldown_seconds:
        st.warning(f"Rate limit active: please wait {int(cooldown_seconds - (now - last_scan)) + 1}s.")
        return False
    st.session_state["last_scan_ts"] = now
    return True

def _record_session_history(bundle: dict):
    history = st.session_state.setdefault("scan_history", list())
    scan_data = bundle.get("scan_data", {})
    weakness = scan_data.get("weakness_finder", {})
    history.insert(0, {"domain": scan_data.get("target", "unknown"), "risk_score": weakness.get("security_score", 0), "timestamp": scan_data.get("scan_timestamp", "Just now"), "findings_count": len(weakness.get("vulnerabilities", list())), "bundle": bundle})
    st.session_state["scan_history"] = history[:5]

def _render_audit_tab():
    c1, c2 = st.columns((1.4, 1))
    c1.markdown("<div class='tv-pill'>✦ Next-Gen Cybersecurity Platform</div><h1 class='tv-h1'>TENVORA <span>SHIELD</span></h1><div class='tv-sub'>Scan. Analyse. Secure.</div><p class='tv-desc'>AI-powered website security, post-quantum cryptographic analysis, and vulnerability detection.</p>", unsafe_allow_html=True)
    c2.markdown(f"<div style='text-align:center; padding:1rem;'>{get_tenvora_t_shield_svg(135)}<div style='font-weight:700; letter-spacing:0.2em; color:#E2E8F0; font-size:0.85rem; margin-top:0.4rem;'>TENVORA SHIELD</div></div>", unsafe_allow_html=True)

    st.subheader("⚡ Scan Your Website")
    target_input = st.text_input("Enter website URL", placeholder="https://example.com or github.com", label_visibility="collapsed")
    b1, b2 = st.columns(2)
    run_live = b1.button("Scan Now →", type="primary", use_container_width=True)
    run_demo = b2.button("▶ Load Live Sample Report", use_container_width=True)

    if run_demo:
        demo_bundle = _get_sample_audit_bundle()
        st.session_state["active_audit"] = demo_bundle
        _record_session_history(demo_bundle)
        st.success("Loaded Sample Security Report for demo-enterprise.io")

    if run_live and target_input.strip() and _check_rate_limit():
        with st.spinner("Running SSRF-safe attack surface & Post-Quantum CBOM audit..."):
            try:
                scan_data = TenvoraScanner().run_full_scan(target_input.strip())
                scan_data["scan_timestamp"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
                ai_data = TenvoraRepairAndForecastEngine().generate_verified_repairs_and_forecast(scan_data)
                bundle = {"scan_data": scan_data, "ai_data": ai_data, "is_demo": False}
                st.session_state["active_audit"] = bundle
                _record_session_history(bundle)
            except Exception as exc:
                st.error(f"Audit Error: {exc}")

    if st.session_state.get("active_audit"):
        render_audit_results(st.session_state["active_audit"])

def render_dashboard():
    t1, t2, t3, t4 = st.tabs(list(("🏠 Scanner & Home", "📜 Session History", "💎 Pricing & 24/7 Shield", "🛡️ Trust, FAQ & Support")))
    with t1:
        _render_audit_tab()
    with t2:
        render_history_view()
    with t3:
        render_pricing_view()
    with t4:
        render_about_view()
