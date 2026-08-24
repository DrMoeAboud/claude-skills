#!/usr/bin/env python3
"""tax_estimator.py — Rough effective corporate-tax comparison across jurisdictions.

Stdlib only. Produces an INDICATIVE headline corporate-income-tax comparison for a
given taxable profit, to frame a structuring discussion. Rates are illustrative
placeholders and MUST be replaced with current, verified statutory rates for the
specific year and sub-jurisdiction. This is NOT tax advice.

Built-in indicative headline CIT rates (combined where noted). VERIFY BEFORE USE.
  ca_ccpc_sbd : Canada CCPC small-business rate (first ~C$500k)  ~0.11
  ca_general  : Canada general combined                          ~0.26
  us_de       : US federal (21%) + indicative state              ~0.25
  uk          : UK main rate                                     ~0.25
  sg          : Singapore headline                               ~0.17
  ie          : Ireland trading rate                             ~0.125
  uae_fz      : UAE free-zone qualifying income                  ~0.00
  uae_std     : UAE standard federal                             ~0.09
  bvi_cayman  : tax-neutral                                      ~0.00

Usage:
  python3 tax_estimator.py --profit 1000000
  python3 tax_estimator.py --scenario scenario.json
  python3 tax_estimator.py --profit 500000 --only ca_ccpc_sbd,us_de,sg --json
"""
import argparse
import json
import sys

RATES = {
    "ca_ccpc_sbd": ("Canada CCPC (SBD, first ~C$500k)", 0.11),
    "ca_general": ("Canada general (combined)", 0.26),
    "us_de": ("US Delaware C-corp (fed+state, indic.)", 0.25),
    "uk": ("UK Ltd (main rate)", 0.25),
    "sg": ("Singapore Pte Ltd (headline)", 0.17),
    "ie": ("Ireland (trading rate)", 0.125),
    "uae_fz": ("UAE free-zone (qualifying income)", 0.00),
    "uae_std": ("UAE standard federal", 0.09),
    "bvi_cayman": ("BVI/Cayman (tax-neutral)", 0.00),
}


def estimate(profit, keys=None, currency="USD"):
    keys = keys or list(RATES.keys())
    rows = []
    for k in keys:
        if k not in RATES:
            continue
        label, rate = RATES[k]
        tax = profit * rate
        rows.append({"key": k, "label": label, "rate": rate,
                     "tax": round(tax, 2), "after_tax": round(profit - tax, 2)})
    rows.sort(key=lambda r: r["tax"])
    return {"currency": currency, "profit": profit, "rows": rows}


def render(res):
    c = res["currency"]
    out = [f"INDICATIVE CORPORATE TAX COMPARISON  ({c})",
           "=" * 68,
           f"Taxable profit: {c} {res['profit']:,.0f}",
           "PLACEHOLDER rates — VERIFY current statutory rates before reliance.",
           "-" * 68,
           f"{'Structure':<40}{'Rate':>7}{'Tax':>12}   {'After-tax':>9}"]
    out.append("-" * 68)
    for r in res["rows"]:
        out.append(f"{r['label']:<40}{r['rate']*100:>6.1f}%"
                   f"{r['tax']:>12,.0f}   {r['after_tax']:>,.0f}")
    out.append("=" * 68)
    out.append("Ignores: dividends/withholding, integration, PE, transfer "
               "pricing, credits (SR&ED/QSBS/EIS), passive-income grinds, "
               "Pillar Two. Label results as Forecast/Scenario; escalate to "
               "cross-border tax counsel.")
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description="Indicative CIT comparison.")
    p.add_argument("--profit", type=float, help="Taxable profit")
    p.add_argument("--scenario", help="JSON with {profit, currency, only:[...]}")
    p.add_argument("--only", help="Comma list of rate keys")
    p.add_argument("--currency", default="USD")
    p.add_argument("--json", action="store_true")
    p.add_argument("--list", action="store_true", help="List rate keys and exit")
    args = p.parse_args(argv)

    if args.list:
        for k, (label, rate) in RATES.items():
            print(f"{k:<14}{rate*100:>5.1f}%  {label}")
        return 0

    profit, currency, keys = 1000000.0, args.currency, None
    if args.scenario:
        with open(args.scenario) as f:
            s = json.load(f)
        profit = float(s.get("profit", profit))
        currency = s.get("currency", currency)
        keys = s.get("only")
    if args.profit is not None:
        profit = args.profit
    if args.only:
        keys = [k.strip() for k in args.only.split(",") if k.strip()]

    res = estimate(profit, keys, currency)
    print(json.dumps(res, indent=2) if args.json else render(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
