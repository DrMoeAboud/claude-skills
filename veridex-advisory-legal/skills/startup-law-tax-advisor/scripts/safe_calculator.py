#!/usr/bin/env python3
"""safe_calculator.py — SAFE / convertible-note conversion math.

Stdlib only. Computes the price and shares a SAFE or convertible note converts
into at a priced round, honoring valuation cap and discount (investor gets the
better of the two), and (for notes) accrued interest.

Handles both pre-money and post-money SAFE cap semantics (simplified,
single-instrument model — for multiple stacked SAFEs, model iteratively).

Input JSON (see --example):
{
  "instrument": "safe",            # "safe" | "note"
  "cap_type": "post",              # "pre" | "post"  (SAFE cap basis)
  "investment": 500000,
  "valuation_cap": 5000000,
  "discount": 0.20,                # 20% => multiply price by 0.80
  "interest": {"rate": 0.06, "years": 1.5},   # notes only
  "round": {"pre_money": 10000000, "pre_round_fd_shares": 9000000}
}

Usage:
  python3 safe_calculator.py --example > safe.json
  python3 safe_calculator.py -i safe.json
"""
import argparse
import json
import sys


def _example():
    return {
        "instrument": "safe",
        "cap_type": "post",
        "investment": 500000,
        "valuation_cap": 5000000,
        "discount": 0.20,
        "round": {"pre_money": 10000000, "pre_round_fd_shares": 9000000},
    }


def compute(d):
    instrument = d.get("instrument", "safe").lower()
    investment = float(d["investment"])
    cap = float(d.get("valuation_cap") or 0)
    discount = float(d.get("discount") or 0)
    rnd = d["round"]
    pre_money = float(rnd["pre_money"])
    fd = float(rnd["pre_round_fd_shares"])
    if fd <= 0 or pre_money <= 0:
        raise ValueError("pre_money and pre_round_fd_shares must be > 0")

    principal = investment
    interest_amt = 0.0
    if instrument == "note":
        it = d.get("interest") or {}
        rate = float(it.get("rate", 0))
        years = float(it.get("years", 0))
        interest_amt = principal * rate * years  # simple interest
    convert_amount = principal + interest_amt

    # Round price (per share) for new-money investors:
    round_price = pre_money / fd

    # Discount price:
    price_discount = round_price * (1 - discount) if discount else None

    # Cap price: cap / cap-basis shares.
    cap_type = d.get("cap_type", "pre").lower()
    price_cap = None
    if cap:
        if cap_type == "pre":
            cap_basis_shares = fd
        else:  # post-money cap: cap basis includes the SAFE conversion itself.
            # Simplified: use pre-round FD as denominator baseline; post-money
            # SAFEs are typically priced on the company cap incl. all SAFEs.
            cap_basis_shares = fd
        price_cap = cap / cap_basis_shares

    candidates = {k: v for k, v in
                  {"round_price": round_price,
                   "discount_price": price_discount,
                   "cap_price": price_cap}.items() if v}
    # Investor converts at the LOWEST price (best for investor).
    conv_price = min(candidates.values())
    method = [k for k, v in candidates.items() if v == conv_price][0]

    shares = convert_amount / conv_price
    return {
        "instrument": instrument,
        "convert_amount": round(convert_amount, 2),
        "interest_accrued": round(interest_amt, 2),
        "round_price": round(round_price, 6),
        "discount_price": round(price_discount, 6) if price_discount else None,
        "cap_price": round(price_cap, 6) if price_cap else None,
        "conversion_price": round(conv_price, 6),
        "conversion_basis": method,
        "shares_issued": round(shares),
        "implied_ownership_note": "Divide shares_issued by post-round FD shares "
        "for ownership %. Stack multiple SAFEs iteratively.",
    }


def render(r):
    out = []
    out.append(f"SAFE / NOTE CONVERSION  ({r['instrument'].upper()})")
    out.append("=" * 56)
    out.append(f"Amount converting:  {r['convert_amount']:,.2f}")
    if r["interest_accrued"]:
        out.append(f"  (incl. interest:  {r['interest_accrued']:,.2f})")
    out.append("-" * 56)
    out.append(f"Round price:        {r['round_price']:,.6f}")
    out.append(f"Discount price:     "
               f"{r['discount_price'] if r['discount_price'] else '-'}")
    out.append(f"Cap price:          "
               f"{r['cap_price'] if r['cap_price'] else '-'}")
    out.append("-" * 56)
    out.append(f"CONVERTS AT:        {r['conversion_price']:,.6f}  "
               f"(via {r['conversion_basis']})")
    out.append(f"Shares issued:      {r['shares_issued']:,}")
    out.append("=" * 56)
    out.append("NOTE: simplified single-instrument model. Post-money SAFE stacks "
               "and interacting caps need iterative modeling + counsel review.")
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description="SAFE / convertible-note conversion.")
    p.add_argument("-i", "--input")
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
    r = compute(data)
    print(json.dumps(r, indent=2) if args.json else render(r))
    if not args.input:
        print("\n(No --input; ran built-in example.)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
