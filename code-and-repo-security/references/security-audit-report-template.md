# Security Review Report Format

Use this template to deliver consistent, actionable security audit reports for developers, managers, and compliance auditors.

## 1. Report Header

```text
================================================================
SECURITY AUDIT REPORT
Project:    <Project Name>
Date:       <YYYY-MM-DD>
Scope:      <Repository / Folders / Services Reviewed>
Stack:      <Languages, Frameworks, Cloud/Hosting>
================================================================
```

## 2. Executive Summary Table

```text
FINDINGS SUMMARY
----------------------------------------
CRITICAL : <count>   (Fix in 24-72 hours)
HIGH     : <count>   (Fix within 7 days)
MEDIUM   : <count>   (Fix within 30 days)
LOW      : <count>   (Fix in next release)
INFO     : <count>   (Backlog / hardening)
----------------------------------------
TOTAL    : <count>

Vulnerable dependencies : <count>
Exposed secrets         : <count>
```

## 3. Detailed Findings

Group findings by category (e.g., *Injection*, *Access Control*, *Multi-Tenancy*, *Secrets*, *AI Security*) rather than by file.

```markdown
### [CRITICAL] SEC-001: SQL Injection in User Lookup
- **Confidence**: High
- **Location**: `src/routes/users.js:47`
- **Vulnerable Code**:
  ```js
  const query = `SELECT * FROM users WHERE id = ${req.params.id}`;
  db.query(query);
  ```
- **Risk**: An attacker can manipulate the `id` parameter to read, alter, or delete any table in the database.
- **Recommended Fix**:
  ```js
  const query = 'SELECT * FROM users WHERE id = ?';
  db.query(query, [req.params.id]);
  ```
- **Reference**: OWASP Top 10 A03 (Injection)
```

## 4. Dependency & Secret Findings

List every vulnerable package (package name, current version, CVE/issue, safe version) and every exposed secret (file, line, key type, and immediate rotation steps).

## 5. Proposed Patches (Review Only)

Provide `BEFORE` and `AFTER` snippets for Critical and High findings. **Do not apply patches automatically**—explicitly state: *"Review each patch before applying. No code has been modified."*

## 6. Confidence Rating Guide

| Level | Meaning |
|-------|---------|
| **High** | Confirmed vulnerable path from untrusted input to dangerous sink with no effective guard. |
| **Medium** | Likely vulnerable, though exploitability depends on runtime configuration or caller behavior. |
| **Low** | Suspicious pattern that requires manual verification in context. |

## 7. Closing Note

Remind stakeholders that static code review does not replace runtime testing (DAST), penetration testing, or cloud configuration audits.
