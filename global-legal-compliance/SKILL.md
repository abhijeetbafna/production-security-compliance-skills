---
name: global-legal-compliance
description: Global legal and compliance guide for developers shipping websites, mobile apps, and SaaS products. Covers worldwide privacy laws (GDPR, UK GDPR, CCPA/CPRA, LGPD, DPDPA, PDPA, PIPEDA), cookies, consumer billing, UGC takedowns, open-source licensing, accessibility, third-party vendors, and AI transparency.
---

# Global Legal and Compliance Guide for Developers

## Purpose

A product can have zero software bugs and still violate privacy, consumer protection, copyright, or accessibility lawsâ€”leading to regulatory fines, payment processor bans, app store removals, or lawsuits. Because software on the internet reaches users across borders by default, your code needs to satisfy the major legal rules of the countries where your users live.

Use this guide during product design, before every major pull request, and before launching to production.

*Disclaimer: This guide gives practical engineering and compliance rules, not formal legal advice. When a warning sign applies, consult qualified legal counsel before shipping.*

---

## Pre-Merge Quick Gate (Ask These 5 Questions)

Before merging code or launching a feature, ask:

1. **Does this collect, store, track, or share personal information?** (names, emails, IP addresses, device IDs, cookies, location, photos, health, biometrics, or payment details)
2. **Does this charge money, auto-renew subscriptions, or use marketing emails/SMS?**
3. **Did we copy code, fonts, images, datasets, or UI assets from somewhere elseâ€”or use AI to generate core code?**
4. **Will real peopleâ€”including people with disabilitiesâ€”use this website or app?**
5. **Does this let users upload content, interact with AI, or send data to outside APIs?**

If you answer **yes** to any question, review the matching section below.

**Automatic Scope Detection (`N/A` & Beyond-the-Checklist)**:
- When auditing a codebase, automatically inspect routes, forms, database schemas, `package.json`/manifests, analytics scripts, payment SDKs, and AI calls to determine which compliance sections apply—and automatically mark unused areas **N/A** (e.g., *"N/A — no user accounts, payments, or AI features detected"*).
- If the product introduces a legal or regulatory risk not explicitly listed below (for example, sweepstakes/contests, affiliate disclosures, or sector-specific rules), proactively flag it and recommend legal review.

---

## Part 1: Global Privacy & Personal Data

### What counts as personal data

Any information that identifies a person directly or indirectly: names, emails, phone numbers, physical addresses, **IP addresses**, cookie/advertising IDs, precise location, photos/videos, government IDs, financial data, health data, or biometrics.

*Local-first / browser-only apps (no backend database)*: Even when all user data stays in `IndexedDB` or `localStorage`, your web host or CDN still logs visitor IP addresses, and any external fonts, analytics, or AI calls still leave the device. Publish a short Privacy Policy explaining what stays local, use cookie consent if you load trackers, and follow WCAG accessibility and open-source licensing rules. See [local-first-browser-security.md](../code-and-repo-security/references/local-first-browser-security.md).

### Core rules that work across most countries

