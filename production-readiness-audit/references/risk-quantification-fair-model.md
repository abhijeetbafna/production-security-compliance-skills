# Risk Quantification (Simplified FAIR Model)

Quantifying security risks in financial terms helps leadership prioritize engineering time and justify security budgets.

## Core Formulas

```text
Single Loss Expectancy (SLE) = Asset Value × Exposure Factor (0.0 to 1.0)
Annual Loss Expectancy (ALE) = SLE × Annual Rate of Occurrence (ARO)
Return on Security Investment (ROSI) = ((Risk Reduction − Control Cost) / Control Cost) × 100%
```

- **Asset Value**: Total financial impact of losing the asset (revenue, regulatory fines, incident response, churn).
- **Exposure Factor**: Fraction of that value lost in one incident (e.g., `0.30` = 30%).
- **ARO**: Expected frequency per year (e.g., `0.20` = once every 5 years).

## Priority Thresholds

| Annual Loss Expectancy (ALE) | Priority | Target Fix Window |
|------------------------------|----------|-------------------|
| \$200,000+ / yr | **Critical** | 24–72 hours |
| \$75,000 – \$199,999 / yr | **High** | 7 days |
| \$25,000 – \$74,999 / yr | **Medium** | 30 days |
| Under \$25,000 / yr | **Low** | Next scheduled release |

## Sample Risk Register

| Risk | Asset Value | Exposure | SLE | ARO | Inherent ALE/yr | Control Cost/yr | Effectiveness | Residual ALE/yr | ROSI |
|------|-------------|----------|-----|-----|-----------------|-----------------|---------------|-----------------|------|
| Customer DB Breach | \$5,000,000 | 30% | \$1,500,000 | 0.12 | \$180,000 | \$45,000 | 80% | \$36,000 | 220% |
| Ransomware | \$3,500,000 | 25% | \$875,000 | 0.15 | \$131,250 | \$60,000 | 85% | \$19,688 | 86% |
| Cloud Misconfiguration | \$1,800,000 | 20% | \$360,000 | 0.20 | \$72,000 | \$18,000 | 90% | \$7,200 | 260% |
| Credential Stuffing | \$1,200,000 | 12% | \$144,000 | 0.40 | \$57,600 | \$15,000 | 95% | \$2,880 | 265% |

## Automation Commands

```bash
python scripts/risk_quantifier.py                  # Run sample model
python scripts/risk_quantifier.py --board          # Board-ready summary
python scripts/risk_quantifier.py --budget 200000  # Optimal controls within budget
python scripts/risk_quantifier.py --csv risks.csv  # Export CSV
python scripts/risk_quantifier.py --json           # Export JSON
```
