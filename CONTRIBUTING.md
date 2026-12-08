# Contributing

Contributions that make these security, legal compliance, and production-readiness guides clearer or more comprehensive are welcome.

## Guidelines

1. **Keep it clear and direct**: Write practical, actionable rules without unnecessary jargon or filler.
2. **Never include personal data or real secrets**: Use obvious placeholders (e.g., `[privacy@yourdomain.com]`, `"your-api-key-here"`).
3. **Keep `SKILL.md` and `README.md` synced**: If you add a new reference file or script, link it from the matching folder's `README.md` and `SKILL.md`.
4. **Verify before opening a PR**:
   - Ensure all Markdown links resolve with zero broken paths.
   - Run the Python scripts to confirm they exit cleanly with zero third-party dependencies:
     ```bash
     python code-and-repo-security/scripts/security_quick_scan.py .
     python global-legal-compliance/scripts/compliance_quick_check.py .
     python production-readiness-audit/scripts/launch_gate_check.py .
     ```
