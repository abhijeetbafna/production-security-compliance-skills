---
name: code-and-repo-security
description: Repository and code security guide for websites, web apps, mobile apps, and SaaS products. Covers source host hardening, CI/CD pipeline safety, secret detection, dependency auditing, and manual code review. Works across GitHub, GitLab, Bitbucket, and Azure DevOps.
---

# Repository and Code Security Guide

## Purpose

This guide helps developers and auditors find and fix security flaws before code reaches production. It covers two main areas:

1. **Repository and pipeline controls** â€” automated checks and access rules on your code host (GitHub, GitLab, Bitbucket, Azure DevOps).
2. **Manual code and dependency review** â€” how to inspect source code, configuration files, and third-party libraries for real-world risks.

Use this guide before launching a new product, during pull request reviews, and whenever you add a dependency, API integration, or AI feature.

---

## Part 1: Repository and Pipeline Controls

Automated checks catch common mistakes before they are merged. Turn these on for every repository that holds application, infrastructure, or configuration code.

### Core controls to enable

| Control | What it prevents | Where to turn it on |
|---------|------------------|---------------------|
| Branch protection | Direct pushes to `main`, unreviewed merges, force pushes | All repositories |
| Secret scanning + push protection | Passwords, API keys, and certificates entering git history | All repositories |
| Dependency alerts + auto-updates | Shipping libraries with known security flaws | All repositories |
| Static code scanning (SAST) | Common code flaws like SQL injection or XSS | All repositories |
| Container and IaC scanning | Misconfigured Dockerfiles, Terraform, or cloud permissions | Cloud and containerized apps |
| Security policy (`SECURITY.md`) | Researchers posting bugs publicly because they cannot reach you | Public repositories |
| Private vulnerability reporting | Public bug reports exposing zero-day flaws | Public repositories |
| Security advisories | Uncoordinated disclosure of fixes to users | Public repositories and libraries |

### 1. Branch protection and access control

Never let anyone push straight to your production branch (`main` or `master`).

- Require at least one peer review before merging a pull request.
- Require automated tests and security scans to pass before merging.
- Turn off force-pushes and branch deletion on protected branches.
- Enforce two-factor authentication (2FA) for every person with repository access.
- Use `CODEOWNERS` so sensitive folders (authentication, billing, infrastructure) require review from senior engineers.
- Require signed commits (GPG/SSH) on protected branches, run `npm ci` / `--frozen-lockfile` in CI, use OIDC instead of long-lived cloud keys, and never attach persistent self-hosted CI runners to public repositories.

### 2. Secret scanning and push protection

Secret scanning watches for API keys, database passwords, and private keys.

- **Secret scanning** checks existing files and git history and alerts you if a key is found.
- **Push protection** blocks a `git push` if it detects a secret, stopping the leak before it happens.

If a secret ever enters a repository:
1. Treat it as stolen right away.
2. Revoke and replace it in the service where it was created (AWS, Stripe, OpenAI, database, etc.).
3. Remove it from the code and load it from environment variables or a secrets manager.
4. Scrub it from git history (`git-filter-repo` or BFG Repo-Cleaner), because deleting a file in a new commit leaves the secret in old commits.
5. Check provider audit logs to see if anyone used the leaked key.

See [references/secret-scanning-and-push-protection.md](references/secret-scanning-and-push-protection.md) and [references/secret-detection-patterns.md](references/secret-detection-patterns.md).

### 3. Dependency and supply-chain alerts

Most modern apps rely on hundreds of third-party packages. Turn on Dependabot (or Renovate) so you learn about vulnerable packages immediately.

- Commit lock files (`package-lock.json`, `pnpm-lock.yaml`, `poetry.lock`, `go.sum`, `Cargo.lock`) so every build uses exact, verified versions.
- Fix Critical dependency flaws within 24â€“72 hours, High within 7 days, Medium within 30 days, and Low in the next release cycle.
- Watch out for typosquatting (names one letter off from popular packages) and dependency confusion (internal package names claimed on public registries).

See [references/dependency-scanning-and-updates.md](references/dependency-scanning-and-updates.md) and [references/vulnerable-packages-and-supply-chain.md](references/vulnerable-packages-and-supply-chain.md).

