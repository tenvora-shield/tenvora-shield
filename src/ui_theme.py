import streamlit as st

def get_tenvora_t_shield_svg(size: int = 44) -> str:
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" fill="none" xmlns="http://w3.org">'
        '<defs><linearGradient id="tvGrad" x1="0%" y1="0%" x2="100%" y2="100%">'
        '<stop offset="0%" stop-color="#22D3EE"/><stop offset="55%" stop-color="#3B82F6"/><stop offset="100%" stop-color="#A855F7"/>'
        '</linearGradient></defs>'
        '<path d="M50 6L88 22V50C88 73 71 89 50 96C29 89 12 73 12 50V22L50 6Z" fill="#071324" stroke="url(#tvGrad)" stroke-width="5"/>'
        '<path d="M31 32H69L64 41H54.5V73L50 78L45.5 73V41H36L31 32Z" fill="url(#tvGrad)"/>'
        '</svg>'
    )

def inject_silicon_valley_theme():
    css = "\n".join([
        "<style>",
        "@import url('https://googleapis.com');",
        "#MainMenu, footer, header[data-testid='stHeader'] { visibility: hidden !important; height: 0 !important; }",
        ".viewerBadge_container__1QSob, .styles_viewerBadge__CvC9N { display: none !important; }",
        "html, body, [class*='css'] { font-family: 'Inter', sans-serif; background-color: #020611; color: #F8FAFC; }",
        ".stApp { background: radial-gradient(circle at 78% 18%, rgba(34, 211, 238, 0.16), transparent 42%), radial-gradient(circle at 18% 12%, rgba(168, 85, 247, 0.15), transparent 40%), #020611; }",
        ".block-container { padding-top: 1.25rem !important; padding-bottom: 3rem !important; max-width: 1180px !important; }",
        ".tv-nav { display:flex; justify-content:space-between; align-items:center; padding:0.75rem 1.2rem; background:rgba(8,18,34,0.88); border:1px solid rgba(34,211,238,0.24); border-radius:14px; margin-bottom:1.25rem; flex-wrap:wrap; gap:0.5rem; }",
        ".tv-pill { display:inline-block; padding:0.28rem 0.85rem; border-radius:999px; font-size:0.76rem; font-weight:600; color:#67E8F9; background:rgba(6,182,212,0.12); border:1px solid rgba(34,211,238,0.35); margin-bottom:0.65rem; }",
        ".tv-h1 { font-size:clamp(1.9rem, 4.4vw, 3.1rem); font-weight:800; line-height:1.1; margin:0; letter-spacing:-0.03em; color:#FFFFFF; }",
        ".tv-h1 span { background:linear-gradient(90deg, #22D3EE 0%, #60A5FA 50%, #A855F7 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }",
        ".tv-sub { font-size:clamp(1.1rem, 2.4vw, 1.65rem); font-weight:700; color:#E2E8F0; margin:0.25rem 0 0.75rem 0; }",
        ".tv-desc { color:#94A3B8; font-size:0.95rem; line-height:1.6; max-width:540px; }",
        ".tv-feat-card { background:rgba(10,20,38,0.86); border:1px solid rgba(56,189,248,0.22); border-radius:14px; padding:1rem; height:100%; }",
        ".tv-scan-box { background:rgba(8,18,34,0.9); border:1px solid rgba(34,211,238,0.3); border-radius:16px; padding:1.25rem; margin:1.25rem 0; box-shadow:0 0 25px rgba(6,182,212,0.12); }",
        ".tv-price-card { background:rgba(9,19,36,0.9); border:1px solid rgba(56,189,248,0.22); border-radius:16px; padding:1.35rem; height:100%; }",
        ".tv-price-pro { background:linear-gradient(180deg, rgba(14,34,62,0.96), rgba(10,20,38,0.96)); border:2px solid #22D3EE; box-shadow:0 0 28px rgba(34,211,238,0.24); border-radius:16px; padding:1.35rem; height:100%; }",
        "div.stButton > button[kind='primary'] { background:linear-gradient(90deg, #22D3EE 0%, #6366F1 55%, #A855F7 100%) !important; color:#020611 !important; font-weight:700 !important; border:none !important; border-radius:999px !important; padding:0.55rem 1.4rem !important; box-shadow:0 0 18px rgba(34,211,238,0.35) !important; }",
        "div.stButton > button[kind='secondary'] { background:rgba(15,23,42,0.88) !important; color:#E2E8F0 !important; border:1px solid rgba(148,163,184,0.32) !important; border-radius:999px !important; }",
        ".stTabs [data-baseweb='tab-list'] { gap:0.35rem; overflow-x:auto; flex-wrap:nowrap; background:rgba(8,18,34,0.75); padding:0.35rem; border-radius:12px; border:1px solid rgba(56,189,248,0.18); }",
        ".stTabs [data-baseweb='tab'] { font-size:0.84rem !important; font-weight:600 !important; white-space:nowrap; border-radius:8px !important; }",
        "@media (max-width: 768px) { .block-container { padding:0.75rem 0.65rem 3.5rem 0.65rem !important; } [data-testid='column'] { width:100% !important; flex:1 1 100% !important; min-width:100% !important; margin-bottom:0.7rem; } }",
        "</style>",
    ])
    st.markdown(css, unsafe_allow_html=True)

