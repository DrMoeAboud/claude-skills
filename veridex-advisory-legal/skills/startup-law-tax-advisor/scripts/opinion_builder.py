#!/usr/bin/env python3
"""opinion_builder.py — Assemble a VeriDex Independent Structuring Opinion.

Stdlib only. Renders a structured legal/structuring opinion in the VeriDex house
format (mirrors the firm's Independent Preliminary Transaction Opinion), from an
engagement JSON. Output is practitioner WORK-PRODUCT for a qualified reviewer to
sign off — it is not legal advice and creates no solicitor-client relationship.

Input JSON (see --example) drives every section. Analysis items are labelled with
the VeriDex evidence taxonomy (Verified Fact / Assumption / Forecast /
Recommendation / Scenario / Opinion).

Usage:
  python3 opinion_builder.py --example > engagement.json
  python3 opinion_builder.py -i engagement.json --out opinion.md
  python3 opinion_builder.py -i engagement.json          # prints to stdout
"""
import argparse
import datetime as _dt
import json
import sys

FIRM = ("VeriDex Advisory — Legal · Intelligence & Oversight\n"
        "Vancouver, British Columbia, Canada")
MP = ("The firm is led by its Managing Partner and Senior Advisor, "
      "Mohamed Aboud, who brings more than 30 years of senior experience "
      "advising corporates, family offices, and institutional and public-sector "
      "stakeholders on structuring, oversight, and risk.")


def _example():
    return {
        "client_reference": "Redacted",
        "date": "",  # blank -> today
        "version": "1.0.0",
        "classification": "Confidential",
        "title": "Independent Structuring Opinion",
        "qualifier": "High-Level Review | Non-Reliance | No Execution "
                     "Responsibility",
        "documents_reviewed": [
            "Founder-provided venture summary",
            "Indicative cap table and fundraising plan",
        ],
        "purpose": "To provide a preliminary, high-level professional opinion on "
                   "the corporate, tax, and securities structuring options for a "
                   "new venture/investment vehicle, to inform the client's "
                   "decision and scope of formal legal/tax engagements.",
        "scope": [
            "Desktop review of the submitted information only.",
            "High-level comparison of candidate structures against generally "
            "accepted corporate, tax, and securities practice.",
            "No verification of facts, no filings, no execution, no local-law "
            "opinion.",
        ],
        "assumptions": [
            {"label": "Management Assumption",
             "text": "Founders are tax-resident as stated and information "
                     "provided is accurate and complete."},
            {"label": "Management Assumption",
             "text": "The venture intends to raise institutional/angel capital "
                     "within 12-18 months."},
        ],
        "analysis": [
            {"workstream": "Jurisdiction & Entity",
             "items": [
                {"label": "Opinion", "text": "A Canadian CCPC preserved through "
                 "the R&D phase, with a planned US flip timed before material "
                 "value accrues, best balances SR&ED cash and US-VC readiness."},
                {"label": "Recommendation", "text": "Incorporate in BC/federally; "
                 "layer a Holdco once value accrues; model the flip's rollover "
                 "and CCPC-loss trade-off with cross-border tax counsel."},
             ]},
            {"workstream": "Tax",
             "items": [
                {"label": "Verified Fact", "text": "CCPC status is a precondition "
                 "for refundable SR&ED credits and the small-business deduction "
                 "(confirm current rates/thresholds, as-at date)."},
                {"label": "Scenario", "text": "A pre-value US flip may defer "
                 "Canadian gain under applicable rollover provisions — "
                 "fact-specific; requires cross-border tax counsel."},
             ]},
            {"workstream": "Securities & Fundraising",
             "items": [
                {"label": "Recommendation", "text": "Raise the first round on a "
                 "post-money SAFE under the accredited-investor / private-issuer "
                 "exemptions; calendar Form 45-106F1 / Form D filings."},
             ]},
        ],
        "recommended_structure": "Canada CCPC (BC) → Holdco/Opco, with a planned, "
        "well-timed Delaware flip and Canadian R&D subsidiary for the US round.",
        "opinion_statement": "Based on the limited scope described above, and "
        "without a full legal, tax, or regulatory assessment, it is VeriDex's "
        "professional opinion that the recommended structure is consistent with "
        "generally accepted practice for a venture of this profile, subject to "
        "the assumptions and the counsel sign-offs identified. No representation "
        "is made as to enforceability, tax outcome, or regulatory approval.",
        "risks": [
            {"category": "Tax", "description": "Flip triggers a taxable "
             "disposition if mistimed", "probability": 3, "impact": 4,
             "mitigation": "Time flip pre-value; obtain rollover analysis",
             "owner": "Cross-border tax counsel", "kpi": "Valuation at flip",
             "residual": "Low-Med"},
            {"category": "Securities", "description": "Wrong/blown exemption in "
             "an investor's jurisdiction", "probability": 2, "impact": 5,
             "mitigation": "Verify exemption per investor location; file reports",
             "owner": "Securities counsel", "kpi": "Filings on time",
             "residual": "Low"},
        ],
        "next_steps": [
            "Retain Canadian corporate counsel for incorporation & USA.",
            "Retain cross-border tax counsel for the flip/rollover analysis.",
            "Retain securities counsel for the exemption analysis & filings.",
        ],
    }


