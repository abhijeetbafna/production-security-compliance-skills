# Local-First & Browser-Only App Security and Compliance

This guide covers applications that have **no backend database** and run entirely in the browser—such as static web apps, PWAs, offline tools, and local-first apps storing data in `IndexedDB`, `localStorage`, `OPFS`, or WASM SQLite.

---

## 1. Security Risks Specific to Browser-Only Apps

### 1.1 XSS Means Total Database Compromise
In a local-first app, the user's entire database lives inside the browser origin (`IndexedDB` / `localStorage` / `OPFS`). Any Cross-Site Scripting (XSS) flaw or compromised third-party script can read or wipe everything.
- **Strict Content Security Policy (CSP)**: Block inline scripts (`script-src 'self'`), disallow `unsafe-eval` (unless specifically required by WebAssembly via `'wasm-unsafe-eval'`), and restrict `connect-src` to only known APIs.
- **Subresource Integrity (SRI)**: If loading scripts or styles from a CDN, always include `integrity="sha384-..."` and `crossorigin="anonymous"`, or bundle dependencies locally.
- **Never render raw HTML/Markdown**: Sanitize user-entered or imported text with DOMPurify before rendering.

### 1.2 Never Ship Private API Keys in Frontend Code
Static sites cannot keep a secret. Anything in `VITE_*`, `NEXT_PUBLIC_*`, or `REACT_APP_*` is visible to every visitor in DevTools.
- **If calling paid APIs (OpenAI, Anthropic, etc.)**: Either use **BYOK (Bring Your Own Key)** where the user pastes their own key into local storage (with a clear warning), or route calls through a thin serverless edge proxy with rate limiting and authentication.

### 1.3 Shared-Device Privacy & Local Encryption
`localStorage` and `IndexedDB` persist unencrypted on disk and can be read by anyone sharing the same OS user or browser profile.
- For sensitive data (notes, finance, health, private keys), offer optional **client-side encryption** using the browser's **Web Crypto API** (`PBKDF2` key derivation + `AES-GCM`).
- Provide a prominent **"Clear All Local Data"** button so users on shared devices can wipe `IndexedDB`, `localStorage`, caches, and Service Workers cleanly.
- Never store sensitive session tokens or API keys in `localStorage` if a backend exists; use `HttpOnly` cookies instead.

### 1.4 Safe Import / Export & File Parsing
Local-first apps often import JSON, CSV, or Markdown files from the user's disk:
- **Prototype pollution**: Validate imported JSON with a schema (such as Zod) and strip `__proto__`, `constructor`, and `prototype` keys.
- **CSV formula injection**: Prefix exported cells starting with `=`, `+`, `-`, `@`, or `\t` with a single quote (`'`) so opening the file in Excel/Sheets cannot run formulas.

### 1.5 Service Workers, Offline Caching & P2P Sync
- Serve Service Workers over **HTTPS** only, keep their scope tight, and never cache sensitive third-party API responses unless explicitly intended.
- **P2P / CRDT Sync (WebRTC / Relays)**: Encrypt synced payloads end-to-end (E2EE) so relay servers cannot read user data, authenticate peers before syncing, and note in your Privacy Policy that WebRTC peer connections can expose IP addresses.

---

## 2. Legal & Compliance Rules (Even Without a Backend DB)

Having **no database** reduces your server-side breach liability, **but it does not exempt you from law**:

| Requirement | Why It Still Applies | What to Do |
|-------------|----------------------|------------|
| **Privacy Policy** | Your static host/CDN (Vercel, Cloudflare, GitHub Pages) still logs visitor **IP addresses**, and your app may load external fonts or analytics. | Publish a short, honest Privacy Policy explaining that app data stays local in the browser and listing any hosting/analytics/CDN providers. |
| **Cookies & Trackers** | Using Google Analytics, PostHog, or ad pixels still triggers EU/UK/global cookie consent and GPC rules. | Use privacy-friendly cookieless analytics or gate trackers behind an opt-in banner; honor `navigator.globalPrivacyControl`. |
| **User Data Rights** | Users still expect portability and deletion. | Include one-click **Export Data (JSON/CSV)** and **Delete All Local Data** buttons in Settings. |
| **Accessibility** | ADA (US), EAA (EU), and UK Equality Act apply to **all** public web apps, static or dynamic. | Pass WCAG 2.1/2.2 Level AA checks (keyboard, contrast, labels, alt text). |
| **Open-Source Licenses** | Bundled npm packages and WASM modules still carry MIT/Apache/GPL/AGPL terms. | Run license checks and publish third-party copyright notices. |
| **Terms & AI Notices** | Required if you charge for access, offer templates/tools, or call client-side/BYOK AI models. | Link Terms of Service and label AI-generated outputs clearly. |

---

## 3. Pre-Launch Quick Check for Local-First Apps

- [ ] Strict CSP and SRI configured; zero private API keys in frontend bundle
- [ ] Imported JSON/CSV validated and sanitized; exported CSVs protected against formula injection
- [ ] One-click **Export All Data** and **Wipe Local Data** buttons work cleanly
- [ ] Privacy Policy states clearly what stays on-device vs. what hosting/CDNs/analytics see
- [ ] No analytics/ad trackers load before consent in opt-in regions
- [ ] WCAG 2.1/2.2 AA accessibility and open-source license notices verified