### 4. Automated code scanning (SAST)

Code scanning inspects source files on every pull request for injection flaws, unsafe cryptography, and broken auth checks.

- Enable CodeQL on GitHub or use Semgrep, Bandit (Python), gosec (Go), or ESLint security plugins.
- Upload results in SARIF format so alerts appear directly on pull requests.
- Block merges on Critical and High findings. Only dismiss an alert as a false positive with a written explanation.

See [references/static-code-scanning-sast.md](references/static-code-scanning-sast.md).

### 5. Security policy, advisories, and private reporting

For public repositories or open-source libraries:
- Add a `SECURITY.md` file explaining supported versions, how to contact you, and your response timeline (for example, 48 hours). See [references/security-policy-template.md](references/security-policy-template.md).
- Turn on Private Vulnerability Reporting so researchers can report bugs privately. See [references/private-vulnerability-reporting.md](references/private-vulnerability-reporting.md).
- Use Security Advisories to patch issues in a private branch before publishing details. See [references/security-advisories.md](references/security-advisories.md).

---

## Part 2: Manual Code Security Review Workflow

Automated scanners miss business logic flaws, missing permission checks, and multi-file data flows. Follow these steps in order during a security review.

### Step 1: Auto-detect stack, scope (`N/A` rules), and uncovered risks

