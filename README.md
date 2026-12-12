<div align="center">

# 🛡️ TENVORA SHIELD
### **Scan. Analyse. Secure.**
**Zero-Retention Attack Surface & Post-Quantum Cryptography (CBOM) Auditing Engine**

[![Launch Live Platform](https://shields.io)](https://streamlit.app)
[![Security Tests](https://shields.io)](https://github.com)
[![Cryptography](https://shields.io)](https://streamlit.app)
[![Privacy](https://shields.io)](https://streamlit.app)

**[🌐 Launch Live Scanner → https://streamlit.app](https://streamlit.app)**

</div>

---

## Overview

**TENVORA SHIELD** is a non-intrusive, stateless security posture and **Cryptographic Bill of Materials (CBOM)** auditing platform engineered for modern web infrastructure, SaaS startups, and international export enterprises.

Traditional vulnerability scanners store sensitive target telemetry on disk and ignore long-term cryptographic exposure. TENVORA SHIELD executes every audit inside **volatile memory (RAM)** behind a strict **SSRF firewall**, evaluates classical TLS handshakes against **Mosca’s Quantum Risk Theorem**, and compiles board-ready **Executive PDF Reports** with human-approved server configuration patches.

---

## Core Engineering Capabilities

### 1. Passive Attack Surface & Header Hygiene (`< 2s`)
Inspects live HTTP response policies without intrusive payload injection, calculating a deterministic **Security Posture Score (0–100)** across:
* **Content-Security-Policy (CSP):** Cross-Site Scripting & script-injection mitigation
* **Strict-Transport-Security (HSTS):** Protocol downgrade & HSTS preload enforcement
* **X-Frame-Options:** UI redressing / clickjacking prevention
* **X-Content-Type-Options & Referrer-Policy:** MIME-sniffing & token leakage defense
* **Server Banner Hygiene:** Fingerprinting disclosure reduction (`Server` / `X-Powered-By`)

### 2. Post-Quantum Cryptography (CBOM) & Mosca's Theorem
Inspects live X.509 certificates, key-exchange mechanisms, and symmetric cipher suites (`AES-128-GCM` vs `AES-256-GCM`) against *Harvest-Now-Decrypt-Later (HNDL)* adversaries:
* Evaluates **Quantum Exposure (`X + Y > Z`)**, comparing data shelf-life (`X`) and migration timeline (`Y`) against the arrival of cryptographically relevant quantum computers (`Z`), aligned with **NIST FIPS 203 (ML-KEM)** and **FIPS 204 (ML-DSA)**.

### 3. Human-in-the-Loop Repair Engine
Generates hardened, copy-paste server directives for **Nginx**, **Cloudflare**, **Apache**, and **Vercel / AWS**. Automated wildcard or unsafe directives are blocked by a deterministic safety gate prior to rendering.

### 4. Continuous Shield & Zero-Knowledge Vault
* **Stateless Ad-Hoc Audits:** All scan telemetry and PDF byte streams are synthesized in memory (`io.BytesIO()`) and garbage-collected immediately upon download.
* **Encrypted Continuous Monitoring:** Client subscriptions encrypt domains and alert contacts at rest using **Fernet (AES-128/256)** symmetric encryption (`src/vault_db.py`), delivering daily posture pulse checks and 7-day Executive PDF reports.

---

## Security & Threat Model Controls

| Threat Vector | Mitigation Layer | Implementation |
| :--- | :--- | :--- |
| **Server-Side Request Forgery (SSRF)** | Pre-flight IP & DNS validator | Rejects loopback, RFC 1918 private subnets, link-local (`169.254.0.0/16`), and non-HTTP schemes |
| **Data Exposure / Disk Persistence** | Volatile RAM execution | In-memory PDF streaming; zero scan logs written to server filesystem |
| **Database Credential Theft** | Symmetric encryption at rest | `cryptography.fernet` encryption with parameterized SQLite queries |
| **Unsafe Automated Remediation** | Human-approval gate | Explicit engineer sign-off required; regex safety filter blocks wildcard CORS/CSP |

---

## Plans & Service Tiers

| Tier | Monthly | Yearly (20% Off) | Scope & Guarantees |
| :--- | :--- | :--- | :--- |
| **Community / Free** | **$0** (`Rs. 0`) | **$0** (`Rs. 0`) | Unlimited on-demand scans, Post-Quantum CBOM audit, instant Executive PDF, zero retention |
| **Pro Shield** | **$23 / mo** (`Rs. 6,400`) | **$279 / yr** (`Rs. 77,500`) | **7-Day Free Trial**, daily safe-status pulse emails, weekly Executive PDF, AES-256 Vault |
| **Enterprise & Exporters** | **$79 / mo** (`Rs. 22,000`) | **$949 / yr** (`Rs. 263,800`) | **7-Day Free Trial**, **up to 10 domains & subdomains**, board compliance reports, priority SLA |

---

## Local Development & Verification

* **Clone repository:** `git clone https://github.com`
* **Install dependencies:** `pip install -r requirements.txt`
* **Execute automated test suite (17 tests):** `pytest -v`
* **Launch local application:** `streamlit run app.py`

---

<div align="center">
<strong>TENVORA SHIELD</strong> • Engineered for Resilient Web & Post-Quantum Infrastructure<br/>
Live Platform: <a href="https://streamlit.app">tenvora-shield-7.streamlit.app</a> • Security Desk: <code>t7259444@gmail.com</code>
</div>
