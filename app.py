import streamlit as st
from src.dashboard_views import render_24_7_monitoring_tab, render_instant_audit_tab
from src.ui_theme import apply_silicon_valley_theme, render_pricing_footer

st.set_page_config(
    page_title="TENVORA SHIELD | Autonomous AI & Quantum Security",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

apply_silicon_valley_theme()

mode_instant, mode_24_7 = st.tabs([
    "⚡ Instant Security & Quantum Audit",
    "🔄 24/7 Continuous Shield (Weekly Auto-PDF)",
])

with mode_instant:
    render_instant_audit_tab()

with mode_24_7:
    render_24_7_monitoring_tab()

render_pricing_footer()
