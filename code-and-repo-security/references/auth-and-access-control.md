# Authentication & Authorization Deep-Dive

Use this reference when reviewing login flows, OAuth/SSO, password resets, sessions, roles, API keys, and multi-tenant access control. *(Skip sections for auth methods your app does not use and mark them **N/A**.)*

---

## 1. Password, Magic Link & Reset Flows

- **Password hashing**: Use **Argon2id** (preferred) or **bcrypt** (cost >= 12). Never use MD5, SHA-1, or plain SHA-256.
- **Password & reset tokens**: Generate with `crypto.randomBytes(32)` or `secrets.token_urlsafe(32)`, store only a **hash** of the token in the database, expire within **15–60 minutes**, and invalidate immediately after **one use**.
- **Session invalidation**: Rotate the session ID on login (prevents **session fixation**) and revoke all active sessions/refresh tokens whenever a user changes or resets their password.
- **No user enumeration**: Return the same generic response on login and password reset (*"If an account exists, we sent an email"*), with consistent response timing.

---

## 2. Sessions & JWTs

- **Cookies**: Set `HttpOnly`, `Secure`, `SameSite=Lax` (or `Strict`) on session cookies.
- **JWT verification**:
  - Always pass an explicit `algorithms` allowlist (`['HS256']` or `['RS256']`)—never accept `alg: none` or trust the token's own header to pick the verification method.
  - Validate `exp` (expiration), `iss` (issuer), and `aud` (audience).
  - Keep access tokens short-lived (5–15 minutes) and rotate refresh tokens on use.

---

## 3. OAuth 2.0, OIDC & Social Sign-In

- **Verify `state` and `nonce`**: Always generate a random, session-bound `state` parameter to block login CSRF, and use **PKCE** (`code_challenge` / `code_verifier`) for all public/mobile/SPA clients.
- **Strict `redirect_uri` matching**: Require exact URL matches—never allow wildcard redirects or open redirect parameters.
- **Verify `email_verified` before account linking**: Never auto-link a social login (e.g., GitHub/OAuth) to an existing account by email unless the provider confirms `email_verified === true`. Otherwise, an attacker can register an unverified email on a third-party provider and hijack the victim's account.

---

## 4. Enterprise SSO (SAML 2.0)

- **Validate XML signatures strictly**: Use a well-maintained SAML library, pin the IdP's public certificate, and guard against XML Signature Wrapping (XSW) where an unsigned assertion is injected alongside a signed one.
- **Enforce `InResponseTo` and timestamps** (`NotBefore` / `NotOnOrAfter`) to stop replay attacks.
- **Safe Just-In-Time (JIT) provisioning**: Never trust an unverified domain claim; map groups/roles safely so an IdP user cannot self-assign super-admin privileges.

---

## 5. Multi-Factor Authentication (MFA) & Passkeys

- Enforce MFA (TOTP, WebAuthn/Passkeys, or hardware keys) for admin dashboards and sensitive actions (billing changes, API key creation, data exports).
- Rate-limit OTP verification attempts (e.g., max 5 tries per 15 minutes) and invalidate codes after use.
- Store MFA backup/recovery codes **hashed** (never plaintext) and mark each code single-use.

---

## 6. Authorization (RBAC, ABAC & Multi-Tenancy)

- **Deny by default**: Every non-public endpoint, Server Action, GraphQL resolver, and WebSocket channel must check authentication and authorization on the server.
- **Prevent vertical privilege escalation**: Never let a user set `role: "admin"` or `isAdmin: true` via mass assignment in a signup or profile-update payload.
- **Prevent horizontal privilege escalation (IDOR / BOLA) & cross-tenant leaks**:
  - Derive `userId` and `tenantId` solely from the verified server session—never from `req.body` or query params.
  - Scope every database query, cache key, background job, and file-storage path by `tenantId`.
- **API keys**: Prefix keys clearly for secret scanning, store only a cryptographic hash in the database, enforce **least-privilege scopes** (read-only vs. write), and support expiration and instant revocation.
