# Data Residency, Localization, and Cross-Border Transfers

## What Data Residency Means

Data residency is about **which country's servers store and process your users' personal data**. Many countries restrict sending their residents' data across borders unless strong legal and technical safeguards are in place.

If you build a website, app, or SaaS product for global customers, ignoring data residency can block enterprise deals or violate national privacy laws.

---

## 1. Country Rules at a Glance

| Country / Region | Rule Summary | Practical Impact for Developers |
|------------------|--------------|---------------------------------|
| **EU / EEA (GDPR)** | Transfers outside the EEA require an adequacy decision (such as EU-US Data Privacy Framework), Standard Contractual Clauses (SCCs), or Binding Corporate Rules. | Enterprise EU buyers often demand **EU-only hosting** (`eu-central-1` / `eu-west-1`). |
| **United Kingdom (UK GDPR)** | Transfers outside the UK require UK adequacy or the **UK International Data Transfer Addendum (IDTA)**. | Same technical setup as EU; keep UK/EU transfer paperwork current. |
| **China (PIPL)** | Strict localization and security assessments for "important data" or large volumes of personal data leaving mainland China. | Do not route mainland China user data to US/EU servers without dedicated China legal review. |
| **India (DPDPA & RBI)** | The government can restrict transfers to specific countries; **Reserve Bank of India (RBI)** requires payment system data to be stored locally in India. | If you process local Indian payment rails, keep payment records in an India region (`ap-south-1`). |
| **Australia, Canada, Brazil, Singapore** | Cross-border transfers are allowed if you ensure comparable protection (contracts/DPAs) and disclose them in your Privacy Policy. | List hosting countries in your Privacy Policy and sign DPAs with all vendors. |
| **Sector Rules (Healthcare / Gov)** | US Gov (FedRAMP/ITAR) and some EU health/public-sector contracts require data to stay strictly inside national borders. | Use isolated single-region cloud accounts for regulated customers. |

---

## 2. Common Engineering Traps (Hidden Cross-Border Leaks)

Even if your main database sits in Europe, personal data often leaks across borders through side tools:

1. **Error tracking & logging**: Tools like Sentry, Datadog, or Logtail may default to US ingestion servers. Configure EU ingestion endpoints and scrub PII before sending events.
2. **AI / LLM APIs**: Sending EU customer support tickets or documents to a US-hosted model endpoint counts as a cross-border transfer. Use regional endpoints (e.g., Azure OpenAI EU or Bedrock EU) and zero-data-retention agreements.
3. **Email, SMS & support tools**: Helpdesks (Intercom, Zendesk) and email providers (SendGrid, Postmark) often process data in the US. Choose EU data-residency options or sign SCCs.
4. **Backups & CDN caches**: Make sure database snapshots, S3 replication, and CDN edge caches do not copy EU tenant data into non-approved regions.

---

## 3. How to Architect Multi-Region SaaS Safely

- **Pin each tenant to a home region**: Store `dataRegion` (e.g., `eu`, `us`, `apac`) on the organization/tenant record at signup and route all DB queries, file buckets, and background jobs to that region.
- **Keep encryption keys regional**: Use cloud KMS keys created inside the same region as the data (or Customer-Managed Keys / BYOK for enterprise tiers).
- **Document every region in your ROPA**: Record where primary data, backups, and logs live so enterprise security questionnaires are easy to answer.
