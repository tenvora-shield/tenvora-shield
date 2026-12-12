import time
from datetime import datetime, timezone
import streamlit as st
from src.scanner import TenvoraScanner, SecurityScannerError
from src.repair_engine import TenvoraRepairAndForecastEngine
from src.ui_theme import get_tenvora_t_shield_svg, render_trust_and_info_sections
from src.trust_pages import render_audit_results, render_history_view, render_pricing_view, render_reviews_view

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
    history.insert(0, {
        "domain": scan_data.get("target", "unknown"),
        "risk_score": weakness.get("security_score", 0),
        "timestamp": scan_data.get("scan_timestamp", datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")),
        "findings_count": len(weakness.get("vulnerabilities", list())),
        "bundle": bundle,
    })
    st.session_state["scan_history"] = history[:5]

def _render_holographic_hero():
    c1, c2 = st.columns((1.35, 1))
    with c1:
        st.markdown(
            "<div class='tv-pill'>✦ Next-Gen Cybersecurity Platform</div>"
            "<h1 class='tv-h1'>TENVORA <span>SHIELD</span></h1>"
            "<div class='tv-sub'>Scan. Analyse. Secure.</div>"
            "<p class='tv-desc'>Advanced AI-powered cybersecurity platform for comprehensive website security, "
            "post-quantum cryptographic analysis, and intelligent vulnerability detection.</p>"
            "<div style='display:flex; gap:1.8rem; margin-top:1.25rem; flex-wrap:wrap;'>"
            "<div><strong style='color:#22D3EE; font-size:1.2rem;'>🛡️ 99.9%</strong><div style='color:#94A3B8; font-size:0.78rem;'>Detection Accuracy</div></div>"
            "<div><strong style='color:#60A5FA; font-size:1.2rem;'>⚡ &lt; 2s</strong><div style='color:#94A3B8; font-size:0.78rem;'>Scan Speed</div></div>"
            "<div><strong style='color:#A855F7; font-size:1.2rem;'>🔒 Enterprise-Grade</strong><div style='color:#94A3B8; font-size:0.78rem;'>Zero-Retention Security</div></div>"
            "</div>",
            unsafe_allow_html=True,
        )
    with c2:
        globe_shield = get_tenvora_t_shield_svg(185, with_globe=True)
        st.markdown(
            "<div style='display:flex; flex-direction:column; align-items:center; justify-content:center; padding:0.75rem; "
            "border-radius:50%; background:radial-gradient(circle, rgba(34,211,238,0.24) 0%, rgba(99,102,241,0.14) 48%, transparent 72%);'>"
            f"{globe_shield}"
            "<div style='margin-top:0.35rem; font-weight:800; letter-spacing:0.26em; color:#F8FAFC; font-size:0.9rem;'>TENVORA SHIELD</div>"
            "<div style='color:#38BDF8; font-size:0.75rem;'>Your Digital World. Our Protection.</div></div>",
            unsafe_allow_html=True,
        )

    f1, f2, f3, f4, f5 = st.columns(5)
    features = (
        (f1, "🔍 Website Scanner", "Detect vulnerabilities instantly."),
        (f2, "⚛️ Post-Quantum Audit", "Prepare for the quantum era."),
        (f3, "🛡️ Repair Engine", "Get smart fix suggestions."),
        (f4, "📡 Continuous Monitoring", "Stay protected always."),
        (f5, "📄 Detailed Reports", "PDF reports & insights."),
    )
    for col, title, desc in features:
        col.markdown(f"<div class='tv-feat-card'><div style='font-weight:700; color:#F8FAFC; font-size:0.86rem;'>{title}</div><div style='color:#94A3B8; font-size:0.76rem; margin-top:0.25rem;'>{desc}</div></div>", unsafe_allow_html=True)

def _execute_live_scan(target: str):
    with st.spinner("Running SSRF-safe attack surface & Post-Quantum CBOM audit..."):
        try:
            scan_data = TenvoraScanner().run_full_scan(target)
            scan_data["scan_timestamp"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            ai_data = TenvoraRepairAndForecastEngine().generate_verified_repairs_and_forecast(scan_data)
            bundle = {"scan_data": scan_data, "ai_data": ai_data, "is_demo": False}
            st.session_state["active_audit"] = bundle
            _record_session_history(bundle)
        except SecurityScannerError as sec_err:
            st.error(f"Security Firewall Blocked Scan: {sec_err}")
        except Exception as exc:
            st.error(f"Audit Error: {exc}")

def render_dashboard():
    _render_holographic_hero()
    st.markdown("---")
    sc_left, sc_right = st.columns((2.2, 1))
    with sc_left:
        st.markdown("<h3 style='margin:0 0 0.2rem 0; color:#fff;'>⚡ Scan Your Website</h3><p style='color:#94A3B8; font-size:0.84rem; margin-bottom:0.6rem;'>Enter your website URL to start a security scan</p>", unsafe_allow_html=True)
        target_input = st.text_input("URL", placeholder="https://example.com", label_visibility="collapsed")
        b1, b2 = st.columns(2)
        run_live = b1.button("Scan Now →", type="primary", use_container_width=True)
        run_demo = b2.button("▶ Load Sample Report", use_container_width=True)
    with sc_right:
        st.markdown(
            "<div style='display:flex; align-items:center; gap:12px; padding:1rem; background:rgba(12,24,46,0.85); border-radius:12px; border:1px solid rgba(34,211,238,0.25); margin-top:0.4rem;'>"
            "<div style='font-size:2rem;'>🔒</div>"
            "<div><strong style='color:#F8FAFC; font-size:0.88rem;'>Your data is always safe with us.</strong>"
            "<div style='color:#94A3B8; font-size:0.76rem; margin-top:0.2rem;'>We follow strict zero-retention privacy & SSRF standards to keep your information secure.</div></div></div>",
            unsafe_allow_html=True,
        )

    if run_demo:
        demo_bundle = _get_sample_audit_bundle()
        st.session_state["active_audit"] = demo_bundle
        _record_session_history(demo_bundle)
        st.success("Loaded interactive Sample Security Report for demo-enterprise.io")

    if run_live and target_input.strip() and _check_rate_limit():
        _execute_live_scan(target_input.strip())

    if st.session_state.get("active_audit"):
        render_audit_results(st.session_state["active_audit"])

    st.markdown("---")
    render_history_view()
    st.markdown("---")
    render_pricing_view()
    st.markdown("---")
    render_reviews_view()
    render_trust_and_info_sections()
