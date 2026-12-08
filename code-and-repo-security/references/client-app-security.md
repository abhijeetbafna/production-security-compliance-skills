# Mobile App, Desktop, and Browser Extension Security

Web security checklists often miss risks specific to **iOS/Android apps**, **desktop apps (Electron/Tauri)**, and **browser extensions**. Review these controls whenever you ship client-side software.

---

## 1. Mobile Apps (iOS & Android)

### Never trust the client binary
Anything shipped in an `.ipa` or `.apk` can be decompiled in minutes.
- **Zero private secrets**: Never embed private API keys, admin tokens, or database credentials in mobile code. Proxy privileged calls through your backend.
- **Server-side enforcement**: Always validate subscription status (Apple/Google receipt verification), feature flags, and permissions on your server—never rely on local flags.

### Local storage & device security
- Store auth tokens and sensitive keys in **iOS Keychain** or **Android Keystore** (`EncryptedSharedPreferences`)—never in plain `UserDefaults`, `SharedPreferences`, or unencrypted SQLite.
- Disable Android backup of sensitive files (`android:allowBackup="false"` or strict backup rules) and blur/hide app previews in the OS task switcher for banking/health apps.

### Network & deep-link security
- Enforce **HTTPS (TLS 1.2+)** everywhere (`NSAppTransportSecurity` on iOS, `usesCleartextTraffic="false"` on Android).
- For high-security apps (fintech, healthcare), implement **TLS certificate pinning** with a safe backup pin rotation strategy.
- **Deep links / Universal Links**: Validate parameters inside `myapp://` or `https://` links so an attacker cannot trigger sensitive actions (like password resets or payments) via a crafted link.
- **Android Components**: Set `android:exported="false"` on internal Activities, Services, and BroadcastReceivers that other apps should not invoke.

---

## 2. Desktop Apps (Electron / Tauri)

An XSS bug in a desktop app with Node/system access becomes **Remote Code Execution (RCE)** on the user's computer.

- **Electron hardening**:
  - Enable `contextIsolation: true` and `sandbox: true`.
  - Set `nodeIntegration: false`—never expose raw Node.js `fs` or `child_process` to web pages.
  - Expose only minimal, validated methods through `contextBridge` in the preload script.
  - Block navigation to untrusted external URLs (`will-navigate`) and open external links safely in the OS browser after validating `https://`.
- **Auto-updates**: Sign all installers and update packages with code-signing certificates and verify signatures before installing.

---

## 3. Browser Extensions (Chrome / Firefox / Edge)

- **Manifest V3**: Use Manifest V3 and request the **minimum `permissions` and `host_permissions`** needed (prefer `activeTab` over `<all_urls>`).
- **Strict CSP**: Never use `eval()`, remote-hosted scripts, or `innerHTML` with untrusted page data—content scripts run alongside hostile websites.
- **Message validation**: Verify `sender.id` and `sender.origin` in `chrome.runtime.onMessage` handlers before performing privileged background actions.
