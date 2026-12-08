#!/usr/bin/env python3
"""
Global Legal & Compliance Quick Checker
Inspects a project directory for baseline legal files, third-party tracking/AI/payment
integrations, and basic HTML accessibility gaps using only the Python standard library.

Usage:
  python compliance_quick_check.py [path] [--json]
"""

import argparse
import json
import os
import re
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".venv", "venv",
    "__pycache__", "target", "vendor"
}

SDK_TRIGGERS = {
    "Payments / Billing (Tax, Cancellation, PCI)": re.compile(r"(?:stripe|paddle|lemonsqueezy|braintree|paypal)", re.I),
    "AI / LLM (AI Disclosure & Data Rules)": re.compile(r"(?:openai|anthropic|@google/genai|langchain|bedrock)", re.I),
    "Analytics / Ads (Cookie Consent & GPC)": re.compile(r"(?:gtag|google-analytics|posthog|mixpanel|amplitude|fbq|hotjar|segment)", re.I),
    "Error Monitoring (PII Scrubbing & Residency)": re.compile(r"(?:@sentry|sentry-sdk|bugsnag|datadog)", re.I),
    "Remote Font CDNs (Self-host .woff2 to avoid GDPR IP leak)": re.compile(r"(?:fonts\.googleapis\.com|fonts\.gstatic\.com|use\.typekit\.net)", re.I),
    "Third-Party Embeds (Gate YouTube/Maps/reCAPTCHA behind consent)": re.compile(r"(?:youtube\.com/embed|maps\.googleapis\.com|google\.com/recaptcha)", re.I),
}

IMG_NO_ALT = re.compile(r"<img\b(?![^>]*\balt=)[^>]*>", re.I)


def inspect_project(target: Path) -> dict:
    """Inspect target project for legal baselines and compliance triggers."""
    has_license = any((target / name).exists() for name in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"))
    has_security_md = (target / "SECURITY.md").exists() or (target / ".github" / "SECURITY.md").exists()

    detected_triggers = set()
    images_missing_alt = []
    html_missing_lang = []

    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fname in files:
            fpath = Path(root) / fname
            rel = str(fpath.relative_to(target))
            ext = fpath.suffix.lower()

            if fname in {"package.json", "requirements.txt", "pyproject.toml", "go.mod"} or ext in {".js", ".jsx", ".ts", ".tsx", ".py", ".html"}:
                try:
                    content = fpath.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    continue

                for label, pat in SDK_TRIGGERS.items():
                    if pat.search(content):
                        detected_triggers.add(label)

                if ext in {".html", ".jsx", ".tsx"}:
                    if "<html" in content.lower() and "lang=" not in content.lower():
                        html_missing_lang.append(rel)
                    if IMG_NO_ALT.search(content):
                        images_missing_alt.append(rel)

    return {
        "target": str(target),
        "has_license_file": has_license,
        "has_security_md": has_security_md,
        "compliance_triggers_detected": sorted(detected_triggers),
        "html_files_missing_lang": html_missing_lang,
        "files_with_img_missing_alt": images_missing_alt,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Quick legal & accessibility compliance check.")
    parser.add_argument("path", nargs="?", default=".", help="Project directory to check (default: current directory)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    results = inspect_project(Path(args.path).resolve())

    if args.json:
        print(json.dumps(results, indent=2))
        return

    print(f"Legal & Compliance Quick Check: {results['target']}")
    print(f"  LICENSE file present  : {'Yes' if results['has_license_file'] else 'No (check copyright/license)'}")
    print(f"  SECURITY.md present   : {'Yes' if results['has_security_md'] else 'No'}")
    print("  Compliance triggers   :")
    if results["compliance_triggers_detected"]:
        for t in results["compliance_triggers_detected"]:
            print(f"    - {t}")
    else:
        print("    - None detected")
    print(f"  HTML missing lang=    : {len(results['html_files_missing_lang'])}")
    print(f"  <img> missing alt=    : {len(results['files_with_img_missing_alt'])}")


if __name__ == "__main__":
    main()
