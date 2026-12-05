import time
import streamlit as st
from src.pdf_generator import TenvoraPDFGenerator
from src.quantum_cbom import QuantumCBOMEngine
from src.repair_engine import RepairEngineError, TenvoraRepairAndForecastEngine
from src.scanner import SecurityScannerError, TenvoraScanner
from src.vault_db import TenvoraEncryptedVault, VaultSecurityError


def _check_rate_limit(
    bucket_key: str = "scan_timestamps",
    max_requests: int = 5,
    window_seconds: int = 60,
) -> bool:
    """Blocks automated bot flooding by limiting actions per minute per session."""
    now = time.time()
    if bucket_key not in st.session_state:
        st.session_state[bucket_key] = []

    st.session_state[bucket_key] = [
        t for t in st.session_state[bucket_key] if now - t < window_seconds
    ]

    if len(st.session_state[bucket_key]) >= max_requests:
        return False

    st.session_state[bucket_key].append(now)
    return True


def render_instant_audit_tab():
    """Renders the Instant Security, Quantum Readiness, CBOM & Mosca Audit tab."""
    c1, c2, c3 = st.columns([3.2, 1.5, 1.3])
    with c1:
        target_url = st.text_input(
            "Target Website Domain",
            placeholder="Enter domain (e.g., github.com or yourstartup.com)",
            key="instant_url",
        )
    with c2:
        server_type = st.selectbox(
            "Infrastructure Stack",
            ["Nginx", "Apache", "Cloudflare", "AWS CloudFront", "Vercel / Next.js"],
        )
    with c3:
        st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
        run_btn = st.button("🚀 Launch Audit", use_container_width=True, type="primary")

    with st.expander("⚛️ Configure Mosca's Theorem Parameters (Quantum Attack-Time Estimator)"):
        mc1, mc2 = st.columns(2)
        with mc1:
            shelf_life_x = st.slider("X: Data Confidentiality Shelf-Life (Years)", 1, 20, 7)
        with mc2:
            migration_time_y = st.slider("Y: Post-Quantum Migration Time (Years)", 1, 10, 2)

    if not run_btn:
        return

    if not target_url.strip():
        st.warning("Please enter a valid website URL first.")
        return

    if not _check_rate_limit("scan_timestamps", max_requests=5, window_seconds=60):
        st.error("🛡️ Security Shield: Too many scan requests. Please wait 60 seconds before scanning again.")
        return

    try:
        with st.spinner("🔍 Scanning attack surface & Post-Quantum TLS ciphers..."):
            scan_data = TenvoraScanner().run_full_scan(target_url.strip())

        with st.spinner("📜 Building Cryptographic Bill of Materials (CBOM) & Mosca Risk..."):
            hostname = scan_data["target"].replace("https://", "").replace("http://", "").split("/")[0]
            cbom_engine = QuantumCBOMEngine()
            cbom_data = cbom_engine.generate_cbom(hostname)
            mosca_data = cbom_engine.evaluate_moscas_theorem(
                data_shelf_life_x=shelf_life_x,
                migration_time_y=migration_time_y,
                pqc_ready=cbom_data.get("pqc_ready", False),
            )

        with st.spinner("🤖 Generating verified server patches & 90-day threat forecast..."):
            ai_data = TenvoraRepairAndForecastEngine().generate_verified_repairs_and_forecast(
                scan_data, server_type=server_type
            )

        with st.spinner("📄 Compiling Executive PDF Report..."):
            pdf_bytes = TenvoraPDFGenerator().generate_report_bytes(scan_data, ai_data)

        weakness = scan_data["weakness_finder"]
        quantum = scan_data["quantum_readiness_audit"]
        forecast = ai_data["ai_threat_forecast"]
        score = weakness["security_score"]

        st.success(f"Audit Complete for **{scan_data['target']}**")
        st.progress(score / 100)

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Security Score", f"{score} / 100")
        m2.metric("90-Day Risk", forecast.get("overall_risk_level", "N/A"))
        m3.metric("TLS Protocol", quantum.get("tls_version", "N/A"))
        m4.metric("Mosca Urgency", mosca_data.get("urgency", "N/A"))

        clean_name = scan_data["target"].replace("https://", "").replace("http://", "").replace("/", "_")
        st.download_button(
            label="📥 Download Executive PDF Report",
            data=pdf_bytes,
            file_name=f"TENVORA_SHIELD_Audit_{clean_name}.pdf",
            mime="application/pdf",
            type="primary",
        )

        st.markdown("---")
        t1, t2, t3, t4, t5 = st.tabs([
            "🔓 Weakness Finder",
            "⚛️ Quantum Readiness",
            "📜 CBOM & Mosca Estimator",
            "🛠️ Verified Repair Engine",
            "🔮 AI Threat Forecaster",
        ])

        with t1:
            vulns = weakness.get("vulnerabilities", [])
            if not vulns:
                st.success("No critical HTTP security header weaknesses detected!")
            for v in vulns:
                with st.expander(f"[{v['severity']} Risk] {v['issue']}", expanded=True):
                    st.write(f"**Recommended Action:** {v['remediation']}")

        with t2:
            st.info(f"**Quantum Status:** {quantum.get('quantum_status')}")
            st.write(f"**Cipher Suite:** `{quantum.get('cipher_suite')}` ({quantum.get('key_bits')}-bit)")
            st.write(f"**Migration Guidance:** {quantum.get('quantum_remediation')}")

        with t3:
            st.subheader("📜 Cryptographic Bill of Materials (CBOM) & Mosca's Theorem")
            st.warning(f"**Mosca Formula ({mosca_data['formula']}):** {mosca_data['status']}\n\n{mosca_data['verdict']}")
            assets = cbom_data.get("assets", [])
            if assets:
                st.markdown(f"**Standard:** `{cbom_data.get('cbom_standard')}`")
                st.table(assets)
            else:
                st.info("Could not extract detailed X.509 cryptographic assets for this target.")

        with t4:
            repairs = ai_data.get("verified_repairs", [])
            if not repairs:
                st.success("Your server headers are properly hardened.")
            for r in repairs:
                st.markdown(f"#### Fix for: {r['vulnerability']}")
                st.caption(r["explanation"])
                st.code(r["server_config_code"], language="nginx")

        with t5:
            predictions = forecast.get("predicted_attacks", [])
            if not predictions:
                st.success("Low probability of automated attacks in the next 90 days.")
            for p in predictions:
                st.warning(f"**{p['attack_type']}** — {p['likelihood_percentage']}% Likelihood ({p['timeline']})\n\n{p['impact_summary']}")

    except (SecurityScannerError, RepairEngineError) as e:
        st.error(f"Security Audit Error: {e}")
    except Exception as e:
        st.error(f"Unexpected Error: {e}")


