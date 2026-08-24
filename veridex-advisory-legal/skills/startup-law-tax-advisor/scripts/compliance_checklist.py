#!/usr/bin/env python3
"""compliance_checklist.py — Formation & ongoing-compliance checklist generator.

Stdlib only. Emits a jurisdiction- and entity-aware formation/compliance
checklist (Markdown or JSON) to attach to a structuring memo. Items are
INDICATIVE and general — confirm current requirements with local counsel and the
relevant registry/regulator. NOT legal advice.

Usage:
  python3 compliance_checklist.py --list
  python3 compliance_checklist.py --jurisdiction CA-BC --entity corp
  python3 compliance_checklist.py -j US-DE -e ccorp --json
"""
import argparse
import json
import sys

COMMON = [
    "Confirm founders'/contractors' IP assignment executed (all contributors)",
    "Adopt founders' agreement / shareholders' agreement (vesting, ROFR, "
    "drag/tag, transfer restrictions)",
    "Issue founder equity at fair value; set vesting (4yr / 1yr cliff)",
    "Establish option pool; adopt equity incentive plan",
    "Open corporate bank account; adopt banking resolutions",
    "Set up bookkeeping; register for indirect tax where customers are "
    "(GST/HST/VAT/sales tax)",
    "Maintain minute book / corporate registers (directors, shareholders, "
    "transfers)",
    "Calendar annual filings, tax returns, and securities exempt-distribution "
    "reports",
    "Data-protection/privacy posture (GDPR/PIPEDA/CCPA as applicable)",
]

JURIS = {
    "CA-BC": {
        "name": "British Columbia, Canada",
        "items": [
            "Incorporate under BCBCA (Registry: BC Registries / OneStop)",
            "Confirm CCPC status preserved (Canadian control) for SR&ED/SBD/LCGE",
            "Register extra-provincially where you carry on business",
            "Set up SR&ED documentation from day one (technical + financial)",
            "File exempt-distribution report (Form 45-106F1) with BCSC for any "
            "private placement",
            "Consider BC digital-media / R&D provincial credits",
        ],
    },
    "CA-ON": {
        "name": "Ontario, Canada",
        "items": [
            "Incorporate under OBCA (or CBCA federally) — Ontario Business "
            "Registry",
            "Confirm CCPC status for SR&ED/SBD/LCGE",
            "File Form 45-106F1 with the OSC for private placements",
            "Note Ontario ESA non-compete ban (Bill 27) — use non-solicit/NDA",
        ],
    },
    "CA-FED": {
        "name": "Canada (Federal, CBCA)",
        "items": [
            "Incorporate with Corporations Canada (CBCA)",
            "File federal annual return; maintain ISC (individuals with "
            "significant control) register",
            "Register extra-provincially in each province of operation",
            "Confirm CCPC status for federal incentives",
        ],
    },
    "US-DE": {
        "name": "United States — Delaware C-corp",
        "items": [
            "File Certificate of Incorporation (DE Div. of Corporations)",
            "Adopt bylaws; hold organizational board consent; issue stock",
            "File 83(b) elections within 30 DAYS of restricted-stock grants",
            "Confirm QSBS (§1202) eligibility; start the 5-year clock",
            "File Form D (Reg D) within 15 days of first sale; blue-sky filings",
            "Pay DE franchise tax; obtain EIN; register in states with nexus",
            "Adopt equity incentive plan (ISO/NSO); Rule 701 compliance",
        ],
    },
    "UK": {
        "name": "United Kingdom — Ltd",
        "items": [
            "Incorporate at Companies House; file confirmation statement annually",
            "Obtain SEIS/EIS advance assurance before the round (if eligible)",
            "Maintain PSC (persons of significant control) register",
            "Register for corporation tax (HMRC); VAT if over threshold",
            "Comply with financial-promotion rules for any fundraising",
        ],
    },
    "SG": {
        "name": "Singapore — Pte Ltd",
        "items": [
            "Incorporate with ACRA (BizFile); appoint a resident director",
            "Register with IRAS; note startup/partial tax exemptions",
            "Confirm any securities-offer exemption (SFA) with MAS guidance",
            "Maintain register of registrable controllers",
        ],
    },
    "AE-DIFC": {
        "name": "UAE — DIFC / ADGM",
        "items": [
            "Incorporate in DIFC/ADGM (common-law); obtain commercial licence",
            "Assess free-zone 'qualifying income' 0% eligibility + substance",
            "Register with the Federal Tax Authority (9% CIT; small-biz relief)",
            "Confirm any Shariah-governance requirements if applicable",
        ],
    },
    "OFFSHORE": {
        "name": "BVI / Cayman — Holding / Fund",
        "items": [
            "Incorporate BVI Business Company / Cayman exempted company",
            "Assess economic-substance obligations for relevant activities",
            "Check home-country CFC attribution for owners",
            "Appoint registered agent/office; AML/KYC on all subscribers",
            "For funds: LPA, PPM, subscription docs, administrator, auditor",
        ],
    },
}


def build(juris, entity):
    j = JURIS.get(juris.upper())
    if not j:
        raise ValueError(f"Unknown jurisdiction '{juris}'. Use --list.")
    return {
        "jurisdiction": juris.upper(),
        "jurisdiction_name": j["name"],
        "entity": entity,
        "jurisdiction_items": j["items"],
        "common_items": COMMON,
    }


def render(res):
    out = [f"# Formation & Compliance Checklist — {res['jurisdiction_name']}",
           f"_Entity: {res['entity']} · Jurisdiction code: {res['jurisdiction']}_",
           "",
           "> INDICATIVE and general. Confirm current requirements with local "
           "counsel and the relevant registry/regulator. Not legal advice.",
           "",
           "## Jurisdiction-specific"]
    for it in res["jurisdiction_items"]:
        out.append(f"- [ ] {it}")
    out.append("")
    out.append("## Common (all structures)")
    for it in res["common_items"]:
        out.append(f"- [ ] {it}")
    out.append("")
    out.append("_Generated by VeriDex Advisory — Legal · startup-law-tax-advisor_")
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description="Formation/compliance checklist.")
    p.add_argument("-j", "--jurisdiction", default="CA-BC")
    p.add_argument("-e", "--entity", default="corp")
    p.add_argument("--json", action="store_true")
    p.add_argument("--list", action="store_true",
                   help="List jurisdiction codes and exit")
    args = p.parse_args(argv)
    if args.list:
        for code, j in JURIS.items():
            print(f"{code:<10} {j['name']}")
        return 0
    res = build(args.jurisdiction, args.entity)
    print(json.dumps(res, indent=2) if args.json else render(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
