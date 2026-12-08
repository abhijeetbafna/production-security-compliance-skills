# Dependency Scanning and Automated Updates

## Why It Matters

Your application ships with all the code inside its third-party libraries. A flaw in a single transitive dependency can expose your entire server or user base. Automated tools watch your manifest and lock files and alert you when a known vulnerability (CVE) is published.

## Enabling Dependabot on GitHub

1. Go to **Settings -> Code security** in your repository.
2. Enable **Dependabot alerts** and **Dependabot security updates**.
3. Commit a `.github/dependabot.yml` file to schedule regular checks:

```yaml
version: 2
updates:
  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "daily"
    open-pull-requests-limit: 10
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
```

*Note: Keep `github-actions` (or GitLab/CI runners) updated too—compromised CI actions can steal deployment secrets.*

## Tools for Other Platforms and Local Audits

- **GitLab / Bitbucket / Azure DevOps**: Enable built-in Dependency Scanning or configure **Renovate** (`renovate.json`).
- **CLI checks**: Run `npm audit`, `pnpm audit`, `pip-audit`, `govulncheck ./...`, `cargo audit`, `bundle audit`, or `osv-scanner .` in your CI pipeline.

## Response Timelines

| Severity | Target Fix Window | Action |
|----------|-------------------|--------|
| **Critical** | 24–72 hours | Patch and deploy immediately |
| **High** | 7 days | Prioritize in the current sprint |
| **Medium** | 30 days | Schedule for upcoming sprint |
| **Low** | Next release | Bundle with routine maintenance |

## Safe Update Checklist

1. Confirm whether your app actually calls the vulnerable function or package.
2. Upgrade to the patched version and regenerate the lock file (`package-lock.json`, `poetry.lock`, etc.).
3. Run your full automated test suite to catch breaking changes.
4. If no patch exists yet, check for a safer alternative package, restrict access with a WAF/config rule, and document a review date.
