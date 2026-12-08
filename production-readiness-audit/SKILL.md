---
name: production-readiness-audit
description: Master production-readiness, security, and global compliance audit guide for websites, mobile apps, and SaaS products. Integrates repository/code security (code-and-repo-security) and global legal compliance (global-legal-compliance / global-legal-compliance) with a launch readiness audit, NIST CSF 2.0 maturity scoring, FAIR risk quantification, compliance roadmap, and gap tracker.
---

# Security, Compliance, and Production Readiness Guide

## Purpose

This master guide brings together technical security, global legal compliance, and operational readiness into one end-to-end audit before you launch or scale a website, application, or SaaS product.

It coordinates two companion skills:
1. **Repository & Code Security (`code-and-repo-security`)** â€” branch protection, secret scanning, dependencies, SAST, multi-tenancy, and code review.
2. **Global Legal & Compliance (`global-legal-compliance`)** â€” worldwide privacy laws (GDPR, UK GDPR, CCPA/CPRA, LGPD, DPDPA, PDPA, PIPEDA), cookies, consumer billing, open-source licenses, accessibility, vendor DPAs, and AI disclosures.

---

## End-to-End Audit Workflow

Run these eight stages in order:

1. **Code & Repo Security Audit**: Run the `code-and-repo-security` workflow to inspect secrets, dependencies, injection/auth/multi-tenant flaws, and repository settings.
2. **Global Legal & Compliance Audit**: Run the `global-legal-compliance` checklist to verify privacy notices, cookie consent/GPC, billing cancellation, licensing, accessibility (WCAG 2.1/2.2 AA), and AI disclosures.
3. **Production Launch Check**: Verify backups, restore tests, spend caps, WAF/DDoS, email auth (SPF/DKIM/DMARC), and monitoring using [references/production-launch-checklist.md](references/production-launch-checklist.md).
4. **Enterprise Threat & Control Review**: Check OWASP ASVS/Top 10, STRIDE, LINDDUN, and PCI/HIPAA controls in [references/enterprise-security-control-library.md](references/enterprise-security-control-library.md).
5. **NIST CSF 2.0 Maturity Scoring**: Score all six functions (Govern, Identify, Protect, Detect, Respond, Recover) using [references/nist-csf-2-maturity-scorecard.md](references/nist-csf-2-maturity-scorecard.md).
6. **Financial Risk Quantification (FAIR)**: Estimate Annual Loss Expectancy (ALE) and Return on Security Investment (ROSI) using [references/risk-quantification-fair-model.md](references/risk-quantification-fair-model.md).
7. **Compliance Roadmap**: Sequence certifications (SOC 2, ISO 27001, HIPAA, GDPR, PCI DSS) using [references/compliance-roadmap-and-sequencing.md](references/compliance-roadmap-and-sequencing.md) and [references/global-frameworks-and-readiness-scorecard.md](references/global-frameworks-and-readiness-scorecard.md).
8. **Gap Closure & Launch Decision**: Track every finding in [references/audit-gap-closure-tracker.md](references/audit-gap-closure-tracker.md) and apply the **GO / NO-GO** gate below.

---

## Master Production Readiness Checklist

