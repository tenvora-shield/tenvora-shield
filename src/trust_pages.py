import streamlit as st
from src.vault_db import TenvoraEncryptedVault, VaultSecurityError
from src.ui_theme import render_trust_and_info_sections

def render_history_view():
    st.subheader("Session Scan History (Zero-Retention RAM)")
    st.caption("For your privacy, scan history stays only in active browser RAM and is wiped when you close the tab.")
    history = st.session_state.get("scan_history", list())
    if not history:
        st.info("No scans run in this session yet. Go to the first tab and click Load Live Sample Report or Run Live Audit.")
    else:
        for i, entry in enumerate(history):
            c1, c2, c3, c4 = st.columns((2.5, 1.2, 2.5, 1.3))
            c1.markdown(f"**{entry['domain']}**")
            c2.markdown(f"Score: **{entry['risk_score']}/100**")
            c3.markdown(f"Findings: {entry['findings_count']} | {entry['timestamp']}")
            if c4.button("Open Report", key=f"open_hist_{i}"):
                st.session_state["active_audit"] = entry["bundle"]
                st.success(f"Loaded {entry['domain']}! Switch to the first tab to view.")

def render_pricing_view():
    st.subheader("24/7 Continuous Shield & Transparent Plans")
    billing = st.radio(
        "Select Billing Cycle:",
        ("Monthly Billing", "Yearly Billing (Save 20%)"),
        horizontal=True,
    )
    is_yearly = "Yearly" in billing
    pro_price = "$279 / yr ($23/mo)" if is_yearly else "$29 / mo"
    ent_price = "$949 / yr ($79/mo)" if is_yearly else "$99 / mo"

    p1, p2, p3 = st.columns(3)
    with p1:
        st.info("**Starter Audit — $0 / Free**\n\n- Unlimited On-Demand Scans\n- Live Post-Quantum CBOM\n- Instant Executive PDF\n- Zero Data Retention")
    with p2:
        st.success(f"**Continuous Shield Pro — {pro_price}**\n\n- Automated Weekly Audits\n- Direct Executive PDF Emails\n- AES-256 Encrypted Vault\n- PQC Migration Roadmap")
    with p3:
        st.warning(f"**Enterprise & Exporters — {ent_price}**\n\n- Up to 10 Domains & Subdomains\n- Board Compliance Reports\n- Dedicated Security Desk\n- Priority SLA Support")

    st.markdown("---")
    st.subheader("Activate 24/7 Continuous Monitoring")
    with st.form("continuous_shield_form"):
        sub_domain = st.text_input("Domain to Monitor (e.g., yourcompany.com)")
        sub_email = st.text_input("Executive Alert Email")
        sub_plan = st.selectbox("Selected Plan", (f"Pro ({pro_price})", f"Enterprise ({ent_price})"))
        sub_consent = st.checkbox("I authorize TENVORA SHIELD to monitor this domain and encrypt my contact record in the AES-256 vault.")
        submitted = st.form_submit_button("Activate Continuous Shield", type="primary")
        if submitted:
            if not sub_domain.strip() or "@" not in sub_email or not sub_consent:
                st.error("Please enter a valid domain, email address, and confirm authorization.")
            else:
                try:
                    vault = TenvoraEncryptedVault()
                    vault.register_client_24_7(sub_domain.strip(), sub_email.strip())
                    st.success(f"24/7 Continuous Shield ({sub_plan}) activated for {sub_domain.strip()}! Encrypted with AES-256.")
                except VaultSecurityError as v_err:
                    st.error(f"Vault Security Error: {v_err}")
                except Exception as exc:
                    st.error(f"Subscription error: {exc}")

def render_about_view():
    render_trust_and_info_sections()
