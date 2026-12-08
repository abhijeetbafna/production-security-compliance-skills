# Vulnerable Packages & Supply-Chain Watchlist

## Why Static Lists Are Not Enough

New CVEs are published every day. Treat the table below as a baseline watchlist, and **always** run automated Software Composition Analysis (SCA) in CI/CD and generate a Software Bill of Materials (SBOM) in CycloneDX or SPDX format.

### Automated SCA Commands

| Ecosystem | Audit Command | Lock File to Commit |
|-----------|---------------|---------------------|
| Node.js | `npm audit` / `pnpm audit` | `package-lock.json` / `pnpm-lock.yaml` |
| Python | `pip-audit` | `requirements.txt` (pinned) / `poetry.lock` |
| Go | `govulncheck ./...` | `go.sum` |
| Rust | `cargo audit` | `Cargo.lock` |
| Ruby | `bundle audit check --update` | `Gemfile.lock` |
| Java | OWASP Dependency-Check / Maven plugin | `pom.xml` / `gradle.lockfile` |
| Containers / Multi | `trivy fs .` / `osv-scanner .` | All lock files + `Dockerfile` |

## High-Profile Baseline Watchlist

| Ecosystem | Package | Minimum Safe Version | Primary Risk |
|-----------|---------|----------------------|--------------|
| npm | `lodash` | `4.17.21+` | Prototype pollution |
| npm | `axios` | `1.6.0+` | SSRF, CSRF/header leak |
| npm | `jsonwebtoken` | `9.0.0+` | Algorithm / key confusion |
| npm | `express` | `4.19.2+` | Open redirect |
| npm | `tar` | `6.1.9+` | Arbitrary file overwrite / path traversal |
| npm | `vm2` | **Do not use** | Sandbox escape (use `isolated-vm` or containers) |
| Python | `cryptography` | `41.0.0+` | OpenSSL memory/crypto flaws |
| Python | `PyYAML` | `6.0+` (use `safe_load`) | Arbitrary code execution |
| Python | `Pillow` | `10.0.1+` | Buffer overflows in image parsing |
| Python | `requests` | `2.31.0+` | Proxy credential leak |
| Python | `Jinja2` | `3.1.4+` | HTML attribute injection |
| Python | `Django` / `Flask` | Latest LTS / `3.0.3+` | Auth, XSS, and cookie flaws |
| Java | `log4j-core` | `2.17.1+` | Log4Shell remote code execution |
| Java | `jackson-databind` | `2.14.0+` | Unsafe deserialization |
| Java | `commons-text` | `1.10.0+` | Text4Shell remote code execution |
| Ruby | `rails` / `nokogiri` | `7.1.3+` / `1.16.2+` | XSS, XXE, ReDoS |

## Supply-Chain Red Flags

Flag any dependency during review if it shows these signs:
1. **Typosquatting**: Name is one character off from a popular library (for example, `1odash` or `reqeusts`).
2. **Dependency confusion**: Your private internal package name is not scoped (`@yourorg/pkg`) and could be registered on public npm/PyPI.
3. **Install scripts**: Packages running unexpected shell commands in `postinstall` or `setup.py`.
4. **Abandoned or transferred ownership**: No updates in 2+ years with open security bugs, or a sudden maintainer change.
5. **Low adoption in critical paths**: Tiny packages with very few weekly downloads handling auth, crypto, or payments.

## Remediation Steps

1. Upgrade to the patched version and regenerate the lock file.
2. Run tests to confirm no breaking API changes.
3. If no fix exists, replace the package or isolate it behind strict input validation until a patch is released.