### A. Application, API & SaaS Security
| # | Control | Reference |
|---|---------|-----------|
| A1 | Zero hardcoded secrets in code, CI, Dockerfiles, or frontend bundles | `code-and-repo-security/references/secret-detection-patterns.md` |
| A2 | `.env*`, `*.pem`, `*.key`, and credential files excluded via `.gitignore` | `code-and-repo-security/references/secret-scanning-and-push-protection.md` |
| A3 | Parameterized queries everywhere (no SQL/NoSQL injection) | `code-and-repo-security/references/vulnerability-categories.md` |
| A4 | Output escaping, HTML sanitization, and strict CSP (no XSS) | `code-and-repo-security/references/vulnerability-categories.md` |
| A5 | No shell/command or template injection (`exec`, `eval`, `shell=True`) | `code-and-repo-security/references/vulnerability-categories.md` |
| A6 | SSRF defenses on server-side URL fetches (block internal/metadata IPs) | `code-and-repo-security/references/vulnerability-categories.md` |
| A7 | Auth enforced server-side on every private route, API, and Server Action | `code-and-repo-security/references/vulnerability-categories.md` |
| A8 | Strict ownership & `tenantId` isolation on all DB, cache, and storage calls | `code-and-repo-security/references/vulnerability-categories.md` |
| A9 | `HttpOnly`/`Secure`/`SameSite` cookies, verified JWTs, OAuth PKCE/SAML & safe resets | `code-and-repo-security/references/auth-and-access-control.md` |
| A10 | Argon2id/bcrypt password hashing, AES-256-GCM, TLS 1.2+, `crypto` RNG | `code-and-repo-security/references/vulnerability-categories.md` |
| A11 | File upload magic-byte checks, size limits, malware scan, and safe paths | `code-and-repo-security/references/vulnerability-categories.md` |
| A12 | Rate limiting on login, OTP, password reset, public APIs, and AI routes | `code-and-repo-security/references/vulnerability-categories.md` |
| A13 | Webhook HMAC signature verification and idempotency checks | `code-and-repo-security/references/vulnerability-categories.md` |
| A14 | Security headers (`HSTS`, `CSP`, `X-Content-Type-Options`) & strict CORS allowlist | `code-and-repo-security/references/vulnerability-categories.md` |
| A15 | Dependencies audited (`npm audit`/`pip-audit`/Trivy) with Critical/High fixed | `code-and-repo-security/references/vulnerable-packages-and-supply-chain.md` |
| A16 | Mobile, desktop (Electron/Tauri) & browser extension hardening applied | `code-and-repo-security/references/client-app-security.md` |
| A17 | Local-first / browser-only apps: strict CSP/SRI, safe import/export, wipe button | `code-and-repo-security/references/local-first-browser-security.md` |
| A18 | CI/CD SHA pinning, private cloud buckets/DBs, GraphQL/WebSocket limits | `code-and-repo-security/references/cicd-cloud-api-security.md` |

### B. Repository & CI/CD Hardening
| # | Control | Reference |
|---|---------|-----------|
| B1 | Branch protection on `main` (PR review + status checks + 2FA required) | `code-and-repo-security/SKILL.md` |
| B2 | Secret scanning + push protection enabled | `code-and-repo-security/references/secret-scanning-and-push-protection.md` |
| B3 | SAST (CodeQL / Semgrep) and Dependabot / Renovate enabled | `code-and-repo-security/references/static-code-scanning-sast.md` |
| B4 | `SECURITY.md`, Advisories, and Private Reporting enabled (public repos) | `code-and-repo-security/references/security-policy-template.md` |

### C. Global Legal, Privacy & Consumer Compliance
| # | Control | Reference |
|---|---------|-----------|
| C1 | Accurate Privacy Policy published and linked across site, signup, and stores | `global-legal-compliance/references/privacy-policy-template.md` |
| C2 | Terms of Service published with unchecked `"I agree"` acceptance at signup | `global-legal-compliance/references/terms-of-service-template.md` |
| C3 | Non-essential cookies/trackers blocked until opt-in; GPC & consent logged | `global-legal-compliance/references/consent-and-cookies.md` |
| C4 | Age gate & children's privacy rules enforced (COPPA / GDPR / UK / DPDPA) | `global-legal-compliance/references/age-consent-and-childrens-privacy.md` |
| C5 | Self-service or documented DSAR workflow (access, export, correct, delete) | `global-legal-compliance/references/record-of-processing-activities-ropa.md` |
| C6 | Clear subscription pricing, renewal notice, and easy online cancellation | `global-legal-compliance/SKILL.md` |
| C7 | WCAG 2.1/2.2 Level AA accessibility verified (keyboard, contrast, labels) | `global-legal-compliance/references/accessibility-wcag-checklist.md` |
| C8 | Open-source licenses audited; no unapproved GPL/AGPL in proprietary SaaS | `global-legal-compliance/references/open-source-licensing.md` |
| C9 | Vendor DPAs, cross-border SCCs/DPF, and BAAs (if HIPAA) signed | `global-legal-compliance/SKILL.md` |
| C10 | ROPA documented and breach notification SLA (72h GDPR) defined | `global-legal-compliance/references/record-of-processing-activities-ropa.md` |
| C11 | Data residency & cross-border transfer routing enforced (no hidden PII leaks) | `global-legal-compliance/references/data-residency-and-transfers.md` |
| C12 | VAT/GST/sales tax collection & sanctions screening active for billing/payouts | `global-legal-compliance/references/tax-and-sanctions.md` |
| C13 | IP assignment & NDAs signed; font/media licenses, scraping & marketing claims verified | `global-legal-compliance/references/ip-scraping-marketing.md` |
| C14 | AI interaction notices and content labels displayed (if AI is used) | `global-legal-compliance/references/ai-transparency-and-disclosure.md` |

