# Production Readiness Audit

Human-friendly index for this skill. See **[SKILL.md](SKILL.md)** for the end-to-end 8-step audit workflow, master checklist, and GO/NO-GO launch gate.

## Reference Guides

- **Production Launch Checklist (with `N/A` Scope Rules)**: [production-launch-checklist.md](references/production-launch-checklist.md)
- **Global Frameworks & Enterprise Readiness Scorecard**: [global-frameworks-and-readiness-scorecard.md](references/global-frameworks-and-readiness-scorecard.md)
- **Enterprise Security & Privacy Control Library**: [enterprise-security-control-library.md](references/enterprise-security-control-library.md)
- **Compliance Roadmap & Framework Sequencing**: [compliance-roadmap-and-sequencing.md](references/compliance-roadmap-and-sequencing.md)
- **NIST CSF 2.0 Maturity Assessment Scorecard**: [nist-csf-2-maturity-scorecard.md](references/nist-csf-2-maturity-scorecard.md)
- **Risk Quantification (FAIR Model)**: [risk-quantification-fair-model.md](references/risk-quantification-fair-model.md)
- **Audit Gap-to-Closure Tracker**: [audit-gap-closure-tracker.md](references/audit-gap-closure-tracker.md)

## Automation Scripts (`scripts/`)

- `scripts/launch_gate_check.py` — Starter repository pre-launch check (`Done` / `Missing` / `N/A`)
- `scripts/compliance_tracker.py` — Multi-framework coverage, gap analysis, and roadmap
- `scripts/risk_quantifier.py` — FAIR model ALE/ROSI calculator and board summary
- `scripts/nist_process.py` — NIST CSF 2.0 (6-function) maturity assessment
- `scripts/nist_agent.py` — Legacy NIST CSF 1.1 (5-function) CLI helper