def _today():
    return _dt.date.today().isoformat()


def build_md(d):
    date = d.get("date") or _today()
    L = []
    L.append(FIRM)
    L.append("")
    L.append(f"# {d.get('title', 'Independent Structuring Opinion')}")
    if d.get("qualifier"):
        L.append(f"*({d['qualifier']})*")
    L.append("")
    L.append(f"**Client Reference:** {d.get('client_reference', 'Redacted')}  ")
    L.append(f"**Date:** {date}  ")
    L.append(f"**Version:** {d.get('version', '1.0.0')}  ")
    L.append(f"**Classification:** {d.get('classification', 'Confidential')}")
    L.append("")
    dr = d.get("documents_reviewed", [])
    if dr:
        L.append("**Documents Reviewed:**")
        L += [f"- {x}" for x in dr]
        L.append("")

    L.append("## About VeriDex Advisory")
    L.append("VeriDex Advisory — Legal is an independent advisory practice "
             "providing intelligence, oversight, and senior-level structuring "
             "judgment across corporate, tax, and securities matters. The firm "
             "operates independently of capital providers and intermediaries and "
             "delivers objective professional judgment rather than advocacy. " + MP)
    L.append("")

    L.append("## Purpose of This Report")
    L.append(d.get("purpose", ""))
    L.append("")

    L.append("## Scope of Review")
    for s in d.get("scope", []):
        L.append(f"- {s}")
    L.append("")

    if d.get("assumptions"):
        L.append("## Assumptions & Information Relied Upon")
        for a in d["assumptions"]:
            L.append(f"- **[{a.get('label', 'Management Assumption')}]** "
                     f"{a.get('text', '')}")
        L.append("")

    L.append("## Analysis")
    for ws in d.get("analysis", []):
        L.append(f"### {ws.get('workstream', 'Workstream')}")
        for it in ws.get("items", []):
            L.append(f"- **[{it.get('label', 'Opinion')}]** {it.get('text', '')}")
        L.append("")

    if d.get("recommended_structure"):
        L.append("## Recommended Structure")
        L.append(d["recommended_structure"])
        L.append("")
        L.append("> Insert the structure diagram (structure_diagram.py) and the "
                 "scored options table (entity_recommender.py) here.")
        L.append("")

    L.append("## Independent Opinion Statement")
    L.append(d.get("opinion_statement", ""))
    L.append("")

    if d.get("risks"):
        L.append("## Risk Register")
        L.append("| ID | Category | Description | P | I | Mitigation | Owner | "
                 "KPI | Residual |")
        L.append("|----|----------|-------------|---|---|------------|-------|"
                 "-----|----------|")
        for i, r in enumerate(d["risks"], 1):
            L.append(f"| R{i} | {r.get('category', '')} | "
                     f"{r.get('description', '')} | {r.get('probability', '')} | "
                     f"{r.get('impact', '')} | {r.get('mitigation', '')} | "
                     f"{r.get('owner', '')} | {r.get('kpi', '')} | "
                     f"{r.get('residual', '')} |")
        L.append("")
        L.append("_P/I on a 1-5 scale; Residual = post-mitigation._")
        L.append("")

    if d.get("next_steps"):
        L.append("## Recommended Next Steps & Required Sign-offs")
        for s in d["next_steps"]:
            L.append(f"- {s}")
        L.append("")

    L.append("## Non-Reliance & Limitation of Responsibility")
    L.append("This report is practitioner work-product prepared for the client's "
             "internal decision-making. It does not constitute legal, tax, or "
             "investment advice, creates no solicitor-client relationship, and "
             "must not be relied upon by any party for executing transactions or "
             "making legal, tax, or regulatory decisions without a separate "
             "written engagement defining scope and reliance. Statutory rates, "
             "thresholds, and instruments change; every legal proposition is "
             "as-at the stated date and must be confirmed against the current "
             "primary source and the relevant licensed professional.")
    L.append("")
    L.append("## Professional Advisory Invitation")
    L.append("Should stakeholders wish to obtain a definitive structuring "
             "opinion, formal legal/tax opinions, or execution support, VeriDex "
             "Advisory would welcome the opportunity to discuss a formal "
             "engagement tailored to the venture's objectives and complexity.")
    L.append("")
    L.append("## Confidentiality")
    L.append("This report is confidential and proprietary to VeriDex Advisory "
             "and may not be reproduced or relied upon by third parties without "
             "prior written consent.")
    return "\n".join(L)


def main(argv=None):
    p = argparse.ArgumentParser(description="Build a VeriDex structuring opinion.")
    p.add_argument("-i", "--input")
    p.add_argument("-o", "--out", help="Write markdown to this path")
    p.add_argument("--example", action="store_true")
    args = p.parse_args(argv)
    if args.example:
        print(json.dumps(_example(), indent=2))
        return 0
    d = _example()
    if args.input:
        with open(args.input) as f:
            d = json.load(f)
    md = build_md(d)
    if args.out:
        with open(args.out, "w") as f:
            f.write(md + "\n")
        print(f"Wrote {args.out} ({len(md)} chars).")
    else:
        print(md)
    if not args.input:
        print("\n(No --input; built from the example engagement.)",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
