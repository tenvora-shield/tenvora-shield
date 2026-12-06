import time
from datetime import datetime, timezone
import streamlit as st
from src.scanner import TenvoraScanner, SecurityScannerError
from src.quantum_cbom import QuantumCBOMEngine
from src.repair_engine import TenvoraRepairAndForecastEngine
from src.pdf_generator import TenvoraPDFGenerator
from src.trust_pages import render_history_view, render_pricing_view, render_about_view

def _get_sample_audit_bundle() -> dict:
    scan_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    weaknesses = list((
        {"severity": "Critical", "title": "Missing Content-Security-Policy (CSP)", "evidence": "No CSP header in HTTP response.", "recommendation": "Add strict Content-Security-Policy header."},
        {"severity": "High", "title": "HSTS Not Enforced", "evidence": "Strict-Transport-Security header missing.", "recommendation": "Enable HSTS max-age=63072000; includeSubDomains."},
        {"severity": "Medium", "title": "Missing X-Frame-Options", "evidence": "No clickjacking header detected.", "recommendation": "Set X-Frame-Options: DENY."},
        {"severity": "Low", "title": "Server Version Exposed", "evidence": "Header exposed nginx/1.18.0.", "recommendation": "Set server_tokens off; in Nginx."},
    ))
    scan_data = {
        "domain": "demo-enterprise.io",
        "resolved_ip": "104.21.48.190",
        "status_code": 200,
        "tls_version": "TLSv1.3",
        "cipher_suite": "TLS_AES_256_GCM_SHA384",
        "risk_score": 68,
        "scan_timestamp": scan_time,
        "weaknesses": weaknesses,
    }
    cbom_engine = QuantumCBOMEngine()
    cbom_data = cbom_engine.generate_cbom("demo-enterprise.io", scan_data)
    cbom_data.update(cbom_engine.evaluate_moscas_theorem(5, 3, 6))
    repair_engine = TenvoraRepairAndForecastEngine()
    repair_bundle = repair_engine.generate_verified_repairs_and_forecast(scan_data, cbom_data)
    return {
        "scan": scan_data,
        "cbom": cbom_data,
        "repairs": repair_bundle.get("repairs", repair_bundle),
        "forecast": repair_bundle.get("forecast", list()),
        "is_demo": True,
    }

def _check_rate_limit(cooldown_seconds: int = 8) -> bool:
    now = time.time()
    last_scan = st.session_state.get("last_scan_ts", 0.0)
    if now - last_scan < cooldown_seconds:
        st.warning(f"Rate limit active: wait {int(cooldown_seconds - (now - last_scan)) + 1}s.")
        return False
    st.session_state["last_scan_ts"] = now
    return True

