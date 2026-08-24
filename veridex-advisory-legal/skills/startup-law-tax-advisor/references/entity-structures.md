# Entity Structures & Topology

> Practitioner knowledge base. Statements are general and must be verified against
> current statute and confirmed with local counsel/tax advisers. Label outputs
> using the VeriDex taxonomy (Verified Fact / Assumption / Forecast / Opinion).

## 1. Entity types (comparative)

| Vehicle | Liability | Tax treatment (default) | Typical use | Investor fit |
|---|---|---|---|---|
| **C-corporation (US, e.g. Delaware)** | Limited | Entity-level tax; dividends taxed again | VC-backed tech startups | Standard for US VC; QSBS eligible |
| **Canadian corporation (CBCA / provincial)** | Limited | Entity-level; integration via dividends | Canadian operating co / holdco | Canadian VC, angels, gov't programs |
| **LLC (US)** | Limited | Pass-through (check-the-box) | SMB, JV, real assets, US-only | Poor for VC & non-US investors (UBTI/ECI) |
| **LP / LLP** | Limited (LPs) | Pass-through | Funds, professional firms | Standard fund vehicle |
| **Unlimited Liability Company (ULC — NS/AB/BC)** | Unlimited | Flow-through for US tax (hybrid) | US-parent into Canada | Cross-border US planning |
| **Private company Ltd (UK)** | Limited | Corporation tax | UK/EU operating co | EIS/SEIS investors |
| **Pte Ltd (Singapore)** | Limited | 17% headline; exemptions | APAC HQ / holdco | APAC & global investors |
| **BVI/Cayman company** | Limited | Tax-neutral | Offshore holdco / fund | Global funds, token/crypto |
| **Cooperative / non-profit / CIC** | Varies | Special | Mission-driven | Grant funders |

**Verified-Fact discipline:** entity tax defaults and elections (e.g. US
check-the-box, ULC hybrid treatment) are technical and change; always confirm the
current election mechanics and the counterparty jurisdiction's characterization.

## 2. Core topology patterns

### 2.1 Single operating company (Opco)
Simplest. One corporation holds the business, IP, employees, and raises capital.
Fine for early single-jurisdiction startups. Weakness: IP and operating risk sit
together; harder to ring-fence assets or run multi-country payroll.

### 2.2 Holdco / Opco
A holding company owns the shares of one or more operating companies.
- **Why:** creditor protection (dividends flow up out of Opco's reach), clean
  M&A (sell Opco shares), multiple business lines, estate/tax planning, and in
  Canada the potential to purify a CCPC for the LCGE.
- **Watch:** intercorporate dividend rules, associated-company grinds on the
  small-business deduction, and substance requirements.

### 2.3 IP Holdco (IP box)
A separate entity owns IP and licenses it to Opco(s) for a royalty.
- **Why:** centralizes and protects IP, enables IP-box regimes (UK, NL, SG),
  positions for financing/sale.
- **Watch:** this is transfer-pricing-sensitive. Royalties must be arm's-length
  (OECD TPG); withholding tax on cross-border royalties; anti-avoidance (BEPS,
  DEMPE — the licensor must actually perform Development, Enhancement,
  Maintenance, Protection, Exploitation functions). **Recommendation-level, never
  a Verified Fact without a TP study.**

### 2.4 The "Delaware flip" (a.k.a. US flip)
A non-US startup (commonly Canadian) inserts a **US (Delaware) C-corp as the new
parent**; existing shareholders exchange their shares for shares of the US parent;
the original company becomes a wholly-owned subsidiary.
- **Why:** access US VC that will only fund Delaware C-corps, US customer/market
  proximity, QSBS eligibility, standardized financing docs (NVCA/YC).
- **Cost/Watch:** triggers a **taxable disposition** in the original jurisdiction
  unless a rollover applies (in Canada, s. 85.1 / 86.1 / 51 mechanics may defer
  gain — **fact-specific, requires cross-border tax counsel**); creates permanent
  US tax filing and franchise obligations; transfer-pricing between US parent and
  foreign sub; loses access to some home-country grants (e.g. SR&ED refundability
  turns on CCPC status — a flip usually breaks CCPC status). **Time the flip
  before value accrues** to minimize the exit-tax cost.

### 2.5 Dual-company / "sandwich"
US Opco (customer-facing, raises capital) + foreign Opco (R&D, engineering,
grants). Common Canada–US shape: US C-corp parent, Canadian R&D subsidiary that
performs SR&ED-eligible work under a cost-plus intercompany agreement.
- **Why:** keep US investors happy *and* keep home-country R&D incentives.
- **Watch:** transfer pricing on the cost-plus; CCPC status is usually lost, so
  SR&ED becomes non-refundable (still a deduction/credit but less cash-friendly);
  permanent-establishment risk if US staff create a PE in the R&D country.

### 2.6 Fund / SPV structures (mirrors the VeriDex fund pattern)
`Fund (LP) → GP (management) → SPV(s) → Holdco → Opco / Local subsidiaries`,
with governance, capital flow, dividend flow, decision rights, and (where
relevant) Shariah governance mapped explicitly. Used for pooled investment,
project finance, and asset acquisition platforms. Layer in: LPA, subscription
docs, PPM, side letters, carry/waterfall, and investor reporting.

## 3. Governance & founder arrangements

- **Share classes:** common (founders/employees), preferred (investors — with
  liquidation preference, anti-dilution, protective provisions, board seats),
  and often non-voting/growth shares for planning. Multi-class/dual-class for
  founder control (watch exchange listing rules).
- **Vesting:** founder shares should vest (typically 4 years, 1-year cliff) with
  acceleration triggers (single/double trigger on change of control) —
  *reduces "dead equity" risk and is expected by investors.*
- **Option pool:** reserved for employees; note the "option pool shuffle" (pool
  created pre-money dilutes founders, not new investors).
- **Founders' agreement / USA (unanimous shareholder agreement):** IP
  assignment, roles, vesting, transfer restrictions (ROFR, drag/tag-along),
  deadlock, non-compete/non-solicit (enforceability varies sharply by
  jurisdiction — e.g. void in California; restricted in Ontario post Bill 27).
- **IP assignment:** every founder, employee, and contractor must assign IP to
  the company at inception. Missing assignments are the #1 diligence killer.
- **Board:** composition tracks the financing (founder / investor / independent
  seats); protective provisions gate major decisions.

## 4. Decision heuristics (Recommendation-level)

- **Raising US VC now / US-first market → Delaware C-corp** (or flip early).
- **Canadian R&D-heavy, bootstrapped/angel, wants SR&ED cash → keep a CCPC**
  (Canadian corporation, Canadian-controlled) as long as possible; flip later.
- **Global investors, IP-centric, tax-neutral holding needed → offshore holdco**
  (BVI/Cayman) over a Singapore or Irish operating layer — but weigh substance,
  CFC, and reputational/banking friction.
- **Pooled capital / project vehicle → LP fund + SPV** with a clean GP/LP split.
- **Real assets / single JV / US-only cash flows → LLC.**

Always express the recommendation as options **scored** against the client's
weighted priorities (tax, investor-readiness, cost, complexity, IP, exit) — see
`scripts/entity_recommender.py`.
