# Secret Detection Patterns

Use this guide when auditing repositories, CI/CD configs, container files, and frontend bundles for exposed credentials.

## Recognized Token Formats

| Provider / Type | Pattern | Example Prefix |
|-----------------|---------|----------------|
| OpenAI API key | `sk-` or `sk-proj-` followed by alphanumeric characters | `sk-proj-...` |
| Anthropic API key | `sk-ant-` followed by 90+ characters | `sk-ant-...` |
| AWS Access Key ID | `AKIA` followed by 16 uppercase alphanumeric characters | `AKIAIOSFODNN7EXAMPLE` |
| GitHub token | `ghp_`, `gho_`, `ghu_`, `ghs_`, `ghr_`, or `github_pat_` | `ghp_...` |
| Stripe live key | `sk_live_` or `rk_live_` followed by 24+ characters | `sk_live_...` |
| Google / Firebase API key | `AIza` followed by 35 characters | `AIza...` |
| Slack token | `xoxb-`, `xoxp-`, or `xoxa-` | `xoxb-...` |
| SendGrid API key | `SG.` followed by two dot-separated segments | `SG....` |
| Twilio Account SID | `AC` followed by 32 hex characters | `AC...` |
| Private keys | PEM headers | `-----BEGIN ... PRIVATE KEY-----` |
| Database URIs | Credentials embedded in connection string | `postgresql://user:pass@host/db` |

## High-Entropy Strings

Not all secrets have a fixed prefix (for example, JWT signing secrets, webhook secrets, or custom API tokens). Flag strings that meet all three criteria:
- Longer than 20 characters
- Assigned to a variable named `secret`, `token`, `password`, `passwd`, `api_key`, `auth`, or `private_key`
- High randomness (Shannon entropy above 4.5 bits per character)

Ignore clear placeholders (`"your-api-key-here"`, `"<YOUR_KEY>"`, `"${API_KEY}"`, `"changeme"`), UUIDs, CSS/HTML blocks, and non-sensitive Base64 assets.

## Common Leak Locations Beyond Source Code

### Frontend environment variables
Variables prefixed with `NEXT_PUBLIC_`, `VITE_`, or `REACT_APP_` are compiled into public JavaScript bundles. Never store private API keys, database URLs, or admin secrets in them.

### CI/CD pipelines (GitHub Actions / GitLab CI)

```yaml
# UNSAFE
env:
  STRIPE_KEY: "sk_live_..."

# SAFE
env:
  STRIPE_KEY: ${{ secrets.STRIPE_KEY }}
```

Never `echo` secrets in workflow logs, and avoid passing untrusted pull-request titles or branch names directly into `run:` shell commands.

### Dockerfiles and Containers

```dockerfile
# UNSAFE — baked into image layers permanently
ENV DB_PASSWORD=mysecretpassword
ARG API_KEY=sk_live_123
```

Pass secrets at runtime via environment injection or mounted secret files, never in `ENV`, `ARG`, or `COPY .env`.

### Infrastructure as Code (Terraform / Pulumi)

Never hardcode passwords or access keys in `.tf` or `.tfvars` files committed to git. Reference a secrets manager data source or marked `sensitive` variables supplied at runtime, and encrypt remote state files (`.tfstate`).
