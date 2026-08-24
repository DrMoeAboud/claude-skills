#!/usr/bin/env python3
"""cap_table.py — Cap table + dilution modeling for a priced round.

Stdlib only. Computes fully-diluted ownership before and after a priced equity
round, including an optional pre-money option-pool top-up (the "pool shuffle").

Input JSON schema (see --example):
{
  "currency": "USD",
  "existing": [ {"holder": "Founder A", "shares": 4000000},
                {"holder": "Founder B", "shares": 4000000},
                {"holder": "ESOP (existing)", "shares": 1000000} ],
  "round": {
    "name": "Seed",
    "pre_money": 8000000,
    "investment": 2000000,
    "target_post_pool_pct": 0.10   # optional: top up ESOP to this % pre-money
  }
}

Usage:
  python3 cap_table.py --input captable.json
  python3 cap_table.py --example > captable.json && python3 cap_table.py -i captable.json
  python3 cap_table.py -i captable.json --json
"""
import argparse
import json
import sys


def _example():
    return {
        "currency": "USD",
        "existing": [
            {"holder": "Founder A", "shares": 4000000},
            {"holder": "Founder B", "shares": 4000000},
            {"holder": "ESOP (existing)", "shares": 1000000},
        ],
        "round": {
            "name": "Seed",
            "pre_money": 8000000,
            "investment": 2000000,
            "target_post_pool_pct": 0.10,
        },
    }


def compute(data):
    cur = data.get("currency", "USD")
    existing = data["existing"]
    rnd = data["round"]
    pre_shares = sum(h["shares"] for h in existing)
    pre_money = float(rnd["pre_money"])
    investment = float(rnd["investment"])
    if pre_shares <= 0:
        raise ValueError("existing shares must be > 0")
    if pre_money <= 0:
        raise ValueError("pre_money must be > 0")

    # Optional pre-money option-pool top-up: pool is enlarged BEFORE pricing,
    # so the new pool shares dilute existing holders, not the new investor.
    pool_shares_added = 0
    target = rnd.get("target_post_pool_pct")
    # Base fully-diluted pre-round share count used to price the round:
    fd_pre = pre_shares
    if target:
        # Solve pool so that new pool / (pre_shares + pool) = target
        # pool = target*pre_shares / (1 - target)
        t = float(target)
        if not (0 < t < 1):
            raise ValueError("target_post_pool_pct must be between 0 and 1")
        pool_shares_added = round(t * pre_shares / (1 - t))
        fd_pre = pre_shares + pool_shares_added

    price = pre_money / fd_pre
    new_shares = investment / price
    post_shares = fd_pre + new_shares
    post_money = pre_money + investment

    rows = []
    for h in existing:
        rows.append({"holder": h["holder"], "shares": h["shares"]})
    if pool_shares_added:
        rows.append({"holder": "ESOP (new pool)", "shares": pool_shares_added})
    rows.append({"holder": f"{rnd.get('name', 'New')} Investor(s)",
                 "shares": round(new_shares)})

    for r in rows:
        r["pct_pre"] = _pct(r["shares"], fd_pre) if r["holder"] != \
            f"{rnd.get('name', 'New')} Investor(s)" else 0.0
        r["pct_post"] = _pct(r["shares"], post_shares)

    return {
        "currency": cur,
        "price_per_share": round(price, 6),
        "pre_money": pre_money,
        "investment": investment,
        "post_money": post_money,
        "pool_shares_added": pool_shares_added,
        "fd_shares_pre": fd_pre,
        "fd_shares_post": round(post_shares),
        "investor_pct_post": _pct(new_shares, post_shares),
        "rows": rows,
    }


def _pct(part, whole):
    return round(100.0 * part / whole, 2) if whole else 0.0


def render(res):
    c = res["currency"]
    out = []
    out.append(f"CAP TABLE & DILUTION  ({c})")
    out.append("=" * 60)
    out.append(f"Pre-money:   {c} {res['pre_money']:,.0f}")
    out.append(f"Investment:  {c} {res['investment']:,.0f}")
    out.append(f"Post-money:  {c} {res['post_money']:,.0f}")
    out.append(f"Price/share: {c} {res['price_per_share']:,.6f}")
    if res["pool_shares_added"]:
        out.append(f"ESOP top-up: {res['pool_shares_added']:,} shares "
                   f"(pre-money — dilutes existing holders)")
    out.append(f"FD shares pre/post: {res['fd_shares_pre']:,} / "
               f"{res['fd_shares_post']:,}")
    out.append(f"Investor ownership post: {res['investor_pct_post']}%")
    out.append("-" * 60)
    out.append(f"{'Holder':<28}{'Shares':>14}{'% pre':>8}{'% post':>8}")
    out.append("-" * 60)
    for r in res["rows"]:
        pct_pre = f"{r['pct_pre']}" if r["pct_pre"] else "-"
        out.append(f"{r['holder']:<28}{r['shares']:>14,}{pct_pre:>8}"
                   f"{r['pct_post']:>8}")
    out.append("=" * 60)
    out.append("NOTE: illustrative model. Verify against the executed financing "
               "docs. Label figures as Forecast/Scenario per VeriDex taxonomy.")
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description="Cap table + dilution model.")
    p.add_argument("-i", "--input", help="Path to input JSON")
    p.add_argument("--json", action="store_true", help="Emit JSON")
    p.add_argument("--example", action="store_true",
                   help="Print an example input JSON and exit")
    args = p.parse_args(argv)

    if args.example:
        print(json.dumps(_example(), indent=2))
        return 0
    if not args.input:
        print(json.dumps(compute(_example()), indent=2) if args.json
              else render(compute(_example())))
        print("\n(No --input given; ran the built-in example.)", file=sys.stderr)
        return 0
    with open(args.input) as f:
        data = json.load(f)
    res = compute(data)
    print(json.dumps(res, indent=2) if args.json else render(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
