# Compliance Roadmap & Framework Sequencing

## Core Strategy: Build Controls Once, Certify Many Times

Do not build separate security programs for SOC 2, ISO 27001, HIPAA, and GDPR. The underlying engineering controls—access control, encryption, audit logging, vulnerability scanning, vendor review, and incident response—overlap by roughly 65–75%. Build one clean control library and map evidence to multiple frameworks.

---

## Which Framework to Start With

| Business Profile | Priority Order |
|------------------|----------------|
| **US B2B SaaS** | SOC 2 Type I (months 0–6) -> SOC 2 Type II (months 6–18) -> ISO 27001 (months 18+) *(embed GDPR/CCPA from day 1 if serving consumers or EU/CA users)* |
| **EU B2B SaaS** | GDPR (day 1 legal requirement) -> ISO 27001 (months 3–12) -> SOC 2 Type II (months 12–24 for US expansion) |
| **HealthTech (US)** | HIPAA + BAA readiness (months 0–8) -> SOC 2 Type II (months 6–18) -> ISO 27001 |
| **Fintech / Payments** | PCI DSS 4.0 (use hosted checkout/tokenization for SAQ-A) + SOC 2 / ISO 27001 |
| **Government / Defense** | FedRAMP or CMMC (separate scoping and hosting boundary required) |

---

## Cross-Framework Control Mapping

| Control Area | SOC 2 | ISO 27001:2022 | HIPAA | GDPR |
|--------------|-------|----------------|-------|------|
| Identity & Access (IAM / MFA) | CC6 | A.5.15–A.5.18 | §164.312(a) | Art. 32 |
| Encryption (Transit & Rest) | CC6.7 | A.8.24 | §164.312(a)(2)(iv) | Art. 32 |
| Audit Logging & Monitoring | CC7.2 | A.8.15, A.8.17 | §164.312(b) | Art. 32 |
| Incident Response | CC7.3–CC7.5 | A.5.24–A.5.28 | §164.308(a)(6) | Art. 33–34 |
| Vendor Risk Management | CC9 | A.5.19–A.5.22 | §164.308(b) | Art. 28 |
| Risk Assessment | CC3 | Clause 6.1 | §164.308(a)(1) | Art. 32 |
| Change Management | CC8 | A.8.32 | §164.312(c) | Art. 25 |
| Business Continuity / Backups | A1 | A.5.29–A.5.30 | §164.308(a)(7) | Art. 32 |

---

## Typical Cost & Timeline Benchmarks

| Framework | Typical Timeline | Year 1 Estimate | Annual Maintenance |
|-----------|------------------|-----------------|--------------------|
| **SOC 2 Type I** | 3–6 months | \$40K–\$100K | \$45K–\$100K |
| **SOC 2 Type II** | 9–18 months | +\$30K–\$75K | Included in annual cycle |
| **ISO 27001:2022** | 9–18 months | \$55K–\$150K | \$10K–\$25K surveillance |
| **HIPAA** | 4–8 months | \$45K–\$130K | \$5K–\$15K |
| **GDPR Program** | 3–6 months | \$45K–\$130K | \$5K–\$15K |

---

## Shared Evidence Structure

Store audit evidence once and tag each artifact with the frameworks it satisfies:

```text
evidence/
├── access_control/
│   ├── iam_policy.md            [SOC2:CC6, ISO:A5.15, HIPAA:164.312a]
│   └── quarterly_access_review  [SOC2:CC6, ISO:A5.18, HIPAA:164.308a]
├── encryption/
│   └── kms_and_tls_config       [SOC2:CC6.7, ISO:A8.24, GDPR:Art32]
└── incident_response/
    ├── ir_plan.md               [SOC2:CC7, ISO:A5.24, GDPR:Art33]
    └── tabletop_exercise_log    [SOC2:CC7, ISO:A5.26, HIPAA:164.308a6]
```

## Automation Command Reference

```bash
python scripts/compliance_tracker.py                    # Summary across frameworks
python scripts/compliance_tracker.py --framework soc2   # Single framework detail
python scripts/compliance_tracker.py --gap-analysis     # Unstarted controls
python scripts/compliance_tracker.py --roadmap soc2,iso27001
python scripts/compliance_tracker.py --leverage         # Highest ROI controls
python scripts/compliance_tracker.py --csv controls.csv
```
