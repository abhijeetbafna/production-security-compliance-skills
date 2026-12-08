# CI/CD, Cloud Infrastructure, and Modern API Security

This reference covers three high-impact areas often missed in standard code reviews: **CI/CD pipeline attacks**, **cloud/container misconfigurations**, and **GraphQL/WebSocket APIs**.

---

## 1. CI/CD & GitHub Actions Security

A compromised build pipeline can steal production deployment keys and push malicious code straight to users.

- **Pin third-party Actions to full commit SHAs**: Instead of `uses: actions/checkout@v4` or `@main`, pin to a specific commit hash (`uses: actions/checkout@<40-char-sha>`) so a compromised upstream tag cannot inject code into your build.
- **Least-privilege `GITHUB_TOKEN`**: Set `permissions: contents: read` at the workflow top level and grant write permissions only to the specific job that needs them.
- **Avoid `pull_request_target` with untrusted code**: Never check out and run code from a forked pull request inside a `pull_request_target` workflow—that workflow has access to your repository secrets.
- **Do not interpolate untrusted strings in `run:`**: Never write `run: echo "${{ github.event.pull_request.title }}"` directly in bash; pass it via an environment variable (`env:`) to prevent shell injection.
- **Use OIDC instead of static cloud keys**: Configure OpenID Connect (OIDC) federation for AWS, GCP, or Azure deployments so CI uses short-lived tokens instead of stored `AWS_SECRET_ACCESS_KEY` secrets.
- **Immutable installs & signed artifacts**: Run `npm ci` / `--frozen-lockfile` in CI so dependencies cannot drift, require signed commits (GPG/SSH) on protected branches, and sign release containers/artifacts (e.g., Cosign/SLSA provenance).
- **Never use self-hosted runners on public repos**: Persistent self-hosted runners can be compromised by untrusted forked pull requests and retain malware between runs.

---

## 2. Cloud, Container, and IaC Misconfigurations

Run `trivy`, `checkov`, or `tfsec` on Dockerfiles, Terraform, and Kubernetes manifests before deploying.

| Risk | What to Check | Safe Standard |
|------|---------------|---------------|
| **Public storage buckets** | S3, GCS, or Azure Blob buckets set to public read/list | Block all public access by default; serve assets via signed URLs or CDN |
| **Exposed admin/DB ports** | Security groups allowing `0.0.0.0/0` on SSH (`22`), RDP (`3389`), Postgres (`5432`), MySQL (`3306`), or Redis (`6379`) | Restrict to private VPC/VPN or allowlisted IPs |
| **Overly broad IAM** | `"Action": "*"` or `"Resource": "*"` in IAM policies | Grant least-privilege permissions to specific resources only |
| **Unencrypted storage** | Unencrypted RDS/DB volumes, snapshots, or object buckets | Enable encryption at rest with KMS |
| **Unsafe Dockerfiles** | `FROM node:latest` or running as `root` inside the container | Pin exact version/digest and add a non-root `USER` |

---

## 3. GraphQL & WebSocket API Security

### GraphQL
- **Disable introspection in production** (unless your API is intentionally public) so attackers cannot map your entire schema in one query.
- **Enforce query depth and complexity limits** to stop deeply nested or batched queries (`{ user { friends { friends { ... } } } }`) from crashing your database.
- **Authorize every field and resolver**, not just the top-level query, and return generic errors instead of stack traces.

### WebSockets & Real-Time Channels
- **Check the `Origin` header** during the WebSocket handshake to prevent Cross-Site WebSocket Hijacking (CSWH).
- **Authenticate on connect and re-verify permissions per message/channel** (for example, check that the user belongs to `tenantId` before subscribing them to a room).
- **Rate-limit incoming messages and cap payload sizes** to prevent memory exhaustion.
