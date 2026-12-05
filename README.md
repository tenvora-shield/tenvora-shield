**🚀 Live Application:** https://tenvora-shield-7.streamlit.app/
# 🛡️ TENVORA SHIELD v1.0
### Autonomous AI Defense, Post-Quantum Readiness & Continuous Monitoring SaaS

[![Security Tests](https://shields.io)]()
[![Encryption](https://shields.io)]()
[![Post-Quantum](https://shields.io)]()

**TENVORA SHIELD** is a zero-retention, privacy-first cybersecurity SaaS built for startups, SaaS platforms, and export enterprises to discover vulnerabilities, evaluate Post-Quantum Cryptography (PQC) exposure, and automate 24/7 continuous security reporting.

---

## 🚀 Core Capabilities
1. **SSRF-Hardened Weakness Finder:** Non-intrusive HTTP security header and TLS posture auditing with strict private-IP firewalling.
2. **Cryptographic Bill of Materials (CBOM) & Mosca's Theorem Engine:** Extracts live X.509/TLS cryptographic assets and evaluates quantum decryption timelines (X + Y > Z).
3. **Verified Repair Engine:** Generates deterministic, safety-gated configuration patches for **Nginx, Apache, Cloudflare, AWS CloudFront, and Vercel/Next.js**.
4. **90-Day Predictive Threat Forecaster:** Maps exposed attack surfaces to high-probability threat scenarios.
5. **Zero-Retention Executive PDF Reports:** Compiles board-ready PDF security reports in volatile memory (RAM) with zero disk storage.
6. **24/7 Continuous Shield & AES-256 Vault:** Encrypts subscriber records at rest and dispatches automated 7-day executive reports.

---

## 🏗️ Project Architecture
```text
TENVORA SHIELD/
├── app.py                   # Main Streamlit SaaS Entry Point
├── src/
│   ├── scanner.py           # SSRF-Safe Attack Surface & TLS Scanner
│   ├── quantum_cbom.py      # CBOM Extractor & Mosca's Theorem Estimator
│   ├── repair_engine.py     # Verified Server Patch & Threat Forecaster
│   ├── pdf_generator.py     # Zero-Retention ReportLab PDF Compiler
│   ├── vault_db.py          # AES-256 Encrypted Client Database
│   ├── auto_monitor.py      # 24/7 Scheduler & Resend Email Dispatcher
│   ├── dashboard_views.py   # Rate-Limited UI Views
│   └── ui_theme.py          # Silicon Valley Theme & Legal Disclaimers
└── tests/                   # 17 Automated Pytest Unit & Security Tests
```

---

## ⚙️ Local Setup & Testing
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run automated security & unit tests
pytest -v

# 3. Launch dashboard
streamlit run app.py
```
