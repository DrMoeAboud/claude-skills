#!/usr/bin/env python3
"""entity_recommender.py — Score candidate structures against client priorities.

Stdlib only. Ranks candidate home-jurisdiction/entity structures using a weighted
scoring model. The attribute scores below are INDICATIVE (Opinion-level) starting
points synthesized from references/jurisdiction-profiles.md — adjust for the real
mandate. This is decision-support, NOT legal/tax advice.

Attributes (0-5, higher = better for that attribute):
  tax_efficiency, investor_readiness, low_cost, low_complexity,
  ip_protection, exit_flexibility

Input JSON (see --example) supplies the client's WEIGHTS (0-5) for each attribute.

Usage:
  python3 entity_recommender.py --example > intake.json
  python3 entity_recommender.py -i intake.json
  python3 entity_recommender.py -i intake.json --top 3 --json
"""
import argparse
import json
import sys

ATTRS = ["tax_efficiency", "investor_readiness", "low_cost",
         "low_complexity", "ip_protection", "exit_flexibility"]

# Indicative attribute scores (0-5) per candidate structure.
CANDIDATES = {
    "Canada CCPC (BC/Federal), single Opco": {
        "tax_efficiency": 5, "investor_readiness": 3, "low_cost": 4,
        "low_complexity": 5, "ip_protection": 3, "exit_flexibility": 3,
        "notes": "SR&ED refundable, SBD, LCGE; weaker for US VC. Best while "
                 "R&D-heavy and pre-US-round."},
    "Canada Holdco / Opco (CCPC)": {
        "tax_efficiency": 5, "investor_readiness": 3, "low_cost": 3,
        "low_complexity": 3, "ip_protection": 4, "exit_flexibility": 4,
        "notes": "Creditor protection + purification for LCGE; more admin."},
    "US Delaware C-corp (single)": {
        "tax_efficiency": 3, "investor_readiness": 5, "low_cost": 3,
        "low_complexity": 4, "ip_protection": 4, "exit_flexibility": 5,
        "notes": "US VC standard, QSBS; double tax on dividends; US filings."},
    "Delaware C-corp + Canadian R&D sub (flip/dual)": {
        "tax_efficiency": 4, "investor_readiness": 5, "low_cost": 2,
        "low_complexity": 2, "ip_protection": 4, "exit_flexibility": 5,
        "notes": "US VC + Canadian R&D; transfer pricing, CCPC usually lost, "
                 "flip is a taxable event — time it early."},
    "UK Ltd (SEIS/EIS)": {
        "tax_efficiency": 4, "investor_readiness": 4, "low_cost": 4,
        "low_complexity": 4, "ip_protection": 4, "exit_flexibility": 4,
        "notes": "Powerful UK angel reliefs; English law."},
    "Singapore Pte Ltd (APAC holdco)": {
        "tax_efficiency": 4, "investor_readiness": 4, "low_cost": 3,
        "low_complexity": 3, "ip_protection": 5, "exit_flexibility": 4,
        "notes": "No CGT, treaty network, IP regime; substance + local director."},
    "UAE DIFC/ADGM (MENA / Islamic finance)": {
        "tax_efficiency": 5, "investor_readiness": 3, "low_cost": 3,
        "low_complexity": 3, "ip_protection": 4, "exit_flexibility": 3,
        "notes": "9% CIT / free-zone 0% qualifying income; GCC capital; "
                 "common-law courts; substance conditions."},
    "BVI/Cayman Holdco + onshore Opco": {
        "tax_efficiency": 5, "investor_readiness": 4, "low_cost": 3,
        "low_complexity": 2, "ip_protection": 3, "exit_flexibility": 5,
        "notes": "Tax-neutral fund/holding standard; economic substance + CFC + "
                 "banking friction; pair with a real operating layer."},
    "LP Fund + GP + SPV(s)": {
        "tax_efficiency": 4, "investor_readiness": 5, "low_cost": 2,
        "low_complexity": 1, "ip_protection": 3, "exit_flexibility": 4,
        "notes": "Pooled capital / project vehicle (mirrors VeriDex fund shape); "
                 "LPA, PPM, carry/waterfall."},
}


def _example():
    return {
        "client": "NewCo (example)",
        "weights": {
            "tax_efficiency": 4, "investor_readiness": 5, "low_cost": 2,
            "low_complexity": 3, "ip_protection": 4, "exit_flexibility": 5,
        },
        "hard_constraints": [],  # e.g. ["needs SR&ED", "US VC only"]
    }


def score(weights):
    ranked = []
    wsum = sum(max(0, float(weights.get(a, 0))) for a in ATTRS) or 1.0
    for name, c in CANDIDATES.items():
        total = sum(float(weights.get(a, 0)) * c[a] for a in ATTRS)
        norm = round(100.0 * total / (wsum * 5), 1)  # 0-100
        ranked.append({"structure": name, "score": norm,
                       "raw": round(total, 1), "notes": c["notes"]})
    ranked.sort(key=lambda r: r["score"], reverse=True)
    return ranked


def render(client, ranked, top):
    out = [f"ENTITY / STRUCTURE RECOMMENDATION — {client}",
           "=" * 66,
           "Weighted score (0-100), higher = better fit to stated priorities.",
           "OPINION-LEVEL screen — not legal/tax advice. Confirm with counsel.",
           "-" * 66]
    for i, r in enumerate(ranked[:top], 1):
        out.append(f"{i}. {r['structure']}   [{r['score']}]")
        out.append(f"     {r['notes']}")
    out.append("=" * 66)
    out.append("Next: run tax_estimator.py + structure_diagram.py on the top "
               "options and present a scored comparison in the memo.")
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description="Score candidate structures.")
    p.add_argument("-i", "--input")
    p.add_argument("--top", type=int, default=5)
    p.add_argument("--json", action="store_true")
    p.add_argument("--example", action="store_true")
    args = p.parse_args(argv)
    if args.example:
        print(json.dumps(_example(), indent=2))
        return 0
    data = _example()
    if args.input:
        with open(args.input) as f:
            data = json.load(f)
    weights = data.get("weights", {})
    ranked = score(weights)
    client = data.get("client", "Client")
    if args.json:
        print(json.dumps({"client": client, "ranked": ranked}, indent=2))
    else:
        print(render(client, ranked, args.top))
    if not args.input:
        print("\n(No --input; ran built-in example.)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
