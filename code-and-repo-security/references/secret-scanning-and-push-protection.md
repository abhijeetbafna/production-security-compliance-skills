# Secret Scanning and Push Protection

## Purpose

Secret scanning stops passwords, API keys, OAuth tokens, and private keys from living inside your codebase or git history.

## Two Layers of Defense

1. **Secret scanning**: Scans every commit and branch in your repository and alerts you to leaked credentials.
2. **Push protection**: Intercepts `git push` commands that contain a recognized secret and blocks them before they ever reach the server.

Enable both on every repository. On GitHub, go to **Settings -> Code security** and turn on **Secret scanning** and **Push protection**. On GitLab, enable **Secret Detection** in `.gitlab-ci.yml` and push rules.

## Local Prevention (Pre-Commit)

Catch secrets on the developer's machine before they are even committed:
- Install `gitleaks` or `trufflehog` as a pre-commit hook.
- Keep a strict `.gitignore` that excludes `.env`, `.env.*` (except `.env.example`), `*.pem`, `*.key`, `*.p12`, `*.pfx`, `id_rsa`, `id_ed25519`, `credentials.json`, and `service-account.json`.

## Incident Response: When a Secret Is Leaked

Deleting a secret in a new commit **does not** remove it—anyone with repo access (or public history) can still read the old commit.

Follow these steps in order:
1. **Assume compromise**: Treat the credential as stolen the moment it was pushed.
2. **Revoke and rotate**: Disable the old key in the provider dashboard (AWS, Stripe, OpenAI, database, etc.) and generate a new one.
3. **Move to a secrets manager**: Load the new key from environment variables or a cloud secrets manager (AWS Secrets Manager, GCP Secret Manager, Vault).
4. **Purge git history**: Rewrite history with `git-filter-repo` or BFG Repo-Cleaner, then force-push and ask teammates to re-clone.
5. **Audit access logs**: Check provider billing and access logs for unauthorized activity during the exposure window.