- Automatically inspect the repository first (folder structure, `package.json`, `requirements.txt`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pom.xml`, `Gemfile`, `Dockerfile`, CI workflows, routes, and client code) to determine what the project **actually uses** (REST, GraphQL, WebSockets, JWT/sessions, SQL/NoSQL DB, Docker/Terraform, AI/LLM, mobile/extension, or local-first browser storage).
- **Automatic `N/A` filtering**: Do not guess or ask the user manually when the code makes it clear. Automatically skip checks for technologies absent from the codebase and mark them **N/A** with a brief reason (e.g., *"N/A — no Dockerfile or WebSocket handlers found"*).
- **Beyond-the-checklist discovery**: If the codebase uses a specialized protocol, architecture, or third-party integration not explicitly covered in this skill (for example, WebRTC media servers, payment hardware SDKs, or custom binary parsers), proactively flag those risks and suggest concrete safeguards in your report.

### Step 2: Audit dependencies and build files

- Run the ecosystem audit tool (`npm audit`, `pip-audit`, `govulncheck`, `cargo audit`, `bundle audit`, or `trivy fs .`).
- Flag abandoned packages (no updates in 2+ years with open issues), unknown publishers, and packages with `postinstall` scripts that run shell commands.
- Check `Dockerfile`, `docker-compose.yml`, Terraform, and CI workflows for running as `root`, overly broad IAM permissions (`*`), or unpinned base images.

### Step 3: Search for leaked secrets and sensitive files

- Scan source code, config files, tests, and CI workflows for hardcoded keys, passwords, and connection strings.
- Verify `.gitignore` blocks `.env*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `id_rsa`, `credentials.json`, and `service-account.json`.
- Check that browser-bundled frontend code (`NEXT_PUBLIC_*`, `VITE_*`, `REACT_APP_*`) never holds private server keys.

### Step 4: Inspect code for high-risk flaw categories

Read how data flows rather than relying only on text search. Check these areas (detailed examples in [references/vulnerability-categories.md](references/vulnerability-categories.md) and [references/language-security-patterns.md](references/language-security-patterns.md)):

- **Injection**: SQL/NoSQL injection, Cross-Site Scripting (XSS), command injection, template injection (SSTI), and XML external entities (XXE).
- **Access control & SaaS multi-tenancy**: Missing login checks, Broken Object-Level Authorization (IDOR/BOLA), missing role checks on admin routes, and missing tenant ID filters in multi-tenant databases or caches.
- **Authentication & sessions**: Weak JWT verification (`alg: none`, missing `exp`, weak secrets), OAuth/OIDC `state`/PKCE/`email_verified` gaps, SAML signature wrapping, password reset flaws, storing tokens in `localStorage`, and missing CSRF protection. See [references/auth-and-access-control.md](references/auth-and-access-control.md).
- **Network & server-side**: SSRF (fetching user-supplied URLs without blocking `127.0.0.1`, `10.0.0.0/8`, `169.254.169.254`), open redirects, missing webhook HMAC signature checks, and missing CORS restrictions (`origin: *` with credentials).
- **Files & uploads**: Path traversal (`../`), trusting file extensions instead of magic bytes, serving user-uploaded SVGs or HTML from the main domain.
- **Cryptography & randomness**: MD5, SHA-1, DES, RC4, AES-ECB, or `Math.random()` / `Date.now()` used for tokens or password resets.
- **Data exposure & headers**: Passwords, tokens, or personal data in logs; stack traces returned to users; overly broad API responses; missing security headers (`HSTS`, `CSP`, `X-Content-Type-Options`, `X-Frame-Options`).
- **Business logic & availability**: Race conditions in balance/quota checks, missing rate limits on login/OTP/password reset/AI endpoints, and unbounded request body sizes.
- **AI / LLM features**: Prompt injection, passing untrusted model output straight into SQL/shell/HTML, or sending sensitive customer data to external models without safeguards.
- **Mobile, Desktop & Browser Extensions**: Hardcoded keys in binaries, insecure local storage, unvalidated deep links, Electron `nodeIntegration`, and overly broad extension permissions. See [references/client-app-security.md](references/client-app-security.md).
- **Local-First & Browser-Only Apps (No Backend DB)**: Strict CSP/SRI (since XSS exposes the entire `IndexedDB`/`localStorage`), zero frontend API keys, client-side Web Crypto encryption, safe JSON/CSV import/export, and Service Worker/WebRTC safety. See [references/local-first-browser-security.md](references/local-first-browser-security.md).
- **CI/CD, Cloud, Containers & Modern APIs**: Pinned GitHub Actions SHAs, `pull_request_target` safety, private storage buckets/DB ports, non-root Dockerfiles, and GraphQL/WebSocket limits. See [references/cicd-cloud-api-security.md](references/cicd-cloud-api-security.md).
- **Prototype Pollution, ReDoS & Serverless State**: Blocking `__proto__`/`constructor` on JSON merges, avoiding catastrophic regex backtracking, and never storing per-request `userId`/`tenantId` in module-scope serverless variables.

### Step 5: Trace data across files

Many serious bugs span multiple files. Follow user input from the route handler, through validation and helper services, all the way to the database query, file write, external HTTP call, or HTML template.

### Step 6: Verify exploitability and assign confidence

Before reporting a flaw, check:
- Does middleware or a framework guard already stop this?
- Is there an actual path from user input to the dangerous sink?

Assign a confidence level: **High** (clear, directly exploitable), **Medium** (likely real, depends on runtime setup), or **Low** (suspicious pattern, needs manual check).

### Step 7: Write the security report

Use the structured format in [references/security-audit-report-template.md](references/security-audit-report-template.md). Include:
1. Summary counts by severity (Critical, High, Medium, Low, Info).
2. Detailed findings grouped by category with file path, line number, risk, and fix.
3. Vulnerable dependencies and exposed secrets.
4. Proposed code patches for Critical and High findings (for review only â€” never apply changes silently without approval).

---

## Severity Guide

| Level | Meaning | Target Fix Time |
|-------|---------|-----------------|
| **Critical** | Directly exploitable now; likely to cause a data breach or full system compromise | 24â€“72 hours |
| **High** | Serious flaw with a clear exploit path (e.g., XSS, leaked key, broken access control) | 7 days |
| **Medium** | Exploitable under specific conditions or chained with another bug | 30 days |
| **Low** | Weakens defense-in-depth (e.g., missing headers, verbose errors) | Next release |
| **Info** | Observation or hardening suggestion without direct exploit risk | Backlog |

---

## Stop and Escalate Immediately

Stop the release and notify security or legal leadership if you find:
- Any live secret or private key committed to git history.
- An unfixed Critical or High vulnerability on a public-facing endpoint.
- Personal data, payment details, or passwords written to application logs.
- Cross-tenant data leakage in a multi-tenant SaaS application.
- A report from an outside security researcher about an active flaw.

---

## Automation Script (`scripts/`)

Run a fast, zero-dependency local scan before manual review:

```bash
python scripts/security_quick_scan.py [project_path] [--json]
```
