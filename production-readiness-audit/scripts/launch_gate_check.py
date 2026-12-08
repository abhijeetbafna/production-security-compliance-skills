#!/usr/bin/env python3
"""
Production Launch Gate Pre-Check
Inspects a project folder for foundational engineering and launch artifacts
and outputs a starter Done / Missing / N/A summary using only the Python standard library.

Usage:
  python launch_gate_check.py [path] [--json]
"""

import argparse
import json
from pathlib import Path


def evaluate_repo(target: Path) -> dict:
    """Check presence of core launch-readiness repository artifacts."""
    checks = {
        "README.md": (target / "README.md").exists(),
        ".gitignore": (target / ".gitignore").exists(),
        "LICENSE": any((target / f).exists() for f in ("LICENSE", "LICENSE.md", "LICENSE.txt")),
        "SECURITY.md": (target / "SECURITY.md").exists() or (target / ".github" / "SECURITY.md").exists(),
        "CI/CD workflows (.github/workflows or .gitlab-ci.yml)": (
            (target / ".github" / "workflows").exists() or (target / ".gitlab-ci.yml").exists()
        ),
        "Tests directory (tests/ or __tests__ or test/)": any(
            (target / d).exists() for d in ("tests", "test", "__tests__")
        ),
        "Dependabot / Renovate config": (
            (target / ".github" / "dependabot.yml").exists() or (target / "renovate.json").exists()
        ),
    }

    uses_docker = (target / "Dockerfile").exists() or (target / "docker-compose.yml").exists()
    return {
        "target": str(target),
        "checks": {k: ("Done" if v else "Missing") for k, v in checks.items()},
        "uses_docker": uses_docker,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Starter pre-launch repository readiness check.")
    parser.add_argument("path", nargs="?", default=".", help="Project directory to check (default: current directory)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    result = evaluate_repo(Path(args.path).resolve())

    if args.json:
        print(json.dumps(result, indent=2))
        return

    print(f"Launch Gate Pre-Check: {result['target']}")
    for name, status in result["checks"].items():
        print(f"  [{status:7}] {name}")
    docker_status = "Detected (check non-root USER & pinned base image)" if result["uses_docker"] else "N/A (no Dockerfile)"
    print(f"  [Info   ] Docker: {docker_status}")


if __name__ == "__main__":
    main()
