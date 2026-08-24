# VeriDex Advisory — Legal

**Corporate / startup / securities structuring practitioner** as a Claude skill.
Takes a new venture or investment-vehicle idea and produces a **structured legal
opinion + entity-and-tax structuring package with artifacts**, in the VeriDex
house format (Vancouver, BC; independent; non-advocacy; institutional register).

Global in scope — **Canada as home base**, reaching into US/Delaware, UK, EU,
Singapore, UAE, and BVI/Cayman.

> ⚖️ **Not legal, tax, or investment advice.** Every deliverable is practitioner
> **work-product** for a qualified reviewer to sign off, carries VeriDex
> non-reliance framing, labels each statement (Verified Fact / Assumption /
> Forecast / Recommendation / Scenario / Opinion), and flags where licensed local
> counsel is required.

## What's inside

```
veridex-advisory-legal/
├── .claude-plugin/plugin.json
└── skills/
    └── startup-law-tax-advisor/
        ├── SKILL.md                     # master workflow (7 phases)
        ├── references/                  # knowledge base (8 files)
        │   ├── entity-structures.md
        │   ├── tax-structuring.md
        │   ├── securities-fundraising.md
        │   ├── canada-corporate-law.md
        │   ├── jurisdiction-profiles.md
        │   ├── legal-opinion-methodology.md
        │   ├── public-resources.md      # open sources + MCP/GitHub search results
        │   └── glossary.md
        ├── scripts/                     # 7 stdlib-only Python tools
        │   ├── entity_recommender.py
        │   ├── cap_table.py
        │   ├── safe_calculator.py
        │   ├── tax_estimator.py
        │   ├── structure_diagram.py
        │   ├── compliance_checklist.py
        │   └── opinion_builder.py
        └── assets/                      # 7 client-ready templates
            ├── legal-opinion-template.md
            ├── structuring-memo-template.md
            ├── intake-questionnaire.md
            ├── term-sheet-template.md
            ├── risk-register-template.md
            ├── engagement-letter-template.md
            └── cap-table-template.csv
```

## Quick start

```bash
cd skills/startup-law-tax-advisor/scripts

# Score candidate structures against the client's weighted priorities
python3 entity_recommender.py --example > intake.json && python3 entity_recommender.py -i intake.json

# Model a priced round (with option-pool shuffle)
python3 cap_table.py --example > captable.json && python3 cap_table.py -i captable.json

# Convert a SAFE / note at the next round
python3 safe_calculator.py --example > safe.json && python3 safe_calculator.py -i safe.json

# Indicative cross-jurisdiction tax comparison
python3 tax_estimator.py --profit 500000 --only ca_ccpc_sbd,us_de,sg

# Draw the structure (Mermaid)
python3 structure_diagram.py --example > structure.json && python3 structure_diagram.py -i structure.json

# Formation & compliance checklist
python3 compliance_checklist.py -j CA-BC -e corp

# Assemble the VeriDex Independent Structuring Opinion
python3 opinion_builder.py --example > engagement.json && python3 opinion_builder.py -i engagement.json --out opinion.md
```

## The engagement workflow (SKILL.md)

0. **Intake & scope** → `assets/intake-questionnaire.md`
1. **Jurisdiction analysis** → `references/jurisdiction-profiles.md`
2. **Entity & structure design** → `entity_recommender.py` + `structure_diagram.py`
3. **Tax structuring** → `tax_estimator.py`
4. **Securities & fundraising** → `cap_table.py` + `safe_calculator.py`
5. **Governance & founders** → `assets/term-sheet-template.md`
6. **Opinion + risk register** → `opinion_builder.py` + `compliance_checklist.py`
7. **Package & QA** → `references/legal-opinion-methodology.md`

## Sources & tooling

`references/public-resources.md` curates **free / open / primary-source**
material (statutes, regulators, treaty bodies) plus the results of a live search of
the MCP connector registry and GitHub for legal/tax skills and servers — with
honest notes on what can be auto-wired vs. what the user must connect. No required
paid dependency.

---
*VeriDex Advisory — Legal · Vancouver, British Columbia, Canada · Managing Partner
Mohamed Aboud. Independent structuring judgment, not advocacy.*
