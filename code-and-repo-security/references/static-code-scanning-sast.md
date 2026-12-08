# Static Code Scanning (SAST)

## What It Does

Static code scanning checks your source code automatically for common security flaws before code is merged. It catches patterns such as SQL injection, cross-site scripting (XSS), command injection, weak cryptography, and unsafe `eval()` calls.

## Setting Up CodeQL on GitHub

1. Open your repository on GitHub.
2. Go to **Settings -> Code security** (or **Security -> Code scanning**).
3. Select **Set up -> Default** to enable CodeQL with zero manual config, or **Advanced** to commit a custom workflow at `.github/workflows/codeql.yml`.

### Example custom workflow

```yaml
name: "CodeQL Scan"
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  schedule:
    - cron: "0 6 * * 1" # Weekly Monday scan

jobs:
  analyze:
    runs-on: ubuntu-latest
    permissions:
      actions: read
      contents: read
      security-events: write
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript-typescript, python
      - uses: github/codeql-action/autobuild@v3
      - uses: github/codeql-action/analyze@v3
```

## Other Scanners (All Code Hosts)

If you use GitLab, Bitbucket, Azure DevOps, or want extra coverage alongside CodeQL, run language-specific scanners in CI and export SARIF reports:

- **Semgrep**: Fast, multi-language rules for OWASP Top 10 and custom business rules.
- **Bandit**: Python security linter.
- **gosec**: Go security checker.
- **ESLint (`eslint-plugin-security`)**: JavaScript and TypeScript checks.
- **Trivy / Checkov**: Infrastructure-as-code (Terraform, Kubernetes, Dockerfiles) misconfiguration scanning.

## Handling Alerts

1. Open each alert and trace the data flow from source to sink.
2. **Real issue**: Fix it before merging the pull request.
3. **False positive**: Dismiss it only with a clear written reason so auditors can see why it was safe.
4. Never mute Critical or High rules globally just to make a build pass.
