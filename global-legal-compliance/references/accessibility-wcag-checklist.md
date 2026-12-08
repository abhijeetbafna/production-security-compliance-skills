# Global Accessibility Checklist (WCAG 2.1 / 2.2 AA)

## Why It Is Required

Public websites, mobile apps, and SaaS interfaces are legally required to be accessible in major markets:
- **United States**: Americans with Disabilities Act (ADA) & Section 508 (government/education).
- **European Union**: European Accessibility Act (EAA, enforced since June 2025) & EN 301 549.
- **United Kingdom**: Equality Act 2010.
- **Canada**: Accessibility for Ontarians with Disabilities Act (AODA) & Accessible Canada Act.

Following **WCAG 2.1 / 2.2 Level AA** satisfies these standards in practice.

## Core Engineering Rules

### 1. Full keyboard operability
Every interactive control must work without a mouse:
- `Tab` / `Shift + Tab` moves through links, buttons, and inputs in a logical reading order.
- `Enter` activates links and buttons; `Space` activates buttons and toggles checkboxes.
- `Escape` closes modals, dropdowns, and tooltips—and returns focus to the trigger button.
- No "keyboard traps" where focus gets stuck inside a widget.

### 2. Semantic HTML over `<div>` soup
- Use `<button>` for actions, `<a href="...">` for navigation, and `<input>` / `<select>` / `<textarea>` for forms.
- Structure pages with `<header>`, `<nav>`, `<main>`, and `<footer>` landmarks and a single logical heading hierarchy (`<h1>` -> `<h2>` -> `<h3>`).

### 3. Visible focus indicators
Never write `outline: none` in CSS unless you replace it with a high-contrast `:focus-visible` ring so keyboard users always see where they are.

### 4. Color contrast and non-color cues
- **Normal text**: at least **4.5:1** contrast against background.
- **Large text** (18pt / 24px regular, or 14pt / 18.67px bold) and **UI icons/borders**: at least **3:1**.
- Never rely on color alone (e.g., red border) to show an error or status—pair it with text or an icon.

### 5. Accessible forms and labels
Every field needs a programmatic `<label for="id">`. Placeholders disappear when typing and do **not** count as labels. Link error messages with `aria-describedby` and announce dynamic updates with `aria-live="polite"`.

### 6. Images, language, and media
- Informative images: descriptive `alt` text (`alt="Monthly revenue rose 18%"`).
- Decorative images: `alt=""` so screen readers skip them.
- Declare page language: `<html lang="en">`.
- Prerecorded video needs synchronized captions; audio needs a transcript; avoid autoplaying media for more than 3 seconds without pause controls.

### 7. Touch targets and zoom (WCAG 2.2)
- Keep clickable/tappable targets at least **24×24 CSS pixels** (44×44 recommended on mobile).
- Ensure the layout remains usable at **200% browser zoom** and on 320px-wide screens without horizontal scrolling or overlapping text.

## Pre-Release Verification

1. Complete a full user flow (signup, main task, checkout/settings) using **only the keyboard**.
2. Run **axe DevTools**, **WAVE**, or **Lighthouse** and resolve all critical/serious issues.
3. Test key screens at **200% zoom**.
4. Spot-check with **NVDA** (Windows) or **VoiceOver** (macOS/iOS).
