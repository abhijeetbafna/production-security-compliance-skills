# Security Advisories

## What They Are

A security advisory gives your team a private workspace to investigate, fix, and document a vulnerability before announcing it publicly. Publishing an advisory can also assign a CVE or GHSA identifier and notify downstream users automatically.

## When to Use One

- An outside researcher reports a bug privately.
- Your team discovers a high-severity flaw in a public repository or published package.
- You need to coordinate a patch across multiple maintainers before public disclosure.

## Workflow

1. **Open a draft**: Go to **Security -> Advisories -> New draft security advisory**.
2. **Document the scope**: Enter a clear title, severity level, affected versions, and impact summary.
3. **Fix in a private fork**: Use the advisory's temporary private fork so your fix commits do not leak the bug in public pull requests before release.
4. **Release the patch**: Merge the fix and publish the patched version.
5. **Publish the advisory**: Release the advisory at the same time as the patch, include upgrade instructions, and credit the researcher if they wish.
