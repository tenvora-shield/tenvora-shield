import os
import streamlit as st
from src.ui_theme import inject_silicon_valley_theme, render_hero_header, render_legal_disclaimer
from src.dashboard_views import render_dashboard

page_icon = "tenvora_logo.png" if os.path.exists("tenvora_logo.png") else "🛡️"

st.set_page_config(
    page_title="TENVORA SHIELD | AI & Post-Quantum Cybersecurity SaaS",
    page_icon=page_icon,
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_silicon_valley_theme()
render_hero_header()
render_dashboard()
render_legal_disclaimer()
