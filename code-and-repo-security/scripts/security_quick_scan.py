#!/usr/bin/env python3
"""
Code & Repo Security Quick Scanner
Scans a local project directory for exposed secret files, hardcoded key patterns,
and high-risk code sinks using only the Python standard library.

Usage:
  python security_quick_scan.py [path] [--json]
"""

import argparse
import json
import os
import re
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".venv", "venv",
    "__pycache__", "target", "vendor", ".cache", "coverage"
}

SENSITIVE_FILENAMES = {
    ".env", ".env.local", ".env.production", ".env.staging",
    "id_rsa", "id_ed25519", "credentials.json", "service-account.json",
    "gcp-key.json", "secrets.yaml", "secrets.json"
}

SENSITIVE_EXTENSIONS = {".pem", ".key", ".p12", ".pfx"}

SECRET_PATTERNS = [
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Stripe Live Key", re.compile(r"(?:sk|rk)_live_[0-9a-zA-Z]{16,}")),
    ("GitHub Token", re.compile(r"(?:ghp|gho|ghu|ghs|ghr)_[0-9A-Za-z]{20,}")),
    ("Anthropic Key", re.compile(r"sk-ant-[0-9A-Za-z\-_]{20,}")),
    ("Google API Key", re.compile(r"AIza[0-9A-Za-z\-_]{35}")),
    ("Private Key Header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----")),
]

CODE_PATTERNS = [
    ("Dangerous eval()", re.compile(r"\beval\s*\(")),
    ("Shell exec / shell=True", re.compile(r"(?:child_process\.exec\s*\(|shell\s*=\s*True)")),
    ("Raw HTML injection (dangerouslySetInnerHTML / v-html)", re.compile(r"(?:dangerouslySetInnerHTML|v-html)")),
    ("TLS verification disabled", re.compile(r"(?:InsecureSkipVerify\s*:\s*true|verify\s*=\s*False)")),
]

TEXT_EXTENSIONS = {
    ".js", ".jsx", ".ts", ".tsx", ".py", ".go", ".rb", ".java", ".php",
    ".rs", ".yml", ".yaml", ".json", ".toml", ".env", ".tf", ".sh"
}


def scan_directory(target: Path) -> dict:
    """Scan target directory and return structured findings."""
    sensitive_files = []
    secrets = []
    code_hits = []

    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fname in files:
            fpath = Path(root) / fname
            rel = str(fpath.relative_to(target))

            if fname in SENSITIVE_FILENAMES or fpath.suffix.lower() in SENSITIVE_EXTENSIONS:
                sensitive_files.append(rel)

            if fpath.suffix.lower() not in TEXT_EXTENSIONS and fname not in SENSITIVE_FILENAMES:
                continue

            try:
                text = fpath.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue

            for idx, line in enumerate(text.splitlines(), start=1):
                for label, pat in SECRET_PATTERNS:
                    if pat.search(line):
                        secrets.append({"file": rel, "line": idx, "type": label})
                for label, pat in CODE_PATTERNS:
                    if pat.search(line):
                        code_hits.append({"file": rel, "line": idx, "pattern": label})

    return {
        "target": str(target),
        "sensitive_files": sensitive_files,
        "secret_matches": secrets,
        "code_pattern_hits": code_hits,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Quick security scan for secrets and risky code patterns.")
    parser.add_argument("path", nargs="?", default=".", help="Directory to scan (default: current directory)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    results = scan_directory(Path(args.path).resolve())

    if args.json:
        print(json.dumps(results, indent=2))
        return

    print(f"Security Quick Scan: {results['target']}")
    print(f"  Sensitive files found : {len(results['sensitive_files'])}")
    for item in results["sensitive_files"][:20]:
        print(f"    - {item}")
    print(f"  Secret pattern hits   : {len(results['secret_matches'])}")
    for hit in results["secret_matches"][:20]:
        print(f"    - {hit['file']}:{hit['line']} ({hit['type']})")
    print(f"  Risky code patterns   : {len(results['code_pattern_hits'])}")
    for hit in results["code_pattern_hits"][:20]:
        print(f"    - {hit['file']}:{hit['line']} ({hit['pattern']})")


if __name__ == "__main__":
    main()
