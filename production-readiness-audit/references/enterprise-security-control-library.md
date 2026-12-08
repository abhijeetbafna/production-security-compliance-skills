# Enterprise Security & Privacy Control Library

Use these standard engineering and threat-modeling frameworks to design secure systems and demonstrate due diligence to enterprise customers and auditors.

## 1. OWASP Top 10 & ASVS Coverage

Verify every application against these core control areas:

| Category | Core Engineering Requirement |
|----------|------------------------------|
| **Access Control (A01)** | Deny by default; verify session, role, and `tenantId`/resource ownership on every server route |
| **Cryptography (A02)** | TLS 1.2+ in transit, AES-256-GCM at rest, Argon2id/bcrypt for passwords, managed KMS keys |
| **Injection (A03)** | Parameterized SQL/ORM queries, escaped output, allowlisted commands, strict input schemas |
| **Insecure Design (A04)** | Threat model major features before coding; design abuse-case protections |
| **Misconfiguration (A05)** | Harden cloud/container defaults, disable debug modes, enforce security headers (`CSP`, `HSTS`) |
| **Vulnerable Components (A06)** | Automated SCA scanning, pinned lock files, SBOMs, timely patching |
| **Authentication (A07)** | MFA for admins/sensitive accounts, rate-limited logins, secure `HttpOnly` cookies |
| **Software Integrity (A08)** | Signed releases, protected CI/CD pipelines, verified webhook HMAC signatures |
| **Logging & Monitoring (A09)** | Centralized tamper-resistant logs, real-time alerts, zero secrets/PII in logs |
| **SSRF (A10)** | Allowlist outbound domains, block private/metadata IPs (`169.254.169.254`) |

## 2. STRIDE Threat Modeling (Security)

Before building or auditing a major service, evaluate each component against STRIDE:
- **Spoofing**: Can an attacker impersonate a user or service? -> *MFA, signed JWTs/HMAC, mTLS.*
- **Tampering**: Can data in transit or storage be altered? -> *TLS, integrity checks, immutable audit logs.*
- **Repudiation**: Can a user deny performing a critical action? -> *Timestamped audit trails tied to `userId`.*
- **Information Disclosure**: Can unauthorized users read data? -> *Tenant isolation, encryption, DTO filtering.*
- **Denial of Service**: Can one user exhaust CPU, DB, or LLM quota? -> *Rate limits, timeouts, body-size caps.*
- **Elevation of Privilege**: Can a normal user reach admin functions? -> *Server-side RBAC on every endpoint.*

## 3. LINDDUN Threat Modeling (Privacy)

Evaluate personal data flows against privacy threats:
- **Linkability / Identifiability**: Can anonymized records be re-linked to a real person? -> *Pseudonymization, aggregation.*
- **Detectability**: Do login or reset errors reveal whether an email exists? -> *Generic auth responses.*
- **Disclosure / Unawareness**: Is data collected silently? -> *Just-in-time notices, opt-in consent, ROPA.*
- **Non-compliance**: Are deletion or export requests ignored? -> *Automated DSAR workflows.*

## 4. ISO 27001:2022 & SOC 2 Essentials

- **SOC 2 Trust Service Criteria**: *Security* (always required), plus optional *Availability*, *Processing Integrity*, *Confidentiality*, and *Privacy*.
- **ISO 27001 Annex A**: Covers Organizational (`A.5`), People (`A.6`), Physical (`A.7`), and Technological (`A.8`) controls—including Cloud Services (`A.5.23`) and Secure Coding (`A.8.28`).

## 5. PCI DSS 4.0 & HIPAA Highlights

- **PCI DSS 4.0 (Payments)**: Never store raw card numbers (PAN) or CVV. Use hosted payment fields/checkout (Stripe Checkout/Elements) to qualify for SAQ-A, enforce MFA, and run quarterly external scans if applicable.
- **HIPAA (US Healthcare ePHI)**: Requires Administrative safeguards (risk analysis, workforce training, signed **BAAs** with every vendor), Physical safeguards (device/workstation controls), and Technical safeguards (unique user IDs, auto-logoff, encryption, and audit logs).
