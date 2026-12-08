# Production Launch Check (Websites, Apps & SaaS)

Run this check before shipping to production. **Only mark an item Done after inspecting the actual code, config, or dashboard.** Never guess from file names alone.

## Status Definitions

- **Done**: Verified directly in code, config, or live environment (record exact file path/line or evidence).
- **Missing**: Checked and not implemented (only for features the app actually uses).
- **Can't verify**: Lives outside the repository (DNS, billing alerts, backups, WAF)â€”ask the owner to confirm with screenshots or logs.
- **N/A (Not Applicable)**: The application's architecture does not use this feature (for example: no Docker, no WebSockets, no JWT, no backend database, no payments, or no AI). Briefly state why and **never** penalize the score or launch verdict for N/A items.

Lead your report with a **one-line verdict** (e.g., *"NO-GO: 3 high-risk gaps found"*), list **High-Risk** items first, and finish with the **Top 3 priorities to fix first**. Automatically inspect the codebase first to determine which rows apply and mark unused technologies **N/A**. If the app uses any technology, flow, or integration not listed below, add an **Additional Risks & Recommendations** note.

---

## 1. High-Risk & Cost-Protecting Controls (Check First)

| # | Check | Status | Evidence / Notes |
|---|-------|--------|------------------|
| H1 | Spend caps and billing alerts set on cloud, database, and LLM APIs | | |
| H2 | Automated database and file storage backups enabled | | |
| H3 | Backup restore actually tested end-to-end with defined **RPO** (max data loss) and **RTO** (max downtime) | | |
| H4 | Fast rollback plan documented and tested for bad deploys | | |
| H5 | Zero secrets in current files **or git history** | | |
| H6 | Any previously exposed keys rotated and revoked | | |
| H7 | Rate limiting and DDoS/WAF protection on public & expensive endpoints | | |
| H8 | Authentication, role, and `tenantId` checks enforced server-side on every route | | |
| H9 | Payment webhooks verified via cryptographic HMAC signature + idempotency | | |
| H10 | Offboarding & cleanup: departed contractors/staff removed from git/cloud; stale preview/staging DBs deleted | | |
| H11 | Bot, credential-stuffing & SMS-pumping protection (Turnstile/CAPTCHA, SMS/email send quotas) | | |

## 2. Testing, CI/CD & Environments

| # | Check | Status | Evidence / Notes |
|---|-------|--------|------------------|
| T1 | CI/CD pipeline runs lint, typecheck, and security scans on every PR | | |
| T2 | Unit and integration tests cover auth, billing, and core flows | | |
| T3 | Post-deploy smoke tests verify critical endpoints | | |
| T4 | Separate staging and production databases/keys | | |
| T5 | Dependency vulnerability & license audit passing (`npm audit`/`pip-audit`/Trivy) | | |
| T6 | Database migrations are reversible or backward-compatible | | |
| T7 | Dynamic testing (DAST / OWASP ZAP) or penetration test run before major launches | | |

## 3. Observability & Incident Readiness

| # | Check | Status | Evidence / Notes |
|---|-------|--------|------------------|
| M1 | Error tracking (e.g., Sentry) with PII/secrets scrubbed | | |
| M2 | Structured logging with request IDs and no passwords/tokens/PII | | |
| M3 | Real-time alerts for 5xx spikes, auth failures, and queue backlogs | | |
| M4 | External uptime monitoring + status page | | |
| M5 | Performance / slow-query monitoring | | |

## 4. Infrastructure, Domains & Email

| # | Check | Status | Evidence / Notes |
|---|-------|--------|------------------|
| I1 | Custom domain, HTTPS enforced, HSTS & TLS 1.2+ active | | |
| I2 | `SPF`, `DKIM`, and `DMARC` configured so transactional emails do not hit spam | | |
| I3 | Source maps (`.map`) and `.git` directories blocked from public download | | |
| I4 | Security headers (`CSP`, `X-Content-Type-Options`, `Referrer-Policy`) and strict CORS allowlist set | | |
| I5 | Caching, CDN, and asset/image optimization configured | | |
| I6 | Domain registrar lock + 2FA, CAA records, and zero dangling DNS records (no subdomain takeovers) | | |
| I7 | Database connections use TLS/SSL and automated data-retention purge jobs are active | | |

## 5. AI / LLM Controls (Skip if No AI)

| # | Check | Status | Evidence / Notes |
|---|-------|--------|------------------|
| AI1 | Automated evals for accuracy, safety, and regressions | | |
| AI2 | Prompt injection defenses + strict RBAC on AI tool calls | | |
| AI3 | Timeout, retry, and graceful fallback when model provider is down | | |
| AI4 | Max input/output token limits and per-user rate/spend quotas | | |
| AI5 | AI disclosures and output labels visible to users | | |

## 6. Users, Legal & Accessibility

| # | Check | Status | Evidence / Notes |
|---|-------|--------|------------------|
| U1 | WCAG 2.1/2.2 AA accessibility (keyboard, focus, labels, contrast, alt text) | | |
| U2 | Privacy Policy and Terms of Service published and linked | | |
| U3 | Cookie consent banner (blocks trackers until opt-in) + GPC honored | | |
| U4 | Account deletion, data export, password reset, and email verification work | | |
| U5 | Self-service subscription cancellation works online | | |

## 7. Polish & Discoverability

| # | Check | Status | Evidence / Notes |
|---|-------|--------|------------------|
| P1 | Custom 404, 500, empty, and loading states | | |
| P2 | Favicon, Open Graph metadata, `robots.txt`, and `sitemap.xml` | | |
| P3 | Tested across mobile/desktop viewports and throttled networks | | |
| P4 | Up-to-date `README.md` and runbooks | | |

---

## Mapping to Gap Tracker

Log every *Missing* item into `references/audit-gap-closure-tracker.md`:
- **Section 1 (High-Risk)** -> Critical or High severity
- **Sections 2â€“3 (Testing & Monitoring)** -> Medium severity
- **Sections 4â€“7 (Infra, AI, Legal, Polish)** -> Critical/High/Medium/Low based on user & legal impact
