import streamlit as st

def get_tenvora_t_shield_svg(size: int = 44, with_globe: bool = False) -> str:
    globe_layer = ""
    if with_globe:
        globe_layer = (
            '<circle cx="50" cy="50" r="45" stroke="#22D3EE" stroke-opacity="0.28" stroke-width="1" stroke-dasharray="3 2"/>'
            '<ellipse cx="50" cy="50" rx="45" ry="18" stroke="#38BDF8" stroke-opacity="0.32" stroke-width="1" transform="rotate(-18 50 50)"/>'
            '<ellipse cx="50" cy="50" rx="22" ry="45" stroke="#A855F7" stroke-opacity="0.28" stroke-width="1"/>'
            '<circle cx="88" cy="34" r="2.2" fill="#22D3EE"/><circle cx="13" cy="66" r="2.2" fill="#A855F7"/>'
        )
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" fill="none" xmlns="http://w3.org">'
        '<defs><linearGradient id="tvGrad" x1="0%" y1="0%" x2="100%" y2="100%">'
        '<stop offset="0%" stop-color="#22D3EE"/><stop offset="50%" stop-color="#3B82F6"/><stop offset="100%" stop-color="#A855F7"/>'
        '</linearGradient></defs>'
        f'{globe_layer}'
        '<path d="M50 12L82 25V49C82 69 68 83 50 90C32 83 18 69 18 49V25L50 12Z" fill="#061224" stroke="url(#tvGrad)" stroke-width="4.5"/>'
        '<path d="M33 34H67L62.5 42H54V70L50 75L46 70V42H37.5L33 34Z" fill="url(#tvGrad)"/>'
        '</svg>'
    )

def inject_silicon_valley_theme():
    css = "\n".join([
        "<style>",
        "@import url('https://googleapis.com');",
        "#MainMenu, footer, header[data-testid='stHeader'] { visibility: hidden !important; height: 0 !important; }",
        ".viewerBadge_container__1QSob, .styles_viewerBadge__CvC9N { display: none !important; }",
        "html, body, [class*='css'] { font-family: 'Inter', sans-serif; background-color: #020612; color: #F8FAFC; }",
        ".stApp { background: radial-gradient(circle at 76% 20%, rgba(34, 211, 238, 0.20), transparent 40%), radial-gradient(circle at 18% 12%, rgba(168, 85, 247, 0.16), transparent 38%), radial-gradient(circle at 50% 85%, rgba(59, 130, 246, 0.14), transparent 45%), #020612; }",
        ".block-container { padding-top: 1rem !important; padding-bottom: 4.5rem !important; max-width: 1180px !important; }",
        ".tv-nav { display:flex; justify-content:space-between; align-items:center; padding:0.7rem 1.1rem; background:rgba(7,16,32,0.88); border:1px solid rgba(34,211,238,0.25); border-radius:16px; margin-bottom:1.1rem; box-shadow:0 4px 24px rgba(0,0,0,0.4); gap:0.5rem; }",
        ".tv-nav-links { color:#94A3B8; font-size:0.84rem; font-weight:500; white-space:nowrap; }",
        ".tv-pill { display:inline-block; padding:0.28rem 0.9rem; border-radius:999px; font-size:0.76rem; font-weight:600; color:#67E8F9; background:rgba(6,182,212,0.12); border:1px solid rgba(34,211,238,0.38); margin-bottom:0.65rem; }",
        ".tv-h1 { font-size:clamp(2rem, 4.5vw, 3.2rem); font-weight:800; line-height:1.08; margin:0; letter-spacing:-0.03em; color:#FFFFFF; }",
        ".tv-h1 span { background:linear-gradient(90deg, #22D3EE 0%, #60A5FA 52%, #A855F7 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }",
        ".tv-sub { font-size:clamp(1.15rem, 2.5vw, 1.75rem); font-weight:700; color:#F1F5F9; margin:0.2rem 0 0.75rem 0; }",
        ".tv-desc { color:#94A3B8; font-size:0.95rem; line-height:1.6; max-width:530px; }",
        ".tv-feat-card { background:rgba(9,19,37,0.88); border:1px solid rgba(56,189,248,0.24); border-radius:14px; padding:1rem; height:100%; box-shadow:0 4px 18px rgba(0,0,0,0.35); }",
        ".tv-scan-box { background:rgba(7,17,34,0.92); border:1.5px solid rgba(34,211,238,0.42); border-radius:18px; padding:1.3rem; margin:1.35rem 0; box-shadow:0 0 32px rgba(34,211,238,0.16); }",
        "div.stButton > button[kind='primary'] { background:linear-gradient(90deg, #22D3EE 0%, #6366F1 55%, #A855F7 100%) !important; color:#020612 !important; font-weight:700 !important; border:none !important; border-radius:999px !important; padding:0.55rem 1.4rem !important; box-shadow:0 0 22px rgba(34,211,238,0.4) !important; }",
        "div.stButton > button[kind='secondary'] { background:rgba(12,24,46,0.9) !important; color:#E2E8F0 !important; border:1px solid rgba(56,189,248,0.32) !important; border-radius:999px !important; }",
        "@media (max-width: 768px) { .block-container { padding:0.75rem 0.65rem 5rem 0.65rem !important; } .tv-nav-links { display:none !important; } [data-testid='column'] { width:100% !important; flex:1 1 100% !important; min-width:100% !important; margin-bottom:0.7rem; } }",
        "</style>",
    ])
    st.markdown(css, unsafe_allow_html=True)

