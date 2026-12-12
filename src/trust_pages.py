import os
import smtplib
from email.message import EmailMessage
import streamlit as st
from src.pdf_generator import TenvoraPDFGenerator
from src.vault_db import TenvoraEncryptedVault, VaultSecurityError
from src.ui_theme import render_trust_and_info_sections

def _send_admin_alert(subject: str, body: str):
    smtp_login = os.getenv("SMTP_LOGIN")
    smtp_password = os.getenv("SMTP_PASSWORD")
    sender = os.getenv("SENDER_EMAIL")
    if not smtp_login or not smtp_password or not sender:
        return
    try:
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = f"TENVORA SHIELD <{sender}>"
        msg["To"] = "t7259444@gmail.com"
        msg.set_content(body)
        with smtplib.SMTP("https://brevo.com", 587) as smtp:
            smtp.starttls()
            smtp.login(smtp_login, smtp_password)
            smtp.send_message(msg)
    except Exception:
        pass

def render_reviews_view():
    st.subheader("Client Feedback & Verified Experiences")
    session_reviews = st.session_state.setdefault("user_reviews", list())

    if not session_reviews:
        st.info("We value transparency and genuine trust. Run a live security audit above and be the first to share your honest experience with TENVORA SHIELD.")
    else:
        cols = st.columns(2)
        for idx, rev in enumerate(session_reviews[:4]):
            stars = "⭐" * int(rev.get("rating", 5))
            with cols[idx % 2]:
                st.info(f"**{rev['name']}** — *{rev['role']}*\n\n{stars}\n\n\"{rev['comment']}\"")

    with st.expander("✍️ Share Your Experience (Be the First Reviewer)", expanded=True):
        with st.form("review_form"):
            r_name = st.text_input("Your Full Name")
            r_role = st.text_input("Organization / Role (e.g., Founder, IT Lead, Exporter)")
            r_rating = st.slider("Your Rating", 1, 5, 5)
            r_comment = st.text_area("Your Honest Feedback")
            if st.form_submit_button("Submit Verified Feedback", type="primary"):
                if not r_name.strip() or not r_comment.strip():
                    st.error("Please enter your name and feedback before submitting.")
                else:
                    new_rev = {"name": r_name.strip(), "role": r_role.strip() or "Verified User", "rating": r_rating, "comment": r_comment.strip()}
                    st.session_state["user_reviews"].insert(0, new_rev)
                    _send_admin_alert(f"New Review ({r_rating}/5) from {new_rev['name']}", f"Role: {new_rev['role']}\nComment: {new_rev['comment']}")
                    st.success("Thank you for your valuable feedback! Your review has been recorded.")

def render_audit_results(bundle: dict):
    scan_data = bundle.get("scan_data", {})
    ai_data = bundle.get("ai_data", {})
    weakness = scan_data.get("weakness_finder", {})
    quantum = scan_data.get("quantum_readiness_audit", {})
    forecast = ai_data.get("ai_threat_forecast", {})
    repairs = ai_data.get("verified_repairs", list())

    st.markdown("---")
    if bundle.get("is_demo"):
        st.info("Sample Security Report Mode: Viewing pre-audited enterprise baseline (demo-enterprise.io).")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Target Website", scan_data.get("target", "N/A"))
    m2.metric("Security Posture Score", f"{weakness.get('security_score', 0)} / 100")
    m3.metric("TLS Protocol", quantum.get("tls_version", "N/A"))
    m4.metric("AI Risk Level", forecast.get("overall_risk_level", "N/A"))

    vulns = weakness.get("vulnerabilities", list())
    sev_counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    for v in vulns:
        sev = str(v.get("severity", "Low")).capitalize()
        if sev in sev_counts:
            sev_counts[sev] = sev_counts[sev] + 1

    st.subheader("1. Severity Breakdown & Detected Vulnerabilities")
    s1, s2, s3, s4 = st.columns(4)
    s1.metric("Critical", sev_counts["Critical"])
    s2.metric("High", sev_counts["High"])
    s3.metric("Medium", sev_counts["Medium"])
    s4.metric("Low", sev_counts["Low"])

    for idx, v in enumerate(vulns):
        sev = str(v.get("severity", "Low"))
        issue = v.get("issue", "Security Finding")
        rem = v.get("remediation", "Apply hardened server header policy.")
        with st.expander(f"({sev.upper()}) {issue}", expanded=(idx == 0)):
            st.markdown(f"**Recommended Action:** {rem}")
            if st.button("Report False Positive", key=f"fp_{scan_data.get('target')}_{idx}"):
                st.session_state.setdefault("false_positives", list()).append(f"{scan_data.get('target')}: {issue}")
                st.toast("Flagged as false positive. Thank you!")

    st.subheader("2. Quantum Readiness & CBOM Audit")
    st.markdown(f"- **Cipher Suite:** {quantum.get('cipher_suite', 'N/A')} ({quantum.get('key_bits', 0)}-bit)\n- **Quantum Status:** **{quantum.get('quantum_status', 'N/A')}**\n- **Remediation:** {quantum.get('quantum_remediation', 'N/A')}")

    st.subheader("3. AI Threat Forecaster (Next 30–90 Days)")
    for p in forecast.get("predicted_attacks", list()):
        st.markdown(f"- **{p.get('attack_type')}** ({p.get('likelihood_percentage')}% — {p.get('timeline')}): {p.get('impact_summary')}")

    st.subheader("4. Verified Repair Engine (Human-Approved Patches)")
    if st.checkbox("I approve generating verified server configuration patches", value=True):
        for r in repairs:
            st.markdown(f"**Fix for: {r.get('vulnerability')}** — {r.get('explanation', '')}")
            st.code(r.get("server_config_code", ""), language="nginx")

    st.subheader("5. Download Executive PDF Report")
    pdf_bytes = TenvoraPDFGenerator().generate_report_bytes(scan_data, ai_data)
    st.download_button("📄 Download Board-Ready Executive PDF Report (Zero-Retention)", data=pdf_bytes, file_name=f"TENVORA_SHIELD_{scan_data.get('target', 'audit')}.pdf", mime="application/pdf", type="primary")

