# Gap-to-Closure Tracker Template

Log every security, legal, accessibility, and operational finding here. Never mark a finding **Verified** until concrete evidence (commit hash, clean scan, screenshot, or live URL) confirms the fix.

## Severity SLAs & Review Cadence

| Severity | Fix Deadline | Review Frequency |
|----------|--------------|------------------|
| **Critical** | 24–72 hours | Daily until resolved |
| **High** | 7 days | Weekly |
| **Medium** | 30 days | Bi-weekly |
| **Low** | Next scheduled release | Monthly |
| **Info** | Backlog / discretionary | Quarterly |

## Findings Tracker

| ID | Category | Severity | Location | Problem | Fix Required | Owner | Due Date | Status | Evidence | Verified By |
|----|----------|----------|----------|---------|--------------|-------|----------|--------|----------|-------------|
| SEC-001 | Security | Critical | `src/routes/users.js:47` | SQL injection via string interpolation | Switch to parameterized query | Backend Lead | YYYY-MM-DD | Open | | |
| LEGAL-001 | Privacy | High | Cookie Banner | Analytics script loads before opt-in | Gate script behind consent state | Frontend Lead | YYYY-MM-DD | Open | | |
| A11Y-001 | Accessibility | Medium | `Button.tsx` | Missing visible keyboard focus ring | Add `:focus-visible` outline | Frontend Lead | YYYY-MM-DD | Open | | |

## Closure Checklist

Before changing status to **Verified**:
- [ ] Code or policy change is merged and deployed
- [ ] Automated tests and security scans pass
- [ ] Exposed secrets (if any) have been rotated and old keys revoked
- [ ] Evidence (commit link, scan output, or live screenshot) is attached
