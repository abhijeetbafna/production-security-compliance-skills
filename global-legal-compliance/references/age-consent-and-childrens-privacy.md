# Age Consent & Children's Privacy Guide

## Why This Matters

Collecting personal data from children or teens without proper age checks and parental permission carries some of the steepest penalties in global privacy law (US FTC COPPA fines, EU/UK GDPR fines, UK Children's Code enforcement, and India DPDPA penalties).

---

## 1. Digital Age of Consent by Country

Because age thresholds vary worldwide, build your age gate and consent logic around the strictest market you serve:

| Country / Law | Age Threshold | Core Requirement |
|---------------|---------------|------------------|
| **United States (COPPA)** | **Under 13** | Verifiable Parental Consent (VPC) required before collecting any personal data; no behavioral ads. |
| **EU / EEA (GDPR Art. 8)** | **13 to 16** (varies by country: 13 in DK/SE/BE; 14 in ES/AT/IT; 15 in FR/CZ; 16 in DE/NL/PL) | Parental consent required below the member state's threshold. |
| **United Kingdom (UK GDPR & Age Appropriate Design Code)** | **Under 13** (consent) / **Under 18** (design standards) | High-privacy defaults for all under-18s; no nudge techniques, profiling off by default, geolocation off by default. |
| **India (DPDPA)** | **Under 18** | Verifiable parental consent required for anyone under 18; strict ban on tracking, behavioral monitoring, and targeted ads aimed at children. |
| **Brazil (LGPD)** | **Under 12** (child) / **Under 18** (adolescent) | Specific parental consent for children under 12; best-interest standard for minors. |
| **Australia** | **Under 16 / Under 18** | Strict age-assurance rules for social platforms; Privacy Act requires capacity/parental consent for younger minors. |
| **Canada (PIPEDA / Quebec Law 25)** | **Under 14** (Quebec) / **Meaningful consent** | Parental consent required under 14 in Quebec. |

---

## 2. Engineering Rules for Age Gates & Youth Safety

1. **Use a neutral age gate**: Ask for full date of birth (or month/year) without hinting at the required age (do *not* write *"Are you 13 or older? [Yes/No]"*, which encourages kids to lie).
2. **Block repeat attempts**: Use a session/cookie flag so a user who enters an underage date cannot immediately hit Back and enter a fake adult birthday.
3. **Never store raw government IDs**: If your product requires strict age verification (e.g., 18+ content or financial/regulated services), use a certified third-party age-estimation or tokenized verification provider and store only a `verified: true` token—never raw passport or ID photos.
4. **High-privacy defaults for minors (UK Children's Code / EU DSA)**:
   - Profiles set to **private** by default.
   - **Targeted advertising and profiling turned off** by default.
   - **Geolocation sharing turned off** by default with clear visual indicators when active.
   - No manipulative "streaks," loot boxes, or dark-pattern nudges encouraging minors to weaken privacy settings.
5. **Verifiable Parental Consent (VPC)**: If you intentionally serve children under the age threshold, a simple checkbox is **not** enough. Use an approved VPC method (small credit card micro-charge, signed form, video check, or certified identity/parental-consent service) and let parents review or delete their child's data anytime.

---

## 3. Stop and Involve Legal Counsel If

- Your website, game, or app appeals to children or teens (cartoons, school tools, social features, gaming).
- You serve users in **India** or the **UK** and allow anyone under 18 to create an account.
- You run targeted ads, leaderboards, or public chat rooms on a product accessible to minors.
