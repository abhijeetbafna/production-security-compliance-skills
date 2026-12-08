# Code and Repository Security

Human-friendly index for this skill. See **[SKILL.md](SKILL.md)** for the full security review workflow, repository settings, and severity rules.

## Reference Guides

- **Authentication & Access Control**: [auth-and-access-control.md](references/auth-and-access-control.md)
- **Vulnerability Categories (OWASP, Multi-Tenancy, Webhooks, AI)**: [vulnerability-categories.md](references/vulnerability-categories.md)
- **Language & Framework Patterns**: [language-security-patterns.md](references/language-security-patterns.md)
- **CI/CD, Cloud, Containers & GraphQL/WebSockets**: [cicd-cloud-api-security.md](references/cicd-cloud-api-security.md)
- **Mobile, Desktop & Browser Extensions**: [client-app-security.md](references/client-app-security.md)
- **Local-First & Browser-Only Apps (No Backend DB)**: [local-first-browser-security.md](references/local-first-browser-security.md)
- **Secret Scanning & Push Protection**: [secret-scanning-and-push-protection.md](references/secret-scanning-and-push-protection.md)
- **Secret Detection Patterns**: [secret-detection-patterns.md](references/secret-detection-patterns.md)
- **Static Code Scanning (SAST)**: [static-code-scanning-sast.md](references/static-code-scanning-sast.md)
- **Dependency Scanning & Automated Updates**: [dependency-scanning-and-updates.md](references/dependency-scanning-and-updates.md)
- **Vulnerable Packages & Supply-Chain Watchlist**: [vulnerable-packages-and-supply-chain.md](references/vulnerable-packages-and-supply-chain.md)
- **Security Policy (`SECURITY.md`) Template**: [security-policy-template.md](references/security-policy-template.md)
- **Security Advisories**: [security-advisories.md](references/security-advisories.md)
- **Private Vulnerability Reporting**: [private-vulnerability-reporting.md](references/private-vulnerability-reporting.md)
- **Security Audit Report Template**: [security-audit-report-template.md](references/security-audit-report-template.md)

## Automation Scripts (`scripts/`)

- `scripts/security_quick_scan.py` — Scans a local project for exposed secret files, hardcoded key patterns, and risky code sinks (`--json` supported)