def render_history_view():
    st.subheader("Session Scan History (Zero-Retention RAM)")
    history = st.session_state.get("scan_history", list())
    if not history:
        st.info("No scans run in this session yet. Run a scan or load the Sample Report above.")
    else:
        for i, entry in enumerate(history):
            c1, c2, c3, c4 = st.columns((2.5, 1.2, 2.5, 1.3))
            c1.markdown(f"**{entry['domain']}**")
            c2.markdown(f"Score: **{entry['risk_score']}/100**")
            c3.markdown(f"Findings: {entry['findings_count']} | {entry['timestamp']}")
            if c4.button("Open Report", key=f"open_hist_{i}"):
                st.session_state["active_audit"] = entry["bundle"]
                st.success(f"Loaded {entry['domain']}! Scroll up to view.")

def render_pricing_view():
    st.subheader("Simple, Transparent Global & Pakistan (PKR) Pricing")
    billing = st.radio("Billing Cycle:", ("Monthly Billing", "Yearly Billing (Save 20%)"), horizontal=True)
    is_yearly = "Yearly" in billing
    pro_price = "$279 / yr (Rs. 77,500)" if is_yearly else "$23 / mo (Rs. 6,400)"
    ent_price = "$949 / yr (Rs. 263,800)" if is_yearly else "$79 / mo (Rs. 22,000)"

    p1, p2, p3 = st.columns(3)
    p1.info("**Free Plan — $0 / Rs. 0**\n\n- Unlimited On-Demand Scans\n- Live Post-Quantum CBOM Check\n- Instant Executive PDF Report\n- Zero Data Retention")
    p2.success(f"**Pro Plan — {pro_price}**\n\n- **Includes 7-Day Free Trial (1 Week Free)**\n- Daily Safe Status + Weekly PDF\n- AES-256 Encrypted Vault\n- Priority PQC Guidance")
    p3.warning(f"**Enterprise & Exporters — {ent_price}**\n\n- **Includes 7-Day Free Trial (1 Week Free)**\n- **Up to 10 Domains & Subdomains**\n- Board Compliance Reports\n- Dedicated Security Desk & SLA")

    st.caption("No credit card required to start your 7-Day Free Trial. After your trial, pay securely via International Card Checkout or Local Bank / JazzCash.")
    st.markdown("---")
    st.subheader("Start Your 7-Day Free Trial — 24/7 Continuous Shield")
    with st.form("continuous_shield_form"):
        sub_domain = st.text_input("Domain to Monitor (e.g., yourcompany.com)")
        sub_email = st.text_input("Executive Alert Email")
        sub_server = st.selectbox("Infrastructure / Server Stack", ("Nginx", "Cloudflare", "Apache", "Vercel / AWS"))
        sub_plan = st.selectbox("Select Plan (7-Day Free Trial Included)", (f"Pro Plan — {pro_price}", f"Enterprise & Exporters (10 Domains) — {ent_price}"))
        sub_consent = st.checkbox("I authorize TENVORA SHIELD to monitor this domain for my 7-day free trial and encrypt my record in the AES-256 vault.")
        if st.form_submit_button("Start 7-Day Free Trial →", type="primary"):
            if not sub_domain.strip() or "@" not in sub_email or not sub_consent:
                st.error("Please enter a valid domain, email address, and confirm authorization.")
            else:
                try:
                    TenvoraEncryptedVault().register_client_24_7(sub_email.strip(), sub_domain.strip(), sub_server)
                    _send_admin_alert(f"New 7-Day Trial: {sub_domain.strip()}", f"Email: {sub_email}\nPlan: {sub_plan}")
                    st.success(f"7-Day Free Trial activated for {sub_domain.strip()}! Our team will send your onboarding confirmation to {sub_email.strip()}.")
                except VaultSecurityError as v_err:
                    st.error(f"Vault Security Error: {v_err}")
                except Exception as exc:
                    st.error(f"Subscription error: {exc}")

def render_about_view():
    render_reviews_view()
    render_trust_and_info_sections()
