<div align="center">

# 🛡️ Production Security & Compliance Skills

**Build and ship websites, apps, local-first tools, and SaaS products that are secure, globally compliant, and audit-ready.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](production-readiness-audit/scripts/launch_gate_check.py)
[![Dependencies: Zero](https://img.shields.io/badge/Dependencies-Zero-2ea44f.svg)](#quick-start)
[![CI Verified](https://img.shields.io/badge/CI-Verified-success.svg)](.github/workflows/verify-skills.yml)

[Highlights](#-why-this-toolkit) • [When to Use Which Skill](#-when-to-use-which-skill) • [The 3 Core Skills](#-the-3-core-skills) • [Quick Start](#-quick-start) • [Global Coverage](#-global-coverage)

</div>

---

## ✨ Why This Toolkit

Most engineering teams test for functional bugs—yet production launches still fail due to **leaked API keys, missing cookie consent, cross-tenant data leaks, copyleft license traps, or surprise GDPR/ADA/tax violations**.

This repository brings security, global legal compliance, and operational readiness into **one structured system** built for both **developers** and **AI coding assistants**.

<table>
  <tr>
    <td width="50%">
      <b>🧠 Smart Auto-Scoping (<code>N/A</code> + Discovery)</b><br/>
      Automatically inspects your codebase first, skips checks for tech you don't use (Docker, WebSockets, JWT, AI, backend DBs), and proactively flags risks outside standard checklists.
    </td>
    <td width="50%">
      <b>🌍 Built for Global Launches</b><br/>
      Covers privacy, tax, accessibility, age consent, data residency, and AI rules across the US, EU, UK, Canada, India, Brazil, Singapore, Japan, Australia, South Africa, and China.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <b>⚡ Zero-Dependency Python Checks</b><br/>
      Run instant secret, code-sink, legal-trigger, font/embed, and launch-gate scans using only the Python 3 standard library.
    </td>
    <td width="50%">
      <b>🤖 AI-Assistant & Human Ready</b><br/>
      Every skill folder pairs a machine-discoverable <code>SKILL.md</code> for AI tools with a clean <code>README.md</code> index for human teams.
    </td>
  </tr>
</table>

---

## 🧭 When to Use Which Skill

Use the right skill at the right moment in your software development lifecycle:

```mermaid
flowchart LR
    D["1. Design & Architecture<br/>⚖️ global-legal-compliance"] --> C["2. Coding & Pull Requests<br/>🔐 code-and-repo-security<br/>⚖️ global-legal-compliance"]
    C --> L["3. Pre-Launch Gate<br/>🚀 production-readiness-audit"]
    L --> S["4. Post-Launch & Enterprise<br/>🚀 production-readiness-audit"]
```

| Development Stage | When & Why to Run It | Skill to Use | Key Outcome |
|-------------------|----------------------|--------------|-------------|
| **1. Design & Architecture** | Before writing code for a new product, signup flow, payment tier, AI feature, or data pipeline | **[`global-legal-compliance`](global-legal-compliance/SKILL.md)** | Confirm data minimization, regional hosting/residency, age gates, cookie/GPC rules, and commercial licensing before building |
| **2. Coding & Pull Requests** | On every PR, when adding dependencies, building auth/APIs/multi-tenancy, or touching CI/CD | **[`code-and-repo-security`](code-and-repo-security/SKILL.md)** | Catch secrets, OWASP Top 10 flaws, broken auth/IDOR, unsafe CI/CD, and risky dependencies before merge |
| **2B. Feature Gate (PRs)** | Whenever a PR collects personal data, adds trackers/fonts, accepts payments, or ships UI | **[`global-legal-compliance`](global-legal-compliance/SKILL.md)** | Verify opt-in consent, self-hosted fonts, WCAG 2.1/2.2 AA accessibility, AI labels, and OSS/asset licenses |
| **3. Pre-Launch Gate** | Before shipping to production or onboarding real users | **[`production-readiness-audit`](production-readiness-audit/SKILL.md)** | Run the full 8-step audit, verify backups/RPO/RTO/DNS/CORS, auto-filter `N/A` items, and issue a **GO / NO-GO** verdict |
| **4. Scaling & Enterprise** | Preparing for enterprise buyers, SOC 2 / ISO 27001 / HIPAA, or quarterly security reviews | **[`production-readiness-audit`](production-readiness-audit/SKILL.md)** | Score NIST CSF 2.0 maturity, quantify risk in dollars (FAIR), sequence certifications, and track gaps to closure |

---

## 📦 The 3 Core Skills

| Skill | Scope | What Is Inside | Entry Points |
|-------|-------|----------------|--------------|
| 🔐 **[`code-and-repo-security`](code-and-repo-security/README.md)** | Code, Repo & Infrastructure | Branch protection, SHA-pinned CI/CD, OIDC, secret patterns, SAST, supply chain, OWASP Top 10, OAuth/SAML/JWT, SaaS multi-tenancy, GraphQL/WebSockets, cloud/containers, mobile/desktop/extensions, & local-first browser apps | [SKILL.md](code-and-repo-security/SKILL.md) · [Index](code-and-repo-security/README.md) |
| ⚖️ **[`global-legal-compliance`](global-legal-compliance/README.md)** | Global Privacy, Legal & IP | GDPR, UK GDPR, CCPA/CPRA, DPDPA, LGPD, cookies & GPC, self-hosted fonts, age gates, data residency, VAT/GST/sanctions, WCAG 2.1/2.2 AA, OSS licenses, IP/NDAs/fonts/media, ROPA, & EU AI Act | [SKILL.md](global-legal-compliance/SKILL.md) · [Index](global-legal-compliance/README.md) |
| 🚀 **[`production-readiness-audit`](production-readiness-audit/README.md)** | End-to-End Launch Audit | 8-step master workflow, backups & RPO/RTO, DNS/CORS/bot abuse checks, NIST CSF 2.0 scorecard, FAIR risk model, SOC 2 / ISO 27001 / HIPAA / PCI DSS roadmap, & gap tracker | [SKILL.md](production-readiness-audit/SKILL.md) · [Index](production-readiness-audit/README.md) |

---

## ⚡ Quick Start

Run the zero-dependency Python 3 checks against any project directory:

```bash
# 1. Scan for exposed secret files, hardcoded keys, and risky code sinks
python code-and-repo-security/scripts/security_quick_scan.py /path/to/project

# 2. Detect LICENSE, SECURITY.md, payment/AI/analytics/font SDKs, and HTML accessibility gaps
python global-legal-compliance/scripts/compliance_quick_check.py /path/to/project

# 3. Run a starter pre-launch repository check (Done / Missing / N/A)
python production-readiness-audit/scripts/launch_gate_check.py /path/to/project
```

<details>
<summary><b>📊 Governance, Maturity & Risk Scripts (Click to expand)</b></summary>

```bash
python production-readiness-audit/scripts/compliance_tracker.py   # Multi-framework control overlap & roadmap
python production-readiness-audit/scripts/risk_quantifier.py      # FAIR model ALE & ROSI financial calculator
python production-readiness-audit/scripts/nist_process.py         # NIST CSF 2.0 (6-function) maturity assessment
```

</details>

---

## 🌍 Global Coverage

| Domain | Covered Frameworks & Laws |
|--------|---------------------------|
| **Privacy & Data** | EU GDPR, UK GDPR & PECR, CCPA/CPRA & US State Laws (GPC), Canada PIPEDA & Quebec Law 25, Brazil LGPD, India DPDPA, Singapore PDPA, Japan APPI, Australia Privacy Act, South Africa POPIA, China PIPL |
| **Security & Cloud** | OWASP Top 10 & ASVS, NIST CSF 2.0, SOC 2, ISO 27001 / 27701, PCI DSS 4.0, HIPAA, CSA STAR |
| **Accessibility & AI** | WCAG 2.1 / 2.2 Level AA (ADA, EU EAA, EN 301 549, UK Equality Act, AODA), EU AI Act, NIST AI RMF |
| **Commerce & IP** | VAT / GST / US Sales Tax, OFAC/EU/UK Sanctions, DMCA & EU DSA, MIT/Apache/GPL/AGPL, IP Assignment, NDAs, & Commercial Font/Media Licensing |

---

## 🤝 Contributing & License

- **License**: [MIT License](LICENSE)
- **Security Reporting**: [SECURITY.md](SECURITY.md)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

*Disclaimer: These guides provide practical engineering and compliance checklists, not formal legal advice. Consult qualified legal or security professionals for high-risk or regulated deployments.*
