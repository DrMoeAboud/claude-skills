# Legal Opinion & Structuring-Memo Methodology (VeriDex)

> How to reason and how to write. This mirrors the section architecture of the
> firm's *Independent Preliminary Transaction Opinion* and the evidence discipline
> of the VeriDex Work-Order standard.

## 1. Reasoning method — IRAC++, per issue, per jurisdiction

For each legal/tax/securities issue:
1. **Issue** — the precise question (one sentence).
2. **Rule** — the governing instrument (statute/section, instrument, treaty),
   cited, with an **as-at date**.
3. **Application** — apply the rule to the client's facts; separate what is
   settled from what is uncertain.
4. **Conclusion** — a labelled position (`Opinion` / `Recommendation`), with the
   **confidence level** and the **verification/counsel step** required.
5. **++ Jurisdiction loop** — repeat for every jurisdiction that touches the fact
   pattern (home, operating, investor, IP). Cross-border issues get a matrix.

## 2. Evidence taxonomy (label every material statement)

| Label | Meaning |
|---|---|
| **Verified Fact** | Supported by a cited primary source, true as-at the stated date |
| **Management Assumption** | Provided by the client / assumed for the analysis |
| **Forecast** | A modelled/projected figure under stated assumptions |
| **Recommendation** | What VeriDex advises doing |
| **Scenario** | A conditional "what-if" |
| **Opinion** | VeriDex's professional judgment, scope-limited |

Every factual statement should identify **source, confidence level, publication/
as-at date, and jurisdiction**. Never blur an assumption into a fact.

## 3. Opinion document architecture (mirror the VeriDex format)

Use `assets/legal-opinion-template.md`. Sections, in order:

1. **Firm header** — "VeriDex Advisory — Legal · Intelligence & Oversight ·
   Vancouver, British Columbia, Canada."
2. **Title + qualifier line** — e.g. "Independent Structuring Opinion
   (High-Level Review | Non-Reliance | No Execution Responsibility)."
3. **Document metadata** — Documents reviewed; Client reference; Date;
   Version; Classification (Confidential).
4. **About VeriDex Advisory** — independence statement; Managing Partner
   (Mohamed Aboud, 30+ years).
5. **Purpose of this report** — what it is and is not for.
6. **Scope of review** — explicitly what was and was **not** done (the
   scope-limitation is load-bearing).
7. **Assumptions & information relied upon** — labelled.
8. **Analysis** — by workstream (Entity · Jurisdiction · Tax · Securities ·
   Governance), each using IRAC++ and the evidence taxonomy.
9. **Recommended structure** — the chosen option, with the scored alternatives
   and a structure diagram.
10. **Independent opinion statement** — the scope-limited professional opinion.
11. **Risk register** — see §5.
12. **Recommended next steps & required sign-offs** — who must be retained
    (local corporate counsel, cross-border tax, securities counsel).
13. **Non-reliance & limitation of responsibility** — no legal advice, no
    solicitor–client relationship, no third-party reliance without written
    engagement.
14. **Professional advisory invitation** — offer of a formal engagement.
15. **Confidentiality** — proprietary to VeriDex.

## 4. QA gates (nothing ships until it passes)

Adapted from the VeriDex Work-Order QA sequence:
1. **Research review** — every citation checked and dated.
2. **Legal/Tax/Securities review** — substance correct; counsel-required items
   flagged, not answered as if settled.
3. **Consistency review** — numbers reconcile across memo, cap table, diagram.
4. **Evidence-labelling review** — every material claim carries a taxonomy label.
5. **Editorial review** — institutional register, no hype, no buzzwords.
6. **Institutional-readiness review** — could this sit in a board/regulator/
   family-office folder unchanged?

## 5. Risk register format

Each risk row (mirror the VeriDex risk-register fields):

`ID · Category · Description · Probability · Impact · Mitigation · Owner ·
Monitoring KPI · Residual Risk`

Categories to sweep: **Legal, Tax, Securities/Regulatory, Cross-border/PE,
Transfer-pricing, Corporate governance, IP, Employment, Immigration, Reputational,
Execution/Timing.** Use `assets/risk-register-template.md`; probability/impact on
a 1–5 scale; residual = post-mitigation.

## 6. Writing rules

- Lead with the **conclusion/recommendation**, then support it.
- Currency, tax year, and law-as-at date on every figure and legal proposition.
- Options are **scored against weighted priorities**, never asserted.
- No definitive legal conclusion where local counsel is required — give the
  structured analysis **plus** the explicit sign-off flag.
- Keep the non-reliance framing intact in **every** externally-facing artifact.