def render_24_7_monitoring_tab():
    """Renders the 24/7 Continuous Protection & Weekly Auto-PDF registration form."""
    st.subheader("🔄 Autonomous 24/7 Protection & Weekly Executive PDF")
    st.caption("Connect your domain once. TENVORA SHIELD monitors your security posture continuously and emails an Executive PDF Report every 7 days.")

    with st.form("register_24_7_form"):
        col_a, col_b, col_c = st.columns([2, 2, 1.5])
        with col_a:
            client_url = st.text_input("Website Domain", placeholder="e.g., mystartup.com")
        with col_b:
            client_email = st.text_input("Owner Email Address", placeholder="founder@mystartup.com")
        with col_c:
            mon_server = st.selectbox(
                "Infrastructure Stack",
                ["Nginx", "Apache", "Cloudflare", "AWS CloudFront", "Vercel / Next.js"],
                key="mon_server",
            )

        consent = st.checkbox("I confirm I own or have explicit authorization to monitor this domain.")
        submit_24_7 = st.form_submit_button("🛡️ Activate 24/7 Shield", type="primary")

    if submit_24_7:
        if not consent:
            st.warning("Please confirm domain ownership authorization first.")
            return
        if not client_url.strip() or not client_email.strip():
            st.warning("Please enter both your website domain and email address.")
            return
        if not _check_rate_limit("enroll_timestamps", max_requests=3, window_seconds=60):
            st.error("🛡️ Security Shield: Too many enrollment attempts. Please wait 60 seconds.")
            return

        try:
            clean_url, _ = TenvoraScanner()._validate_and_resolve_url(client_url.strip())
            msg = TenvoraEncryptedVault().register_client_24_7(client_email, clean_url, mon_server)
            st.success(f"✅ **24/7 Shield Activated for `{clean_url}`!**\n\n• {msg}\n• Next **Executive PDF Report** scheduled in 7 days.")
        except (SecurityScannerError, VaultSecurityError) as e:
            st.error(f"Security Validation Blocked: {e}")
        except Exception as e:
            st.error(f"Enrollment Error: {e}")
