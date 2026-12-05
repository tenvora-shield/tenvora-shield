import streamlit as st


def apply_silicon_valley_theme():
    """Applies luxury Silicon Valley dark theme, fonts, and custom SVG logo."""
    st.markdown(
        """
<style>
@import url('https://googleapis.com');
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding-top: 1.5rem !important; padding-bottom: 3rem !important; max-width: 1140px !important;}
.stApp {background-color: #030712; background-image: radial-gradient(ellipse 80% 50% at 50% -20%, rgba(139, 92, 246, 0.22), transparent), radial-gradient(ellipse 60% 40% at 85% 10%, rgba(6, 182, 212, 0.15), transparent); font-family: 'Inter', sans-serif; color: #F8FAFC;}
.sv-navbar {display: flex; justify-content: space-between; align-items: center; padding: 0.9rem 1.4rem; background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(56, 189, 248, 0.25); border-radius: 14px; margin-bottom: 2.2rem;}
.sv-brand-wrap {display: flex; align-items: center; gap: 12px;}
.sv-brand-name {font-family: 'Space Grotesk', sans-serif; font-size: 1.6rem; font-weight: 800; letter-spacing: 1.5px; background: linear-gradient(135deg, #FFFFFF 0%, #38BDF8 55%, #A78BFA 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;}
.sv-pill {font-family: 'JetBrains Mono', monospace; font-size: 0.75rem; color: #22D3EE; background: rgba(6, 182, 212, 0.12); border: 1px solid rgba(34, 211, 238, 0.35); padding: 0.35rem 0.85rem; border-radius: 999px;}
.sv-hero {text-align: center; margin-bottom: 2rem;}
.sv-eyebrow {font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 2px; color: #A78BFA; margin-bottom: 0.7rem;}
.sv-h1 {font-family: 'Space Grotesk', sans-serif; font-size: 3.1rem; font-weight: 800; line-height: 1.15; color: #F8FAFC; margin-bottom: 0.9rem;}
.sv-gradient-text {background: linear-gradient(90deg, #06B6D4 0%, #8B5CF6 50%, #EC4899 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;}
.sv-tagline {font-size: 1.1rem; color: #94A3B8; max-width: 660px; margin: 0 auto 1.4rem auto; line-height: 1.6;}
.sv-caps {display: flex; justify-content: center; gap: 0.75rem; flex-wrap: wrap; margin-bottom: 1.5rem;}
.sv-cap-item {background: rgba(15, 23, 42, 0.8); border: 1px solid rgba(139, 92, 246, 0.32); color: #E2E8F0; padding: 0.4rem 0.95rem; border-radius: 10px; font-size: 0.85rem;}
div[data-baseweb="input"] > div, div[data-baseweb="select"] > div {background-color: #0B1120 !important; border: 1px solid rgba(56, 189, 248, 0.3) !important; border-radius: 10px !important; color: #F8FAFC !important;}
button[kind="primary"] {background: linear-gradient(135deg, #06B6D4 0%, #7C3AED 100%) !important; border: none !important; border-radius: 10px !important; font-weight: 600 !important; color: #FFFFFF !important; box-shadow: 0 4px 18px rgba(124, 58, 237, 0.35) !important;}
.sv-plan-card {background: linear-gradient(160deg, rgba(15, 23, 42, 0.9) 0%, rgba(9, 13, 26, 0.95) 100%); border: 1px solid rgba(139, 92, 246, 0.3); border-radius: 16px; padding: 1.6rem; height: 100%;}
.sv-plan-price {font-family: 'Space Grotesk', sans-serif; font-size: 1.9rem; font-weight: 800; color: #38BDF8; margin: 0.3rem 0 0.5rem 0;}
</style>
""",
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sv-navbar">'
        '<div class="sv-brand-wrap">'
        '<svg width="34" height="34" viewBox="0 0 36 36" fill="none" xmlns="http://w3.org">'
        '<defs><linearGradient id="shieldGrad" x1="0" y1="0" x2="36" y2="36" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#06B6D4"/><stop offset="100%" stop-color="#8B5CF6"/>'
        '</linearGradient></defs>'
        '<path d="M18 3L5 8.5V17.5C5 25.6 10.5 32.9 18 35C25.5 32.9 31 25.6 31 17.5V8.5L18 3Z" fill="url(#shieldGrad)" fill-opacity="0.2" stroke="url(#shieldGrad)" stroke-width="2.2"/>'
        '<path d="M13 18.5L16.5 22L23.5 14.5" stroke="#22D3EE" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
        '<span class="sv-brand-name">TENVORA SHIELD</span>'
        '</div>'
        '<div class="sv-pill">● ENGINE v1.0 • AES-256 &amp; PQC READY</div>'
        '</div>'
        '<div class="sv-hero">'
        '<div class="sv-eyebrow">AUTONOMOUS CYBERSECURITY &amp; QUANTUM DEFENSE</div>'
        '<div class="sv-h1">Secure Your Infrastructure Before <span class="sv-gradient-text">Threats Evolve.</span></div>'
        '<div class="sv-tagline">AI-driven vulnerability discovery, NIST post-quantum readiness auditing, verified server auto-remediation, and continuous 24/7 protection built for modern startups.</div>'
        '<div class="sv-caps">'
        '<span class="sv-cap-item">🔒 100% Encrypted &amp; Private</span>'
        '<span class="sv-cap-item">⚛️ Quantum Readiness Audit</span>'
        '<span class="sv-cap-item">🛠️ Verified Repair Engine</span>'
        '<span class="sv-cap-item">🔮 90-Day Threat Forecaster</span>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )


def render_pricing_footer():
    """Renders Dual-Market Monthly & Yearly Enterprise Plans, Legal Disclaimers, and Footer."""
    st.markdown("---")
    st.markdown("### 💎 Enterprise Plans (Global USD & Pakistan PKR)")
    p1, p2, p3 = st.columns(3)
    with p1:
        st.markdown(
            '<div class="sv-plan-card"><div style="color:#94A3B8; font-weight:600; font-size:0.85rem;">DEVELOPER &amp; LAUNCH</div>'
            '<div class="sv-plan-price">$0 <span style="font-size:0.95rem; color:#64748B;">/ PKR 0</span></div>'
            '<div style="color:#64748B; font-size:0.82rem; margin-bottom:0.8rem;">Forever Free • Instant Audits</div>'
            '<ul style="color:#94A3B8; font-size:0.88rem; line-height:1.7;">'
            '<li>On-Demand Weakness Finder</li><li>Quantum &amp; CBOM Readiness Audit</li>'
            '<li>Verified Server Fix Patches</li><li>Instant Executive PDF Download</li></ul></div>',
            unsafe_allow_html=True,
        )
    with p2:
        st.markdown(
            '<div class="sv-plan-card" style="border-color: rgba(6, 182, 212, 0.65);">'
            '<div style="color:#22D3EE; font-weight:600; font-size:0.85rem;">STARTUP PRO SHIELD ⭐</div>'
            '<div class="sv-plan-price">$29 <span style="font-size:0.88rem; color:#38BDF8;">/ mo (PKR 3,900)</span></div>'
            '<div style="color:#34D399; font-size:0.8rem; font-weight:600; margin-bottom:0.8rem;">Yearly: $290/yr or PKR 39,000/yr (2 Months Free)</div>'
            '<ul style="color:#94A3B8; font-size:0.88rem; line-height:1.7;">'
            '<li>24/7 Continuous Security Monitoring</li><li>Weekly Auto-Email Executive PDFs</li>'
            '<li>90-Day Predictive Threat Forecast</li><li>AES-256 Encrypted Private Vault</li></ul></div>',
            unsafe_allow_html=True,
        )
    with p3:
        st.markdown(
            '<div class="sv-plan-card" style="border-color: rgba(139, 92, 246, 0.5);">'
            '<div style="color:#A78BFA; font-weight:600; font-size:0.85rem;">AGENCY &amp; EXPORT PRO</div>'
            '<div class="sv-plan-price">$99 <span style="font-size:0.88rem; color:#A78BFA;">/ mo (PKR 12,000)</span></div>'
            '<div style="color:#34D399; font-size:0.8rem; font-weight:600; margin-bottom:0.8rem;">Yearly: $990/yr or PKR 120,000/yr (2 Months Free)</div>'
            '<ul style="color:#94A3B8; font-size:0.88rem; line-height:1.7;">'
            '<li>Protect Up to 5 Web Domains</li><li>Priority Post-Quantum Migration Audit</li>'
            '<li>Weekly Executive PDFs for All Sites</li><li>Dedicated Security Onboarding</li></ul></div>',
            unsafe_allow_html=True,
        )

    st.write("")
    with st.expander("⚖️ Terms of Service, Authorized Use & Zero-Retention Privacy Policy"):
        st.markdown(
            "**1. Authorized Defensive Use Only:** You confirm that you own the target domain or have explicit authorization to conduct non-intrusive security audits.\n\n"
            "**2. Zero-Retention Privacy Guarantee:** On-demand scans and PDF reports are generated in volatile RAM and never stored permanently. Subscriber records are AES-256 encrypted at rest.\n\n"
            "**3. Limitation of Liability:** Reports and configuration patches are for defensive hardening purposes. Test changes in staging before production deployment."
        )

    st.markdown(
        '<p style="text-align:center; color:#475569; font-size:0.85rem; margin-top:2rem;">© 2026 TENVORA Technologies Inc. • Autonomous AI &amp; Quantum Security</p>',
        unsafe_allow_html=True,
    )
