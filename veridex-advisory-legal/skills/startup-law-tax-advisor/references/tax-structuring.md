# Tax Structuring

> General practitioner knowledge. Rates, thresholds, and elections change every
> budget cycle — every number is `as-at` and must be re-verified against the
> current statute/regulator before reliance. Cross-border positions require a
> qualified cross-border tax adviser. Label with the VeriDex taxonomy.

## 1. The layers of tax to plan for

1. **Entity-level income tax** — where the company earns and is resident.
2. **Shareholder-level tax** — dividends, capital gains on exit.
3. **Founder/employee equity tax** — grant, vesting, exercise, sale.
4. **Cross-border flows** — withholding tax on dividends/interest/royalties,
   permanent establishment, transfer pricing.
5. **Transaction/exit tax** — asset vs. share sale, rollovers, earn-outs.
6. **Indirect tax** — GST/HST/VAT/sales tax (often forgotten, often material).

## 2. Corporate residence & permanent establishment (PE)

- **Residence** is generally by incorporation *and/or* central management and
  control (place of "mind and management"). Two countries can both claim you;
  **treaty tie-breakers** (place of effective management) resolve it. Board
  meetings, director residence, and where decisions are actually made matter.
- **PE:** a fixed place of business, or a dependent agent habitually concluding
  contracts, creates taxable presence in another country. Remote employees and
  travelling founders create PE risk. *Recommendation: map where people actually
  work before finalizing structure.*

## 3. Cross-border withholding & treaties

- Cross-border **dividends, interest, royalties** are typically subject to
  withholding tax in the source country; **tax treaties** reduce the rate (e.g.
  to 0/5/10/15%). Eligibility needs beneficial ownership + often a
  limitation-on-benefits (LOB) / principal-purpose test (PPT) under the OECD
  **MLI**.
- **OECD Model Tax Convention + the country's specific treaty** govern. Never
  quote a treaty rate without checking the specific treaty and MLI position.
- **Transfer pricing (OECD TPG):** all intercompany pricing (royalties,
  services, cost-plus R&D, management fees) must be arm's-length and documented.
  **DEMPE** for IP: returns follow the functions actually performed. BEPS 2.0
  **Pillar Two** imposes a 15% global minimum tax on large groups (€750m+
  revenue) — usually not startup-relevant, but flag for scaled/fund structures.

## 4. Canada — key levers (home base)

> See `references/canada-corporate-law.md` for the corporate-law side.

- **CCPC status** (Canadian-Controlled Private Corporation) unlocks the best
  incentives — *lose it (e.g. on a US flip or too much foreign/public control)
  and you lose these.*
- **Small Business Deduction (SBD):** reduced corporate rate on the first
  ~C$500k of active business income for CCPCs (ground-down by taxable capital and
  passive investment income; associated corporations share one limit).
- **SR&ED:** refundable investment tax credits on eligible R&D for CCPCs
  (enhanced rate on a spending limit), non-refundable for non-CCPCs. Major cash
  driver for Canadian R&D startups — **the single biggest reason to delay a
  flip.**
- **Lifetime Capital Gains Exemption (LCGE):** exemption on capital gains from
  **Qualified Small Business Corporation (QSBC)** shares (per individual;
  indexed). Requires holding-period, asset-use ("90%/50% active"), and
  Canadian-control tests — plan early; may need **purification** to keep the
  corporation "qualified."
- **Section 85 rollover:** defers gain when transferring assets to a corporation
  for share consideration (used to incorporate a business or insert a holdco).
  **Section 86 / 51:** internal reorganizations/estate freezes.
- **Employee stock options:** taxed on exercise as employment income, with a
  potential deduction (subject to the annual cap on preferential treatment for
  larger employers); CCPC shares can defer the income to sale — a real advantage
  for CCPC employees.
- **Passive income grind:** investment income inside a CCPC reduces the SBD and
  is taxed at high refundable rates (RDTOH/CDA integration).

## 5. United States — key levers

- **QSBS (§1202):** if you hold **C-corp** stock (issued by a qualifying small
  C-corp, gross assets under the threshold at issuance) for **5+ years**, a large
  portion (up to 100%) of the gain can be **excluded** — a primary reason US
  startups are Delaware C-corps. *Only C-corp stock qualifies; LLC interests do
  not.* Confirm current threshold/holding rules (recently expanded).
- **§83(b) election:** for restricted stock, electing within **30 days** taxes
  the (near-zero) value at grant so future appreciation is capital gain — missing
  the 30-day window is a classic, irreversible error. Flag it in intake.
- **ISO vs. NSO:** ISOs get capital-gains treatment if holding rules met (AMT
  trap); NSOs taxed as ordinary income at exercise.
- **State tax & nexus:** Delaware for incorporation ≠ where you owe income tax;
  economic nexus (esp. sales tax post-*Wayfair*) follows customers.
- **Check-the-box:** US entity classification elections enable hybrid planning
  (e.g. a Canadian ULC treated as flow-through for US tax).

## 6. Other hubs (quick reference)

- **UK:** 25% main corporation tax; **SEIS/EIS** give investors income-tax relief
  and CGT exemptions — powerful for UK angel rounds. **R&D relief** reformed
  (merged scheme). **BADR** (ex-Entrepreneurs' Relief) reduces CGT on qualifying
  exits.
- **Singapore:** 17% headline with startup/partial exemptions; extensive treaty
  network; no CGT; strong IP regime — common APAC holdco.
- **Ireland/Netherlands/Luxembourg:** EU holding/IP/finance hubs (IP box,
  participation exemption) — substance and ATAD anti-avoidance apply.
- **UAE:** 9% federal corporate tax (with a small-business relief threshold and
  free-zone "qualifying income" 0% regime) — verify free-zone substance rules.
- **BVI/Cayman:** tax-neutral holding/fund layer; **economic substance** rules
  apply to relevant activities; watch home-country CFC attribution.

## 7. Founder & investor tax checklist (intake flags)

- [ ] Founder tax-residence of **each** founder (dual residence?).
- [ ] Restricted stock → **§83(b) (US, 30 days)** / equivalent elections.
- [ ] Equity issued at fair value (avoid "cheap stock" / benefit-in-kind issues).
- [ ] CCPC status preserved (Canada) — before any flip.
- [ ] QSBS clock started (US) — C-corp, 5-year hold.
- [ ] Withholding-tax map for every cross-border flow + applicable treaty rate.
- [ ] Transfer-pricing agreements in place for any intercompany services/IP.
- [ ] Indirect tax registration (GST/HST/VAT/sales tax) where customers are.
- [ ] Exit modelled both ways: **asset sale vs. share sale** (usually opposite
      preferences for buyer vs. seller).

## 8. How to present tax analysis (VeriDex discipline)

- State the **currency, tax year, and law as-at date** on every figure.
- Separate **Verified Fact** (statutory rate today) from **Forecast** (effective
  rate under assumptions) from **Recommendation** (what to do) from **Scenario**
  (what-if).
- Give a **comparison table** across candidate structures (see
  `scripts/tax_estimator.py`) and a plain-English "so what."
- End every tax section with the **"requires cross-border tax counsel to confirm"**
  flag where any position is non-trivial.
