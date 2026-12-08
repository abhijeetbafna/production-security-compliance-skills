# Security Policy (`SECURITY.md`)

## Purpose

A `SECURITY.md` file tells customers and independent security researchers how to report a vulnerability privately instead of posting it in a public issue or on social media.

Place it in the root of your repository or inside `.github/SECURITY.md` (GitHub automatically displays it in the repository's **Security** tab).

## What to Include

1. **Supported versions**: Which releases currently receive security patches.
2. **Contact channel**: A dedicated email (such as `security@yourdomain.com`) or a link to your private reporting form. Include a PGP key if you accept encrypted reports.
3. **Response timeline**: How fast you will acknowledge the report (for example, within 48 hours) and provide an initial assessment (for example, within 5 business days).
4. **Coordinated disclosure**: A polite request not to publish details until a fix is released.
5. **Safe harbor**: A commitment not to pursue legal action against researchers who test in good faith, follow your rules, and avoid accessing or damaging user data.

## Template

```markdown
# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 2.x     | Yes       |
| 1.x     | Security fixes only |
| < 1.0   | No        |

## Reporting a Vulnerability

Please do not open a public issue for security bugs. Instead, email **security@example.com** (or use our repository's Private Vulnerability Reporting tab) with:
- A clear description of the issue and its impact
- Step-by-step reproduction instructions
- Affected versions or URLs

## Response Timeline

- **Acknowledgment**: Within 48 hours
- **Initial assessment**: Within 5 business days
- **Fix & disclosure**: Coordinated with you once a patch is ready

## Safe Harbor

We will not take legal action against security researchers who act in good faith, avoid accessing or modifying other users' data, do not disrupt our services, and follow this policy.
```

## Operational Checks

- Make sure someone actively monitors the security inbox every business day.
- Review and update `SECURITY.md` at least once a year or after major version releases.
