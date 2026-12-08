# Consent, Cookies, and Tracking Engineering Guide

## Why This Matters

Cookie banners are not just UI decoration. Under the **EU ePrivacy Directive & GDPR**, **UK PECR**, **Brazil LGPD**, **Quebec Law 25**, and **California CCPA/CPRA**, loading analytics or ad trackers before permission—or ignoring browser opt-out signals—triggers automatic fines.

---

## 1. Cookie & Tracker Categories

| Category | Examples | Consent Rule |
|----------|----------|--------------|
| **Strictly Necessary** | Login session, CSRF token, shopping cart, load balancer, consent preference cookie | Allowed without opt-in |
| **Preferences / Functional** | Language, theme, region selector | Opt-in in EU/UK if persistent cross-session tracking |
| **Analytics / Performance** | Google Analytics, Mixpanel, PostHog, Hotjar, Sentry session replay | **Opt-in required** in EU, UK, Brazil, Quebec (unless strictly anonymized first-party) |
| **Marketing / Advertising** | Meta Pixel, Google Ads, TikTok Pixel, LinkedIn Insight, retargeting | **Opt-in required** (EU/UK/etc.); **Opt-out / GPC** required in US states |

---

## 2. Engineering Rules for Consent Banners

1. **Block scripts until consent is granted**: Never load analytics or ad `<script>` tags on initial page load in opt-in regions. Gate them behind your Consent Management Platform (CMP) or Google Consent Mode v2 (`analytics_storage: 'denied'`, `ad_storage: 'denied'` by default).
2. **No dark patterns**: "Accept All" and "Reject All" (or "Essential Only") must have equal visual weight, button size, and click depth—never hide "Reject" inside a secondary settings modal.
3. **Granular toggles**: Let users turn Analytics and Marketing on or off independently.
4. **Easy withdrawal**: Put a persistent **"Cookie Settings"** link in your website footer so users can change their mind anytime.
5. **Honor Global Privacy Control (GPC)**:
   - Check the HTTP request header `Sec-GPC: 1` on the server and `navigator.globalPrivacyControl === true` in the browser.
   - When detected, automatically treat the user as opted out of data sale, sharing, and targeted advertising without forcing them to click a banner.
6. **Log proof of consent (Consent Receipts)**:
   Store an audit record whenever a user grants or changes consent:
   - Anonymous consent ID (or `userId` if logged in)
   - Timestamp (UTC)
   - Privacy/Cookie Policy version
   - Exact categories accepted/rejected
   - Country/region detected

---

## 3. Marketing Email & SMS Consent

- **Never pre-check** newsletter or promotional checkboxes at signup or checkout.
- Keep **transactional emails** (password resets, receipts, security alerts) strictly separate from **marketing emails**.
- **Canada (CASL) & EU/UK (GDPR/PECR)**: Require explicit opt-in before sending promotional emails or SMS.
- **Every marketing message** must include your physical postal address and a working **one-click unsubscribe** link that takes effect immediately.

---

## 4. Mobile App Tracking (iOS & Android)

- **Apple App Tracking Transparency (ATT)**: Display Apple's native ATT prompt before reading the IDFA or sharing user/device data with ad networks or data brokers.
- **App Store Privacy Labels / Google Play Data Safety**: Audit every third-party SDK (Firebase, Sentry, AdMob, Amplitude) so your store disclosures match what the SDKs actually collect.
- **In-app account deletion**: Both Apple and Google require apps that support account creation to offer an in-app account deletion flow.

---

## 5. Third-Party Fonts, CDNs & Embedded Media (IP-Leak Rules)

Loading external assets on initial page load automatically sends the visitor's IP address to third-party servers before they grant consent:

- **Self-host web fonts**: Avoid loading `fonts.googleapis.com` or `use.typekit.net` directly from third-party CDNs in EU/UK markets. Bundle `.woff2` font files locally (for example, using `@fontsource` or `next/font`) so zero external requests leave your domain.
- **Gate third-party embeds behind consent**: Embedded YouTube/Vimeo players, Google Maps, social widgets, and reCAPTCHA scripts set tracking cookies and transmit visitor IPs on load. Use a **"Click to load"** placeholder until consent is granted (or privacy-enhanced modes like `youtube-nocookie.com` after consent).
