VeriDex Advisory — Legal · Vancouver, British Columbia, Canada

# Structuring Memorandum — [Venture Name]
**Prepared for:** [Client]  **Date:** [YYYY-MM-DD]  **Classification:** Confidential
**Status:** Draft work-product — for internal decision-making; not legal/tax advice.

## 1. Executive Summary (≤1 page)
- The question / decision:
- Recommended structure (one line):
- Why (the 2-3 decisive factors):
- Key risks & required counsel sign-offs:

## 2. Mandate & Scope
- What we were asked to do:
- What is expressly out of scope:
- Information relied upon (labelled Verified Fact / Management Assumption):

## 3. Options Considered (scored)
> From `entity_recommender.py`. Score = fit to the client's weighted priorities.

| # | Structure | Score | Tax | Investor-ready | Cost | Complexity | Exit | Notes |
|---|-----------|-------|-----|----------------|------|------------|------|-------|
| 1 | … | … | | | | | | |
| 2 | … | … | | | | | | |
| 3 | … | … | | | | | | |

## 4. Recommended Structure
- Narrative:
- Diagram (from `structure_diagram.py`):

```mermaid
flowchart TD
  founders(["Founders"]) -->|common| holdco["Holdco"]
  holdco -->|100%| opco["Opco"]
```

## 5. Tax Analysis
- Corporate tax (indicative, `tax_estimator.py`) — **verify current rates**:
- Founder/employee equity tax (83(b), option treatment, CCPC deferral):
- Cross-border (withholding, treaty, PE, transfer pricing):
- Home-country levers (SR&ED / LCGE / QSBS / EIS):
- **[Flag]** items requiring cross-border tax counsel:

## 6. Securities & Fundraising
- Instrument & rationale (SAFE / note / priced):
- Exemption pathway **per investor jurisdiction**:
- Cap table & dilution (`cap_table.py`) and SAFE conversion (`safe_calculator.py`):
- Filings & deadlines (Form D / 45-106F1 / etc.):

## 7. Governance & Founder Arrangements
- Share classes, vesting, option pool:
- Founders'/shareholders' agreement key terms:
- IP assignment status:

## 8. Compliance Checklist
> From `compliance_checklist.py` — attach the jurisdiction-specific list.

## 9. Risk Register
> From `assets/risk-register-template.md`.

## 10. Recommended Next Steps & Sign-offs
- [ ] Corporate counsel: …
- [ ] Cross-border tax counsel: …
- [ ] Securities counsel: …

---
*Non-reliance: practitioner work-product; not legal, tax, or investment advice;
no solicitor-client relationship. Confirm every legal proposition against the
current primary source and licensed local professionals.*