1. **Collect only what you need (Data Minimization)**: Do not ask for phone numbers, birthdates, or addresses unless your product genuinely needs them.
2. **Explain clearly before collecting (Transparency)**: Publish an accurate, clear, and readable Privacy Policy linked from your footer, signup screen, and app store listing.
3. **Get real permission where required (Opt-In Consent)**: Never pre-check consent boxes for marketing emails, SMS, non-essential cookies/analytics, or sensitive data (health, biometrics, precise location, children's data).
4. **Respect user rights (DSARs)**: Build self-service or fast support workflows so users can view, fix, export (download), and delete their personal dataâ€”and opt out of tracking or data sharing.
5. **Protect data and avoid logging PII**: Encrypt traffic with HTTPS (TLS 1.2+), hash passwords with Argon2id or bcrypt, encrypt sensitive database fields, and strip passwords, tokens, and personal details from application logs.
6. **Protect children**: Never knowingly collect data from children under 13 (US COPPA) or under 16 (EU/UK GDPR, depending on member state) without verified parental consent.

### Major privacy laws around the world

If your website or SaaS is open to global users, these laws apply based on **where your users are located**, not where your company is registered:

| Region / Law | Key Requirements for Developers |
|--------------|--------------------------------|
| **EU / EEA (GDPR)** | Valid legal basis (Contract, Consent, Legal Obligation, Legitimate Interest); opt-in cookies; 1-month DSAR response; **72-hour breach reporting**; ROPA; EU SCCs/DPF for international transfers. Fines up to â‚¬20M or 4% of global revenue. |
| **United Kingdom (UK GDPR & PECR)** | Mirrors EU GDPR; requires UK-approved transfer mechanisms (UK IDTA) and opt-in cookie consent. |
| **California & US States (CCPA/CPRA, VCDPA, CPA, TDPSA)** | Clear notice at collection; **"Do Not Sell or Share My Personal Information"** link if using ad-tech/analytics; honor **Global Privacy Control (GPC)** browser signals automatically; right to delete, correct, and limit sensitive data. |
| **Canada (PIPEDA & Quebec Law 25)** | Meaningful consent; strict Quebec Law 25 rules (privacy by default, Privacy Impact Assessments for cross-border transfers, bilingual notices if serving Quebec). |
| **Brazil (LGPD)** | Mirrors GDPR principles; requires legal basis, DPO contact, and user rights workflows. |
| **India (DPDPA)** | Clear itemized notice before consent; consent managers; verifiable parental consent for under-18s; rapid breach notification to the Data Protection Board and affected users. |
| **Singapore (PDPA) & Australia (Privacy Act)** | Consent + purpose limitation; clear cross-border safeguards; mandatory breach notification for serious harm. |
| **Japan (APPI) & South Africa (POPIA)** | Purpose specification, cross-border transfer consent/adequacy, and security safeguards. |
| **China (PIPL)** | Strictest rules: separate consent for sensitive data and cross-border transfers; local storage / security assessments may be required if operating in China. |

### Cookies and tracking compliance

- **Load strictly necessary cookies only** (login session, shopping cart, security/CSRF) before consent.
- Block analytics, advertising pixels (Meta, Google Ads, TikTok), and session-replay tools until the user clicks **Accept** in regions requiring opt-in (EU, UK, Brazil, Quebec, etc.).
- Make **Reject All** just as easy and visible as **Accept All** (no manipulative "dark patterns").
- Honor **Global Privacy Control (GPC)** headers/signals automatically for opt-out of sale/sharing.
- Log tamper-evident consent receipts and follow mobile ATT/Play Store rules. See [references/consent-and-cookies.md](references/consent-and-cookies.md) and [references/age-consent-and-childrens-privacy.md](references/age-consent-and-childrens-privacy.md).

---

## Part 2: Consumer Protection, SaaS Billing, & Marketing

If you sell products, subscriptions, or send emails/SMS, global consumer laws apply:

- **No dark patterns in billing**: Clearly show the price, currency, billing frequency, and renewal date before checkout.
- **Easy cancellation ("Click-to-Cancel")**: Under US (FTC / ROSCA), EU, and UK rules, cancelling a subscription online must be as easy as signing upâ€”never force users to call a phone number to cancel an online subscription.
- **Cooling-off / withdrawal rights**: EU and UK consumers generally have a 14-day right to cancel digital/online purchases unless they explicitly agree to immediate delivery and acknowledge losing the withdrawal right.
- **Taxes (VAT / GST / Sales Tax) & Sanctions**: Use a Merchant of Record (Stripe Tax, Paddle, Lemon Squeezy) to handle regional VAT/GST/sales tax, and screen payouts/signups against global sanctions lists. See [references/tax-and-sanctions.md](references/tax-and-sanctions.md).
- **Data Residency & Transfers**: Pin regional tenants, avoid accidental PII leaks to US error trackers/LLMs, and document transfer safeguards. See [references/data-residency-and-transfers.md](references/data-residency-and-transfers.md).
- **Email and SMS marketing**:
  - **CAN-SPAM (US)** & **PECR/GDPR (UK/EU)**: Every marketing email must include your physical postal address and a working one-click unsubscribe link.
  - **CASL (Canada)**: Requires explicit **opt-in** consent before sending commercial emailsâ€”do not send cold marketing blasts to Canadian addresses without consent.

---

## Part 3: Open-Source Licenses & Copyright

Copying code, fonts, images, or packages without checking their license can force you to open-source your product or pay copyright damages.

- **Permissive (Safe for commercial apps)**: **MIT, Apache 2.0, BSD, ISC**. Keep the original copyright and license notices; Apache 2.0 also requires noting changes you made.
- **Copyleft (High risk for closed/proprietary SaaS)**:
  - **GPL v2/v3**: Linking or modifying GPL code can require your entire distributed product to be released under GPL.
  - **AGPL**: Even if users only access your software over the internet (SaaS), AGPL can require you to publish your entire source code. **Do not put AGPL libraries in proprietary SaaS** unless you purchase a commercial license.
  - **LGPL / MPL**: Changes to the library files themselves must stay open, while your separate app code can remain private (verify static vs. dynamic linking rules).
- **Non-commercial / No license**: Never use `CC BY-NC`, `Commons Clause`, or code with **no LICENSE file** (no license = all rights reserved) in a commercial product.
- **AI-generated code**: Copyright ownership of pure AI output varies by country and remains legally unsettled in several jurisdictions. Keep human review, architectural ownership, and license-scanning tools (`npm-license-crawler`, `pip-licenses`, `cargo-deny`, `go-licenses`, `scancode`) in your pipeline.
- **IP Assignment, Web Scraping & Marketing**: Ensure contractors/employees sign IP assignment agreements, avoid unauthorized scraping, and avoid trademarks or deceptive marketing claims. See [references/ip-scraping-marketing.md](references/ip-scraping-marketing.md).

See [references/open-source-licensing.md](references/open-source-licensing.md).

---

## Part 4: Terms of Service & User-Generated Content (UGC)

Publish Terms of Service ([references/terms-of-service-template.md](references/terms-of-service-template.md)) and require active acceptance (an unchecked `"I agree to the Terms and Privacy Policy"` checkbox) at signup and checkout.

If users can post text, images, comments, or files:
- **Copyright takedowns (US DMCA)**: Register a DMCA designated agent with the US Copyright Office and provide a takedown email/process to keep platform safe-harbor protection.
- **EU Digital Services Act (DSA) & UK Online Safety Act**: Provide an easy notice-and-action button for users to flag illegal content, explain moderation decisions clearly, and respond promptly to illegal/CSAM reports.
- **Consumer law carve-out**: Include a note that mandatory consumer rights in the user's home country still apply (EU/UK courts strike down clauses that try to waive local consumer protections).

---

## Part 5: Global Accessibility (WCAG 2.1 / 2.2 Level AA)

Accessibility is legally enforced across the **US (ADA, Section 508)**, **EU (European Accessibility Act â€” enforced since June 2025, EN 301 549)**, **UK (Equality Act 2010)**, and **Canada (AODA)**.

Follow **WCAG 2.1/2.2 Level AA**:
- Full keyboard navigation (`Tab`, `Enter`, `Space`, `Escape`) with visible focus outlines.
- Semantic HTML (`<button>`, `<a href>`, `<label for>`, `<main>`, `<nav>`), not clickable `<div>`s.
- Color contrast of at least **4.5:1** (normal text) and **3:1** (large text), never using color alone to convey errors.
- Meaningful `alt` text on informative images (`alt=""` on decorative ones) and declared `<html lang="...">`.
- Captions for prerecorded video and transcripts for audio.

Test with keyboard-only navigation, `axe DevTools` / Lighthouse, 200% browser zoom, and a screen reader (NVDA or VoiceOver). See [references/accessibility-wcag-checklist.md](references/accessibility-wcag-checklist.md).

---

## Part 6: Third-Party Vendors & Cross-Border Transfers

When you send user data to Stripe, AWS, OpenAI, Postmark, or analytics tools, **you remain legally responsible** for how they handle it.

- **Read API terms**: Check rate limits, data retention, and prohibited uses.
- **Sign agreements**: Execute a **Data Processing Agreement (DPA)** with every processor handling personal data, **Standard Contractual Clauses (SCCs)** / **UK IDTA** / **DPF** verification for cross-border transfers, and a **Business Associate Agreement (BAA)** for US healthcare data (HIPAA).
- **Never store raw payment card numbers**: Use PCI-compliant hosted fields/checkout (Stripe Elements/Checkout) so your app stays in the simplest PCI DSS scope (SAQ-A).

---

## Part 7: AI & Automated Decision-Making Compliance

Under the **EU AI Act** (phased enforcement through 2026â€“2027), **GDPR Article 22** (automated decisions), and US state/FTC rules:

1. **Disclose AI interaction**: Tell users clearly when they are chatting with an AI, not a human.
2. **Label AI-generated output**: Mark AI summaries, images, audio, and synthetic content clearly.
3. **Prohibited AI**: Never build social scoring, manipulative subliminal systems, or workplace/education emotion recognition for EU users.
4. **High-risk AI**: Hiring, credit scoring, healthcare triage, and legal/insurance decisions carry strict legal duties (human oversight, bias testing, logging, conformity assessments). Involve legal counsel immediately.
5. **Model training**: Never train models on customer data without explicit opt-in/contractual permission, and configure zero-data-retention APIs where possible.

See [references/ai-transparency-and-disclosure.md](references/ai-transparency-and-disclosure.md).

---

## When to Stop and Involve Legal Counsel

- Collecting health, financial, biometric, precise location, or children's data.
- High-risk AI features (hiring, credit, medical, legal, or automated account bans).
- Copyleft (GPL/AGPL) code inside proprietary software.
- Selling into regulated sectors (healthcare, finance, government, education).
- Any personal data breach (statutory notification clocks start immediatelyâ€”72 hours under GDPR).

---

## Pre-Launch Legal & Compliance Checklist

- [ ] Privacy Policy published, accurate, and linked from footer, signup, and app stores
- [ ] Terms of Service published and accepted via active checkbox at signup/checkout
- [ ] Cookie banner blocks non-essential trackers until opt-in; GPC signal honored; consent receipts logged ([references/consent-and-cookies.md](references/consent-and-cookies.md))
- [ ] Neutral age gate and youth safety defaults applied if minors can access ([references/age-consent-and-childrens-privacy.md](references/age-consent-and-childrens-privacy.md))
- [ ] Self-service or documented workflow for data export, correction, and deletion
- [ ] Data residency & cross-border transfer routing enforced across DB, logs, and AI tools ([references/data-residency-and-transfers.md](references/data-residency-and-transfers.md))
- [ ] Subscription pricing, renewal terms, easy online cancellation, VAT/GST/sales tax, and sanctions screening active ([references/tax-and-sanctions.md](references/tax-and-sanctions.md))
- [ ] All third-party dependencies scanned for copyleft/non-commercial licenses; notices preserved
- [ ] Contractor/employee IP assignment & NDAs signed; font/media commercial licenses, scraping & marketing claims verified ([references/ip-scraping-marketing.md](references/ip-scraping-marketing.md))
- [ ] DPAs (and SCCs/BAA where needed) signed with all data-handling vendors
- [ ] Record of Processing Activities (ROPA) completed ([references/record-of-processing-activities-ropa.md](references/record-of-processing-activities-ropa.md))
- [ ] WCAG 2.1/2.2 AA accessibility checks passed
- [ ] AI disclosures and content labels visible where AI is used
- [ ] DMCA / illegal-content reporting contact published if users can upload content

---

## Automation Script (`scripts/`)

Run a quick baseline check for `LICENSE`, `SECURITY.md`, SDK compliance triggers, and basic HTML accessibility gaps:

```bash
python scripts/compliance_quick_check.py [project_path] [--json]
```