def render_hero_header():
    svg_logo = get_tenvora_t_shield_svg(40)
    nav_html = (
        "<div class='tv-nav'>"
        f"<div style='display:flex; align-items:center; gap:10px;'>{svg_logo}"
        "<div><div style='font-weight:800; font-size:1.1rem; letter-spacing:0.06em; color:#fff;'>TENVORA</div>"
        "<div style='font-size:0.65rem; letter-spacing:0.25em; color:#38BDF8;'>SHIELD</div></div></div>"
        "<div style='display:flex; align-items:center; gap:8px;'><span style='width:8px; height:8px; border-radius:50%; background:#10B981; display:inline-block;'></span>"
        "<span style='color:#34D399; font-size:0.78rem; font-weight:600;'>All Systems Operational</span></div>"
        "</div>"
    )
    st.markdown(nav_html, unsafe_allow_html=True)

def render_trust_and_info_sections():
    st.markdown("---")
    st.subheader("Trust, Privacy Policy & Technical Architecture")
    t1, t2 = st.columns(2)
    with t1:
        st.info("**Zero-Retention Privacy Guarantee**\n\n- Scans execute strictly in volatile memory (RAM).\n- Zero customer source code or logs stored on disk.\n- SSRF firewall blocks all private/internal IP ranges.")
    with t2:
        st.success("**Post-Quantum & Cryptographic Standards**\n\n- Live X.509 & TLS 1.2/1.3 CBOM inspection.\n- Mosca's Theorem (X + Y > Z) quantum timeline.\n- NIST FIPS 203/204 (ML-KEM / ML-DSA) guidance.")

    with st.expander("Terms of Authorized Use & Legal Disclaimer"):
        st.write("Only scan public domains you own or have explicit authorization to audit. TENVORA SHIELD performs non-intrusive passive posture checks and provides human-approved advisory patches.")
    with st.expander("How Human-in-the-Loop Repairs Work"):
        st.write("TENVORA never modifies your production servers automatically. Every generated Nginx, Apache, Cloudflare, or Vercel configuration patch requires explicit engineer review.")

def render_legal_disclaimer():
    svg_small = get_tenvora_t_shield_svg(28)
    footer_html = (
        "<div style='margin-top:2.5rem; padding:1.25rem; border-top:1px solid rgba(56,189,248,0.2); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:1rem;'>"
        f"<div style='display:flex; align-items:center; gap:10px;'>{svg_small}"
        "<div><strong style='color:#fff;'>TENVORA SHIELD</strong><div style='color:#64748B; font-size:0.78rem;'>Build a more secure tomorrow. • Support: t7259444@gmail.com • Sialkot, PK</div></div></div>"
        "<div style='color:#64748B; font-size:0.78rem;'>Privacy First • Zero-Retention • © 2026 TENVORA SHIELD</div>"
        "</div>"
    )
    st.markdown(footer_html, unsafe_allow_html=True)