### D. Operations, Resilience & Governance
| # | Control | Reference |
|---|---------|-----------|
| D1 | Automated backups + tested restore + defined RPO/RTO | `references/production-launch-checklist.md` |
| D2 | Cloud/LLM spend caps, billing alerts, WAF/DDoS, and rollback plan | `references/production-launch-checklist.md` |
| D3 | Email DNS auth (`SPF`, `DKIM`, `DMARC`) & dangling-DNS/subdomain checks | `references/production-launch-checklist.md` |
| D4 | DAST / penetration testing & bot/SMS-pumping abuse controls verified | `references/production-launch-checklist.md` |
| D5 | NIST CSF 2.0 scorecard and FAIR risk register completed | `references/nist-csf-2-maturity-scorecard.md` |
| D6 | Enterprise Readiness Scorecard scored (target >= 80) | `references/global-frameworks-and-readiness-scorecard.md` |
| D7 | Incident response plan documented and tabletop-tested | `references/compliance-roadmap-and-sequencing.md` |

---

## Production Launch Gate (GO / NO-GO)

### Automatic Scope Detection (`N/A`) & Uncovered Risk Discovery
- **Inspect before scoring**: Automatically scan the codebase, manifests, routes, configs, and integrations first to determine which controls apply. If a project does **not** use Docker/containers, WebSockets, GraphQL, JWTs, a backend database, user accounts, payments, or AI, mark those checks **N/A** with a short reason (e.g., *"N/A — static browser app with no backend DB or auth"*). **Never** count N/A items as *Missing* or penalize the Enterprise Readiness Scorecard.
- **Suggest what isn't covered**: If the application uses unique architecture, third-party services, or business logic that falls outside the checklists in this repo, proactively add an **Additional Risks & Recommendations** section so uncovered threats are still caught.

- **GO**: Zero unmitigated Critical or High security findings; all committed secrets rotated; applicable legal policies (Privacy Policy, Terms, cookie consent, cancellation) live; backups tested (if stateful); Enterprise Readiness Scorecard **>= 80** (scored across applicable controls); no applicable High-Risk items marked *Missing* in the Launch Check.
- **GO WITH CONDITIONS**: Zero unmitigated Critical findings; any remaining High/Medium gaps have named owners, due dates within SLA (7 days High, 30 days Medium), and compensating controls; Scorecard **60â€“79**.
- **NO-GO**: Any unmitigated Critical security or cross-tenant data leak, missing Privacy Policy or Terms on a user-facing product, unrotated leaked secrets, or Scorecard **< 60**.

---

## Automation Scripts

This skill includes helper Python scripts in `scripts/`:
- `scripts/launch_gate_check.py` — starter repository pre-launch check (`Done` / `Missing` / `N/A`).
- `scripts/compliance_tracker.py` — multi-framework control coverage, gap analysis, and roadmap.
- `scripts/risk_quantifier.py` â€” FAIR model ALE and ROSI calculator with board summary output.
- `scripts/nist_process.py` â€” NIST CSF 2.0 (6-function) maturity assessment automation.
- `scripts/nist_agent.py` â€” Legacy NIST CSF 1.1 (5-function) CLI helper; prefer `nist_process.py` for NIST CSF 2.0 audits.
