# Record of Processing Activities (ROPA)

## What It Is

A Record of Processing Activities (ROPA) is a living inventory of every personal data flow in your product. Under **GDPR Article 30** (and similar rules in the UK, Brazil, and Quebec), organizations must document what personal data they collect, why, where it is stored, who receives it, and when it is deleted.

## Required Fields

| Field | What to Record |
|-------|----------------|
| **Activity** | Business process (e.g., *User Authentication*, *Billing*, *AI Assistant*) |
| **Purpose** | Specific reason for processing |
| **Data Categories** | Exact personal data fields (name, email, IP, billing ID, etc.) |
| **Data Subjects** | Customers, website visitors, employees, or end-users |
| **Legal Basis** | Contract, Consent, Legal Obligation, or Legitimate Interest |
| **Retention Period** | Exact deletion/anonymization schedule |
| **Recipients / Subprocessors** | Vendors receiving the data (AWS, Stripe, Postmark, etc.) |
| **Hosting Region & Safeguards** | Country/region + transfer mechanism (EU-only, SCCs, DPF) |

## Example SaaS ROPA

| # | Activity | Purpose | Data Categories | Legal Basis | Retention | Subprocessors | Region & Transfer |
|---|----------|---------|-----------------|-------------|-----------|---------------|-------------------|
| 1 | Account & Auth | Sign-in, MFA, session security | Name, email, hashed password, IP | Contract | Account life + 30d | Cloud host, Auth provider | EU / US (SCCs) |
| 2 | Core App Data | Store user workspaces & files | Uploaded files, comments | Contract | Account life + 30d | Cloud DB & S3 | EU / US (SCCs) |
| 3 | Subscriptions | Billing, invoices, tax | Email, billing address, tax ID, payment token | Contract / Legal | 7 years (tax law) | Stripe | US (DPF + SCCs) |
| 4 | Product Analytics | Measure usage & fix crashes | IP (truncated), device, events | Opt-in Consent | 180 days | Analytics tool | EU |
| 5 | Support | Resolve tickets | Name, email, messages | Contract / Legitimate Interest | 2 years | Helpdesk vendor | US (SCCs) |
| 6 | Security Logs | Detect abuse & intrusion | Login IP, user agent, audit trail | Legitimate Interest | 90 days | Log platform | EU / US (SCCs) |

## Controller vs. Processor

- **Controller**: You decide *why* and *how* personal data is processed (true for your own user accounts, billing, and marketing).
- **Processor**: You process data strictly on behalf of a business customer (common for B2B SaaS storing a customer's end-user data—requires you to offer a signed DPA to customers).

## Breach Notification Clock

If personal data is exposed, stolen, or accessed without authorization:
1. **Contain** the breach and preserve logs immediately.
2. **Assess** the risk to individuals (what data, how many people, encrypted or plaintext).
3. **Notify regulators within 72 hours** under EU/UK GDPR (and check US state, India DPDPA, or Australia timelines).
4. **Notify affected users** without undue delay if the breach poses high risk to them.

## Maintenance Cadence

Update your ROPA every **quarter**, and before launching any new feature, analytics SDK, AI integration, or third-party vendor.