def render_hero_header():
    svg_logo = get_tenvora_t_shield_svg(38, with_globe=False)
    nav_html = (
        "<div class='tv-nav'>"
        f"<div style='display:flex; align-items:center; gap:9px;'>{svg_logo}"
        "<div><div style='font-weight:800; font-size:1.05rem; letter-spacing:0.06em; color:#fff; line-height:1.1;'>TENVORA</div>"
        "<div style='font-size:0.62rem; letter-spacing:0.24em; color:#22D3EE;'>SHIELD</div></div></div>"
        "<div class='tv-nav-links'>Home &nbsp;•&nbsp; Scanner &nbsp;•&nbsp; Post-Quantum &nbsp;•&nbsp; Pricing &nbsp;•&nbsp; Security</div>"
        "<div style='display:flex; align-items:center; gap:6px; white-space:nowrap;'><span style='width:8px; height:8px; border-radius:50%; background:#10B981; display:inline-block;'></span>"
        "<span style='color:#34D399; font-size:0.74rem; font-weight:600;'>Operational</span></div>"
        "</div>"
    )
    st.markdown(nav_html, unsafe_allow_html=True)

def render_trust_and_info_sections():
    st.markdown("---")
    st.subheader("Security Methodology & FAQ")
    with st.expander("Zero-Retention Architecture & SSRF Firewall"):
        st.write("All scans run strictly in volatile RAM with private-IP SSRF blocking. Zero source code or scan logs are stored on disk.")
    with st.expander("Post-Quantum Cryptography (CBOM) & Mosca's Theorem"):
        st.write("Evaluates TLS ciphers against quantum decryption timelines (X + Y > Z) aligned with NIST FIPS 203/204.")

def render_legal_disclaimer():
    svg_small = get_tenvora_t_shield_svg(28, with_globe=False)
    footer_html = (
        "<div style='margin-top:2.5rem; padding:1.25rem; border-top:1px solid rgba(56,189,248,0.22); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:1rem;'>"
        f"<div style='display:flex; align-items:center; gap:10px;'>{svg_small}"
        "<div><strong style='color:#fff;'>TENVORA SHIELD</strong><div style='color:#64748B; font-size:0.78rem;'>Build a more secure tomorrow. • Support: t7259444@gmail.com • Sialkot, PK</div></div></div>"
        "<div style='color:#64748B; font-size:0.78rem;'>Privacy Policy • Terms of Service • © 2026 TENVORA SHIELD</div>"
        "</div>"
    )
    st.markdown(footer_html, unsafe_allow_html=True)
