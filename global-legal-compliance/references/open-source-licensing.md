# Open-Source License & Copyright Reference

## Why License Compliance Matters

Every library you install (`npm`, `pip`, `cargo`, `go`, `maven`) and every snippet you copy comes with a license. Ignoring license terms can result in copyright infringement claims, forced disclosure of proprietary source code, or failed due diligence during an acquisition or enterprise sale.

## License Categories

### 1. Permissive Licenses (Commercial-Friendly)
You may use, modify, and sell software containing these libraries in closed-source products, provided you follow their attribution rules:

| License | What You Must Do | Examples |
|---------|-----------------|----------|
| **MIT** | Include the copyright notice and license text in distributions/notices | React, Express, Vue |
| **Apache 2.0** | Keep notices, document any files you modified, honor patent grant clauses | Kubernetes, TensorFlow |
| **BSD (2-Clause / 3-Clause)** | Keep copyright notice; 3-clause forbids using author's name for endorsement | Django, Go stdlib |
| **ISC** | Keep copyright and permission notice | Many Node.js packages |

### 2. Copyleft Licenses (High Risk for Proprietary Apps & SaaS)
These require derivative works to be distributed under the same open-source license:

| License | Trigger & Requirement | Commercial SaaS Risk |
|---------|-----------------------|----------------------|
| **GPL v2 / v3** | Modifying or statically/closely combining GPL code can require your entire distributed app to become GPL | **High** (for distributed apps/desktop/mobile/SDKs) |
| **AGPL v3** | Same as GPL, **plus** letting users interact with the software over a network triggers source-code disclosure | **Critical** for SaaS — avoid or buy a commercial license |
| **LGPL** | Library modifications must stay LGPL; proprietary code can remain closed if dynamically linked | **Moderate** — check linking method |
| **MPL 2.0** | Changes to MPL-licensed files stay MPL; your other files can stay private | **Low-Moderate** |

### 3. Restricted / Non-Commercial / Unlicensed Code
- **CC BY-NC / CC BY-NC-SA**: Strictly non-commercial—never use in paid products or ad-supported commercial sites.
- **SSPL / Commons Clause / BSL**: Restricts offering the software as a competing hosted service; review carefully with legal.
- **No LICENSE file**: Under copyright law, **no license = all rights reserved**. Do not copy or ship it without written permission.

## Developer Workflow

1. **Check before copying**: Look for `LICENSE`, `LICENSE.md`, or `COPYING` before reusing code, icons, fonts, or datasets.
2. **Preserve attribution**: Keep original copyright headers intact and publish a third-party notices page (`NOTICE` or `/legal/open-source`) in your app.
3. **Automate license scanning in CI**:
   - Node.js: `npx license-checker` or `npm-license-crawler`
   - Python: `pip-licenses`
   - Rust: `cargo-deny check licenses`
   - Go: `go-licenses check ./...`
   - Multi-language: `scancode` or `trivy`
4. **AI-generated code**: Pure AI output may lack copyright protection in some countries or inadvertently mirror licensed training snippets. Maintain human authorship over core architecture and run automated license/similarity checks.
