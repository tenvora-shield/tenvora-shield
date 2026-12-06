import base64
import os
import streamlit as st


def get_logo_base64() -> str:
    """Loads custom tenvora_logo.png if present in root folder."""
    if os.path.exists("tenvora_logo.png"):
        try:
            with open("tenvora_logo.png", "rb") as f:
                return base64.b64encode(f.read()).decode()
        except Exception:
            return ""
    return ""


def inject_silicon_valley_theme():
    """Injects responsive Silicon Valley cybersecurity SaaS CSS."""
    css = "\n".join([
        "<style>",
        ":root { --bg-primary: #030712; --bg-card: rgba(15, 23, 42, 0.78); --accent-cyan: #06B6D4; --accent-purple: #8B5CF6; --text-main: #F8FAFC; --text-muted: #94A3B8; }",
        "html, body, [class*='css'] { font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; background-color: #030712; color: #F8FAFC; }",
        ".stApp { background: radial-gradient(circle at 15% 10%, rgba(6, 182, 212, 0.12), transparent 35%), radial-gradient(circle at 85% 15%, rgba(139, 92, 246, 0.12), transparent 35%), #030712; }",
        ".hero-container { padding: 1.5rem 1.75rem; border-radius: 16px; background: linear-gradient(135deg, rgba(15, 23, 42, 0.9), rgba(30, 41, 59, 0.7)); border: 1px solid rgba(6, 182, 212, 0.28); box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45); margin-bottom: 1.25rem; }",
        ".hero-title { font-size: clamp(1.55rem, 4vw, 2.4rem); font-weight: 800; letter-spacing: -0.03em; background: linear-gradient(90deg, #F8FAFC 0%, #22D3EE 55%, #A78BFA 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0; line-height: 1.2; }",
        ".hero-subtitle { color: #CBD5E1; font-size: clamp(0.88rem, 2.2vw, 1.05rem); margin-top: 0.45rem; line-height: 1.5; }",
        ".badge-pill { display: inline-block; padding: 0.28rem 0.75rem; border-radius: 999px; font-size: 0.75rem; font-weight: 600; background: rgba(6, 182, 212, 0.14); color: #22D3EE; border: 1px solid rgba(6, 182, 212, 0.35); margin-right: 0.4rem; margin-bottom: 0.4rem; }",
        ".glass-card { background: rgba(15, 23, 42, 0.78); border: 1px solid rgba(148, 163, 184, 0.16); border-radius: 14px; padding: 1.25rem; margin-bottom: 1rem; }",
        ".step-number { display: inline-flex; align-items: center; justify-content: center; width: 28px; height: 28px; border-radius: 50%; background: linear-gradient(135deg, #06B6D4, #8B5CF6); color: #fff; font-weight: 700; font-size: 0.85rem; margin-bottom: 0.5rem; }",
        "@media (max-width: 768px) {",
        "  .block-container { padding-left: 0.85rem !important; padding-right: 0.85rem !important; padding-top: 1.5rem !important; padding-bottom: 4.5rem !important; }",
        "  .hero-container { padding: 1.15rem 1rem; }",
        "  .stTabs [data-baseweb='tab-list'] { gap: 0.25rem; overflow-x: auto; flex-wrap: nowrap; padding-bottom: 4px; }",
        "  .stTabs [data-baseweb='tab'] { font-size: 0.8rem !important; padding: 0.4rem 0.65rem !important; white-space: nowrap; }",
        "  [data-testid='column'] { width: 100% !important; flex: 1 1 100% !important; min-width: 100% !important; margin-bottom: 0.75rem; }",
        "}",
        "</style>",
    ])
    st.markdown(css, unsafe_allow_html=True)


