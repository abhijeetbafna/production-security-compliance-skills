# Tax, E-Invoicing, and Sanctions Compliance

## Why Developers Need to Care

When your website, app, or SaaS takes payments across borders, two financial compliance risks apply right away: **indirect taxes** (VAT, GST, US sales tax) and **sanctions / anti-money laundering (AML)** rules. Getting these wrong can lead to frozen Stripe/bank accounts, back-tax penalties, or severe legal liability.

---

## 1. Global Sales Tax, VAT, and GST

In most countries, digital services and SaaS subscriptions are taxed based on **where the buyer is located**, not where your company is based.

- **EU & UK (VAT)**: Digital services sold to consumers (B2C) require charging the buyer's local VAT rate from the first euro/pound (or registering for EU VAT OSS / UK VAT). B2B sales often use "reverse charge" if you collect and validate the buyer's VAT ID (via the EU VIES system).
- **United States (Sales Tax)**: Each state has its own rules on whether SaaS is taxable and its own economic nexus thresholds (often \$100,000 in sales or 200 transactions per state).
- **Other Countries (GST / Digital Services Tax)**: Australia, Canada, India, Japan, Singapore, and many others require foreign SaaS sellers to collect GST/consumption tax once local thresholds are crossed.

### Practical Engineering Solution
- **For early-stage / lean teams**: Use a **Merchant of Record** (such as Paddle or Lemon Squeezy) that acts as the reseller and handles global VAT/GST/sales tax calculation, collection, and filing for you.
- **If using Stripe directly**: Enable **Stripe Tax** (or TaxJar / Avalara), collect the customer's billing address and tax ID at checkout, validate B2B VAT/GST numbers, and store tax-compliant invoices (sequential invoice numbers, tax breakdown, seller/buyer details).

---

## 2. E-Invoicing Rules

Several countries (including parts of the EU, India, Brazil, and Mexico) increasingly require structured electronic invoices (e-invoicing) for B2B transactions. Check local e-invoicing mandates before launching localized billing in those markets.

---

## 3. Sanctions, Export Controls & Payout Compliance

Software and payments cannot be provided to sanctioned countries, entities, or individuals.

- **Sanctions lists**: US **OFAC** (SDN list), **EU sanctions**, **UK OFSI**, and **UN sanctions**. Comprehensive embargoes typically apply to jurisdictions such as North Korea, Iran, Syria, Cuba, and sanctioned regions of Ukraine/Russia.
- **Who must screen**:
  - Any SaaS or marketplace **paying out money** to creators, sellers, or contractors (KYC/AML + sanctions screening via Stripe Connect, Persona, or ComplyAdvantage).
  - Any B2B SaaS or API product serving global businesses (block sanctioned IPs/billing countries and check enterprise customer names against sanctions lists).
- **Encryption & Export Controls**: Commercial apps using standard HTTPS/AES encryption generally qualify for mass-market exceptions, but products built for defense, intelligence, or specialized cryptography require export-control review (US EAR / Wassenaar Arrangement).

---

## 4. Pre-Launch Billing & Sanctions Checklist

- [ ] Checkout collects billing country/postal code (and optional B2B Tax/VAT ID)
- [ ] Tax engine or Merchant of Record calculates VAT/GST/sales tax automatically
- [ ] Receipts/invoices show currency, tax rate, tax amount, and legal business details
- [ ] Sanctioned countries are blocked at signup, checkout, and API access
- [ ] Marketplace/creator payouts run KYC and sanctions checks before releasing funds
