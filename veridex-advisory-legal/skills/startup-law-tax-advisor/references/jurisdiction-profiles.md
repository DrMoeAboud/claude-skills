# Jurisdiction Profiles

> One-screen profiles for candidate home/subsidiary/holding jurisdictions. Rates
> and rules are `as-at` and indicative — verify current figures with local
> advisers. Use these to seed the comparison in `scripts/entity_recommender.py`.

Legend: **CIT** = corporate income tax (headline). Ratings are relative
(Low/Med/High) and *Opinion-level*.

---

## 🇨🇦 Canada (home base)
- **Vehicles:** CBCA / provincial corp; BC/NS/AB **ULC** (cross-border); LP.
- **CIT:** federal + provincial combined ≈ mid-20s%; **CCPC SBD** cuts the first
  ~C$500k dramatically.
- **Strengths:** SR&ED (refundable for CCPCs), LCGE, Start-Up Visa, stable rule
  of law, US proximity, strong treaty network.
- **Watch:** CCPC status fragility; provincial securities patchwork.
- **Best for:** R&D-heavy ventures, non-dilutive-cash strategies, founders
  seeking Canadian PR.

## 🇺🇸 United States (Delaware)
- **Vehicles:** **Delaware C-corp** (VC standard), LLC (SMB/JV), LP (funds).
- **CIT:** 21% federal + state; Delaware franchise tax.
- **Strengths:** deepest VC market, standardized docs (NVCA/YC), **QSBS §1202**,
  predictable Chancery case law, talent.
- **Watch:** worldwide filing/complexity; state nexus & sales tax; double
  taxation on C-corp dividends; LLCs bad for VC/foreign investors.
- **Best for:** US-market/US-VC companies; the standard **flip** destination.

## 🇬🇧 United Kingdom
- **Vehicles:** private company limited by shares (Ltd); LLP.
- **CIT:** 25% main rate (small-profits 19%).
- **Strengths:** **SEIS/EIS** investor reliefs (powerful for angels), R&D relief,
  BADR on exit, English law, London capital market.
- **Watch:** financial-promotion regime; post-Brexit EU passporting gone.
- **Best for:** UK/EU-facing startups raising from UK angels/EIS funds.

## 🇪🇺 EU hubs (IE / NL / LU / EE)
- **Ireland:** 12.5% trading rate, IP/holding hub, EU access, English-speaking.
- **Netherlands:** participation exemption, treaty network, IP (innovation) box.
- **Luxembourg:** fund domicile of choice (SICAV/RAIF), holding regime.
- **Estonia:** **e-Residency**, 0% tax on retained earnings (taxed on
  distribution), fully digital incorporation — popular with digital/remote
  founders.
- **Watch:** EU **ATAD** anti-avoidance, substance, DAC6 reporting.

## 🇸🇬 Singapore
- **Vehicles:** Pte Ltd; VCC (fund).
- **CIT:** 17% headline + startup/partial exemptions; **no capital gains tax**.
- **Strengths:** APAC gateway, huge treaty network, strong IP regime, government
  co-investment, political stability.
- **Watch:** economic substance expectations; local director requirement.
- **Best for:** APAC HQ / holding company; global IP holding.

## 🇦🇪 United Arab Emirates (Mainland / DIFC / ADGM)
- **Vehicles:** mainland LLC; **free-zone** company; DIFC/ADGM common-law entities.
- **CIT:** 9% federal (small-business relief threshold); **free-zone "qualifying
  income" 0%** regime.
- **Strengths:** low tax, no personal income tax, DIFC/ADGM English-common-law
  courts, Gulf capital access, Shariah-finance ecosystem.
- **Watch:** free-zone qualifying-income & substance conditions; banking KYC.
- **Best for:** MENA/GCC-facing ventures, family offices, Islamic-finance
  structures.

## 🏝️ BVI / Cayman
- **Vehicles:** BVI Business Company; Cayman exempted company / LP / SPC.
- **CIT:** tax-neutral (no CIT/CGT).
- **Strengths:** the global **fund & holding** standard; flexible, creditor- and
  investor-familiar; fast to form.
- **Watch:** **economic-substance** rules; home-country **CFC** attribution;
  banking/reputational friction; not an operating jurisdiction.
- **Best for:** offshore **holdco** over an onshore opco; pooled funds; token
  structures (with securities analysis).

---

## Selection matrix (weight to the client's priorities)

| Priority | Favors |
|---|---|
| US VC access | Delaware C-corp |
| Non-dilutive R&D cash | Canada (CCPC + SR&ED) |
| Angel tax relief | UK (SEIS/EIS) |
| APAC expansion / IP holding | Singapore |
| MENA capital / Islamic finance | UAE (DIFC/ADGM) |
| Tax-neutral holding / fund | BVI/Cayman (+ onshore opco) |
| Digital/remote-first, EU | Estonia (e-Residency) |
| Founder PR (Canada) | Canada (Start-Up Visa) |

**Method:** never pick a jurisdiction in isolation — most real structures are a
**pair** (tax-neutral or investor-friendly *holding* jurisdiction + a substantive
*operating* jurisdiction where people and IP actually are), stress-tested against
PE, CFC, substance, and treaty-access rules. Score with
`scripts/entity_recommender.py` and show the trade-offs, not a single "answer."
