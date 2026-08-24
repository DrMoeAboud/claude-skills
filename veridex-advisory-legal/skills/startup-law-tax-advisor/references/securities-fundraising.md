# Securities & Fundraising

> Securities law is jurisdiction-specific and unforgiving. Nothing here is a
> substitute for securities counsel in the relevant jurisdiction(s). Exemptions,
> forms, and thresholds change — verify against the regulator's current text.
> Label with the VeriDex taxonomy.

## 1. The core rule

Issuing securities (shares, convertible instruments, tokens that are securities,
LP interests, notes) is a **regulated distribution**. You must either (a) file a
**prospectus** or (b) fit within a **prospectus/registration exemption**.
Startups almost always use exemptions. Using the wrong one — or blowing an
exemption's conditions — creates rescission rights, personal liability, and deal
risk. **The exemption drives who you can raise from, how much, what disclosure is
required, and what you must file.**

## 2. Instruments (comparative)

| Instrument | What it is | Founder-friendly? | Key terms | When |
|---|---|---|---|---|
| **SAFE** (YC) | Right to future equity on a priced round | Yes (no debt, no interest/maturity) | Valuation cap, discount, MFN, pre/post-money | Earliest rounds, US-centric |
| **Convertible note** | Debt converting to equity | Medium (interest, maturity) | Cap, discount, interest, maturity | Pre-priced bridge |
| **Priced equity round** | Sells preferred at a set valuation | Most work | Pre-money, liq. pref, anti-dilution, board, protective provisions | Series Seed/A+ |
| **KISS / ASA / advance subscription** | SAFE-like variants | Yes | Regional analogues (ASA common in UK) | Region-dependent |
| **Revenue-based / venture debt** | Non-dilutive financing | N/A (not equity) | Repayment cap, warrants | Post-revenue |

**Pre-money vs. post-money SAFE** materially changes dilution — post-money SAFEs
(current YC default) fix the investor's ownership % *after* all SAFEs, pushing
more dilution onto founders. Model it (`scripts/safe_calculator.py`).

## 3. United States exemptions (Securities Act of 1933)

- **Reg D 506(b):** unlimited raise; unlimited **accredited** investors + up to
  35 sophisticated non-accredited; **no general solicitation**; file **Form D**.
  The workhorse.
- **Reg D 506(c):** unlimited raise; **general solicitation allowed** but **all**
  investors must be **verified accredited**.
- **Reg CF (crowdfunding):** raise up to the annual cap from the public via a
  registered portal; disclosure + filing (Form C).
- **Reg A+ (mini-IPO):** Tier 1/2, larger caps, qualified offering circular —
  heavier.
- **Rule 701:** exemption for equity **compensation** to employees/advisers.
- **Accredited investor:** income/net-worth or professional-credential tests
  (SEC definition) — verify current thresholds.
- **Resale:** Rule 144 restrictions on resale of restricted securities.

## 4. Canada exemptions (National Instrument 45-106)

- **Accredited investor** (s. 2.3) — income/asset tests analogous to the US.
- **Private issuer** (s. 2.4) — ≤50 holders (excl. employees), transfer
  restrictions, sales only to a defined close-circle list. The default for a
  brand-new private company.
- **Family, friends & business associates** (s. 2.5) — director/officer
  relationships (note: **Ontario** has specific carve-outs/history here).
- **Offering memorandum** (s. 2.9) — raise from a wider pool with a prescribed
  **OM** + risk acknowledgement; investment limits for non-eligible investors.
- **Minimum amount** (s. 2.10) — ≥ C$150k, non-individual.
- **Crowdfunding** — NI 45-110 start-up crowdfunding via registered portals.
- **Reporting:** file **Form 45-106F1** report of exempt distribution (with fees)
  within the deadline (generally 10 days) with each relevant provincial regulator.
- Regulator: the **Canadian Securities Administrators (CSA)** = umbrella of
  provincial/territorial commissions (OSC, BCSC, ASC, AMF, etc.). Securities
  regulation is **provincial**, harmonized through national instruments.

## 5. Other jurisdictions (quick reference)

- **UK:** Financial promotion regime (FSMA); **SEIS/EIS** advance assurance is
  central to angel rounds; the FCA governs. Private placements to
  high-net-worth/sophisticated investors.
- **EU:** Prospectus Regulation with exemptions (qualified investors, <150
  persons per member state, minimum €100k denomination, small-offer thresholds).
- **Singapore:** SFA exemptions — small offers (S$5m/12 months), private
  placement (≤50 persons), institutional/accredited investors; MAS governs.
- **UAE / DIFC / ADGM:** financial free zones with their own regimes.

## 6. Cap table & dilution (what to model)

- Fully-diluted shares = common + preferred (as-converted) + options (granted +
  **pool**) + warrants + SAFE/note conversions.
- **Round mechanics:** pre-money valuation → price per share = pre-money ÷
  pre-money fully-diluted shares (incl. any **new/topped-up option pool** — the
  "pool shuffle" dilutes existing holders).
- **Liquidation preference:** 1x non-participating is standard; participating
  ("double dip") and multiples are aggressive — model the exit waterfall.
- **Anti-dilution:** broad-based weighted average (standard) vs. full ratchet
  (aggressive) — matters on a down round.
- Tools: `scripts/cap_table.py` (ownership + dilution + pre/post), and
  `scripts/safe_calculator.py` (SAFE/note conversion into the priced round).

## 7. Fundraising document stack

- **Term sheet** (indicative, mostly non-binding except confidentiality/exclusivity)
  → `assets/term-sheet-template.md`
- **SAFE / note / SPA + shareholders'/investors' rights agreement**
- **Disclosure schedule**
- **PPM / Offering Memorandum** (for exempt distributions needing disclosure) —
  offering structure, investor suitability, risk factors, subscription process,
  conflicts, tax considerations, transfer restrictions, use of proceeds,
  governance, reporting (mirror the VeriDex PPM outline in the Work-Order style).
- **Subscription agreement + investor questionnaire (accredited-status,
  KYC/AML)**
- **Regulatory filings** (Form D / Form 45-106F1 / Form C, as applicable).

## 8. Red-flag checklist (surface these in every fundraise memo)

- [ ] Which **exemption** in each jurisdiction where an investor sits? (Securities
      law follows the **investor's** location, not just the issuer's.)
- [ ] **General solicitation** happening? (Kills 506(b); demo days, public posts,
      "raising now" tweets are solicitation.)
- [ ] Every investor's **accredited/eligible status verified & documented**.
- [ ] **Filings** calendared (Form D 15 days; 45-106F1 ~10 days).
- [ ] **Resale/transfer restrictions** legended on certificates.
- [ ] Cross-border investors → **each** home regime checked.
- [ ] Token/crypto? → is it a **security** (Howey / regulator guidance)? Escalate.
- [ ] "Finders"/placement agents **registered**? Unregistered finder fees are a
      common violation.