def render_hero_header():
    """Renders the main brand header with custom logo or default emblem."""
    logo_b64 = get_logo_base64()
    if logo_b64:
        logo_part = (
            "<img src='data:image/png;base64," + logo_b64 + "' "
            "style='width:52px; height:52px; border-radius:12px; border:1px solid rgba(6,182,212,0.45); "
            "box-shadow:0 0 18px rgba(6,182,212,0.35); margin-right:14px;' />"
        )
    else:
        logo_part = (
            "<div style='width:48px; height:48px; border-radius:12px; "
            "background:linear-gradient(135deg,#06B6D4,#8B5CF6); display:flex; align-items:center; "
            "justify-content:center; margin-right:14px; font-size:1.5rem; "
            "box-shadow:0 0 18px rgba(6,182,212,0.35);'>🛡️</div>"
        )

    header_html = (
        "<div class='hero-container'>"
        "<div style='display:flex; align-items:center; flex-wrap:wrap;'>"
        + logo_part +
        "<div>"
        "<span class='badge-pill'>ZERO-RETENTION ARCHITECTURE</span>"
        "<span class='badge-pill'>NIST PQC & MOSCA READY</span>"
        "<h1 class='hero-title'>TENVORA SHIELD</h1>"
        "</div></div>"
        "<p class='hero-subtitle'>Autonomous AI Attack Surface Auditing, Post-Quantum Cryptographic Bill of Materials (CBOM), "
        "and 24/7 Continuous Defense for Startups & Global Enterprises.</p>"
        "</div>"
    )
    st.markdown(header_html, unsafe_allow_html=True)


def render_trust_and_info_sections():
    """Renders How It Works, Security Methodology, FAQ, and About/Contact sections."""
    st.markdown("---")
    st.subheader("How TENVORA SHIELD Works")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("**1. Non-Intrusive Surface Scan**\n\nEnter any public domain or load our instant sample report. Our SSRF-hardened engine inspects public HTTP headers, TLS ciphers, and X.509 certificates without touching private servers.")
    with c2:
        st.info("**2. Quantum Risk & Threat Modeling**\n\nOur CBOM engine applies Mosca's Theorem (X + Y > Z) to measure quantum decryption timelines and forecasts 90-day attack surface exposure.")
    with c3:
        st.info("**3. Human-Approved Patches & PDF**\n\nDownload a board-ready Executive PDF compiled in RAM and copy verified configuration fixes for Nginx, Apache, Cloudflare, AWS, or Vercel with full manual approval.")

    st.subheader("Security Methodology & Zero-Retention Guarantee")
    st.markdown(
        "- **Strict Non-Intrusive Auditing:** Passive, read-only TLS handshakes and HTTP header checks only. No brute-force or payload injection is ever executed.\n"
        "- **SSRF Firewall Protection:** Internal IPs (`127.0.0.1`, `10.x.x.x`, `192.168.x.x`, cloud metadata endpoints) are blocked at the DNS resolution layer.\n"
        "- **Zero-Retention Memory Processing:** Scan findings and Executive PDF reports are generated in volatile RAM and discarded when your session ends.\n"
        "- **Human-in-the-Loop Repairs:** Every configuration patch requires explicit engineer review and manual deployment."
    )

    st.subheader("Frequently Asked Questions (FAQ)")
    with st.expander("Does TENVORA SHIELD store my scan data or source code?"):
        st.write("No. All vulnerability scans and Executive PDF reports run in volatile memory (RAM) with zero disk retention. Only users who explicitly subscribe to 24/7 Continuous Monitoring have their domain and email stored inside our AES-256 encrypted vault.")
    with st.expander("Will running a scan slow down or harm my website?"):
        st.write("Never. TENVORA SHIELD sends lightweight, read-only HTTP HEAD/GET and TLS handshake requests identical to a standard web browser visit.")
    with st.expander("What is Post-Quantum Readiness (CBOM & Mosca's Theorem)?"):
        st.write("Attackers can harvest encrypted traffic today and decrypt it once quantum computers mature ('Harvest Now, Decrypt Later'). Our CBOM engine checks whether your TLS certificates and key exchange algorithms meet NIST post-quantum standards.")
    with st.expander("How can I recover or cancel my 24/7 monitoring subscription?"):
        st.write("Because we do not store plaintext passwords, subscriber recovery and unsubscription are handled via verified email token requests to our support desk.")

    st.subheader("About TENVORA & Support")
    st.success(
        "**TENVORA SHIELD** is an independent AI & Post-Quantum Cybersecurity research and SaaS initiative "
        "built to make enterprise-grade cryptographic auditing accessible to startups, software houses, and global export businesses.\n\n"
        "- **Security & Support Desk:** t7259444@gmail.com\n"
        "- **HQ:** Sialkot, Pakistan\n"
        "- **Scope:** Authorized public-surface auditing only."
    )


def render_legal_disclaimer():
    """Renders footer legal notice."""
    st.caption(
        "Legal & Ethical Notice: Only scan domains you own or have explicit authorization to audit. "
        "TENVORA SHIELD performs non-intrusive public posture analysis and provides advisory configuration patches."
    )