def _record_session_history(bundle: dict):
    history = st.session_state.setdefault("scan_history", list())
    scan = bundle.get("scan")
    findings = scan.get("weaknesses", scan.get("findings", list()))
    history.insert(0, {
        "domain": scan.get("domain", "unknown"),
        "risk_score": scan.get("risk_score", scan.get("security_score", 0)),
        "timestamp": scan.get("scan_timestamp", datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")),
        "findings_count": len(findings),
        "bundle": bundle,
    })
    st.session_state["scan_history"] = history[:5]

def _render_audit_tab():
    st.subheader("Live Domain Security & Post-Quantum Scanner")
    target_input = st.text_input("Enter Public Domain to Audit", placeholder="e.g., stripe.com or yourcompany.com")
    b1, b2 = st.columns(2)
    run_live = b1.button("Run Live Audit", type="primary", use_container_width=True)
    run_demo = b2.button("Load Live Sample Report", use_container_width=True)

    if run_demo:
        demo_bundle = _get_sample_audit_bundle()
        st.session_state["active_audit"] = demo_bundle
        _record_session_history(demo_bundle)
        st.success("Loaded interactive Sample Security Report for demo-enterprise.io")

    if run_live:
        if not target_input.strip():
            st.error("Enter a valid public domain or click Load Live Sample Report.")
        elif _check_rate_limit():
            with st.spinner("Running SSRF-safe attack surface & Post-Quantum CBOM audit..."):
                try:
                    scanner = TenvoraScanner()
                    scan_res = scanner.run_full_scan(target_input.strip())
                    scan_res["scan_timestamp"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
                    cbom_engine = QuantumCBOMEngine()
                    cbom_res = cbom_engine.generate_cbom(scan_res.get("domain", target_input.strip()), scan_res)
                    cbom_res.update(cbom_engine.evaluate_moscas_theorem(5, 3, 6))
                    repair_engine = TenvoraRepairAndForecastEngine()
                    repair_bundle = repair_engine.generate_verified_repairs_and_forecast(scan_res, cbom_res)
                    bundle = {
                        "scan": scan_res,
                        "cbom": cbom_res,
                        "repairs": repair_bundle.get("repairs", repair_bundle),
                        "forecast": repair_bundle.get("forecast", list()),
                        "is_demo": False,
                    }
                    st.session_state["active_audit"] = bundle
                    _record_session_history(bundle)
                except SecurityScannerError as sec_err:
                    st.error(f"Security Firewall Blocked Scan: {sec_err}")
                except Exception as exc:
                    st.error(f"Audit Error: {exc}")

    bundle = st.session_state.get("active_audit")
    if bundle:
        scan = bundle.get("scan")
        cbom = bundle.get("cbom")
        repairs = bundle.get("repairs")
        forecast = bundle.get("forecast")
        st.markdown("---")
        if bundle.get("is_demo"):
            st.info("Sample Security Report Mode: Pre-audited enterprise baseline (demo-enterprise.io).")

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Target Domain", scan.get("domain", "N/A"))
        m2.metric("Posture Score", f"{scan.get('risk_score', scan.get('security_score', 0))}/100")
        m3.metric("TLS Protocol", scan.get("tls_version", "TLSv1.3"))
        m4.metric("Scan Date", scan.get("scan_timestamp", "Just now"))

        findings = scan.get("weaknesses", scan.get("findings", list()))
        sev_counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
        for f in findings:
            sev = str(f.get("severity", "Low")).capitalize()
            if sev in sev_counts:
                sev_counts[sev] = sev_counts[sev] + 1

        st.subheader("1. Severity Breakdown & Evidence")
        s1, s2, s3, s4 = st.columns(4)
        s1.metric("Critical", sev_counts["Critical"])
        s2.metric("High", sev_counts["High"])
        s3.metric("Medium", sev_counts["Medium"])
        s4.metric("Low", sev_counts["Low"])

        for idx, item in enumerate(findings):
            sev = str(item.get("severity", "Low"))
            title = item.get("title", item.get("issue", "Security Finding"))
            evidence = item.get("evidence", item.get("detail", "Observed in public HTTP/TLS response."))
            rec = item.get("recommendation", item.get("fix", "Apply hardened server header policy."))
            with st.expander(f"({sev.upper()}) {title}", expanded=(idx == 0)):
                st.markdown(f"**Technical Evidence:** {evidence}")
                st.markdown(f"**Recommended Fix:** {rec}")
                if st.button("Report False Positive", key=f"fp_{scan.get('domain')}_{idx}"):
                    st.session_state.setdefault("false_positives", list()).append(f"{scan.get('domain')}: {title}")
                    st.toast("Flagged as false positive. Thank you!")

        st.subheader("2. Post-Quantum Cryptography (CBOM) & Mosca's Theorem")
        c_left, c_right = st.columns(2)
        c_left.markdown(f"- **Key Exchange:** {cbom.get('key_exchange', cbom.get('cipher_suite', 'ECDHE'))}\n- **PQC Status:** **{cbom.get('pqc_status', cbom.get('quantum_readiness', 'Review Required'))}**")
        c_right.markdown(f"- **Mosca Assessment:** {cbom.get('mosca_verdict', cbom.get('recommendation', 'Evaluate X+Y>Z'))}\n- **NIST Guidance:** {cbom.get('nist_recommendation', 'Adopt ML-KEM / ML-DSA')}")

        st.subheader("3. Human-Approved Server Repair Patches")
        if st.checkbox("I approve generating verified server configuration patches", value=True):
            stack_options = list(repairs.keys()) if isinstance(repairs, dict) and repairs else list(("Nginx", "Cloudflare", "Apache", "Vercel"))
            stack_choice = st.selectbox("Select Infrastructure Stack", stack_options)
            patch_text = repairs.get(stack_choice, "# No patch required") if isinstance(repairs, dict) else str(repairs)
            st.code(patch_text, language="nginx")

        st.subheader("4. 90-Day Forecast & Executive PDF Report")
        forecast_items = forecast if isinstance(forecast, list) else list((forecast,))
        for f_item in forecast_items:
            st.markdown(f"- {f_item}")

        pdf_bytes = TenvoraPDFGenerator().generate_report_bytes(scan, cbom, {"repairs": repairs, "forecast": forecast})
        st.download_button("Download Executive PDF Report (Zero-Retention)", data=pdf_bytes, file_name=f"TENVORA_SHIELD_{scan.get('domain', 'audit')}.pdf", mime="application/pdf", type="primary")

def render_dashboard():
    tab_names = list((
        "Attack Surface & PQC Audit",
        "Session Scan History",
        "24/7 Continuous Shield & Pricing",
        "How It Works, FAQ & Support",
    ))
    tab_audit, tab_history, tab_monitor, tab_about = st.tabs(tab_names)
    with tab_audit:
        _render_audit_tab()
    with tab_history:
        render_history_view()
    with tab_monitor:
        render_pricing_view()
    with tab_about:
        render_about_view()
