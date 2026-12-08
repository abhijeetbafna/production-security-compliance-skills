# Global Frameworks & Enterprise Readiness Scorecard

## Worldwide Regulations & Standards

Depending on where your users live and what industry you serve, these laws and standards may apply:

| Framework / Law | Jurisdiction / Scope | Core Engineering & Compliance Duties |
|-----------------|----------------------|--------------------------------------|
| **GDPR** | EU / EEA | Legal basis, opt-in cookies, 30-day DSARs, 72h breach notice, ROPA, SCCs/DPF |
| **UK GDPR & PECR** | United Kingdom | Mirrors EU GDPR; UK IDTA for cross-border transfers; opt-in cookies |
| **CCPA / CPRA & US State Laws** | California, VA, CO, TX, etc. | Notice at collection, "Do Not Sell/Share" link, honor GPC signal, sensitive data limits |
| **PIPEDA & Quebec Law 25** | Canada | Meaningful consent, privacy by default, PIAs for cross-border transfers, CASL for email |
| **LGPD** | Brazil | Legal basis, DPO contact, user rights workflows |
| **DPDPA** | India | Itemized consent notice, under-18 parental consent, rapid breach reporting |
| **PDPA / APPI / POPIA / Privacy Act** | Singapore, Japan, S. Africa, Australia | Purpose limitation, cross-border safeguards, mandatory breach reporting |
| **PIPL** | China | Separate consent for sensitive/cross-border data; strict localization rules |
| **EU AI Act & NIST AI RMF** | EU / US | AI transparency, prohibited practices ban, high-risk AI oversight & logging |
| **EU DSA & US DMCA** | EU / US (UGC platforms) | Illegal content notice-and-action (DSA) and copyright takedown agent (DMCA) |
| **ADA / EAA / EN 301 549** | US / EU / UK | WCAG 2.1/2.2 Level AA digital accessibility |
| **PCI DSS 4.0** | Global (payments) | Use Stripe/hosted checkout (SAQ-A) so card data never touches your servers |
| **ISO 27001 & ISO 27701** | Global (enterprise / privacy) | Information Security Management System (27001) + Privacy Information Management (27701) |
| **CSA STAR** | Global (cloud SaaS) | Cloud security self-assessment (CAIQ) and certification for SaaS vendors |
| **UK Cyber Essentials / AU Essential Eight** | UK / Australia | Baseline patching, MFA, least privilege, and malware/macro hardening |
| **NIST 800-53 / 800-171** | US (federal / defense supply chain) | Detailed security controls for federal and contractor systems |
| **NIS2 / DORA** | EU (critical/finance) | Supply-chain security, incident reporting, resilience testing |

---

## Privacy by Design Checklist

1. **Data minimization**: Collect only fields strictly required for the feature.
2. **Purpose limitation**: Do not repurpose user data (e.g., for ad targeting or AI training) without fresh consent.
3. **Privacy by default**: Default profile visibility, tracking, and marketing toggles to the most private setting.
4. **DSAR readiness**: Verify user identity before fulfilling access, correction, export, or deletion requests within 30 days.

---

## Vendor & Subprocessor Governance

| Risk Tier | Data Access | Required Due Diligence |
|-----------|-------------|------------------------|
| **Critical** | Customer PII, PHI, payment data, or core hosting | Annual SOC 2 / ISO 27001 review, signed DPA, SCCs/DPF, BAA (if HIPAA) |
| **High** | Internal business data, analytics, CRM, support | Security questionnaire, signed DPA |
| **Medium / Low** | Limited or no personal data | Terms review and basic vendor record |

---

## Enterprise Readiness Scorecard (0–100)

Rate each domain from 0 to 100 based on verified controls, multiply by its weight, and sum for the final score:

| Domain | Weight | Score (0–100) | Weighted Score |
|--------|--------|---------------|----------------|
| **Security Architecture & Code** | 20% | | |
| **Global Privacy & Data Protection** | 20% | | |
| **Legal, Licensing & Accessibility** | 15% | | |
| **Governance & Risk Management** | 15% | | |
| **Operations, Backups & Incident Response** | 15% | | |
| **Vendor & Supply-Chain Management** | 15% | | |
| **Total** | **100%** | | |

### Launch Gate Interpretation

| Score | Verdict | Action |
|-------|---------|--------|
| **80–100** | **GO** | Production ready (provided zero unmitigated Critical findings and legal policies are live) |
| **60–79** | **GO WITH CONDITIONS** | Launch only if Critical findings are zero and High findings have dated remediation plans |
| **0–59** | **NO-GO** | Do not launch; close foundational security and legal gaps first |
