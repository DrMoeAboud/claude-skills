#!/usr/bin/env python3
"""structure_diagram.py — Render an entity structure diagram (Mermaid / Graphviz).

Stdlib only. Takes a JSON description of entities and ownership/flow edges and
emits a Mermaid flowchart (renders natively in Claude artifacts & GitHub) or a
Graphviz DOT string. Use it to draw holdco/opco/IP/SPV/fund topologies.

Input JSON (see --example):
{
  "title": "Proposed Structure",
  "nodes": [
    {"id": "founders", "label": "Founders", "type": "people"},
    {"id": "holdco", "label": "Holdco (BC)", "type": "holdco"},
    {"id": "opco", "label": "Opco (Canada, CCPC)", "type": "opco"},
    {"id": "ip", "label": "IP Holdco", "type": "ip"}
  ],
  "edges": [
    {"from": "founders", "to": "holdco", "label": "100% common"},
    {"from": "holdco", "to": "opco", "label": "100%"},
    {"from": "ip", "to": "opco", "label": "IP license (royalty)", "style": "dashed"}
  ]
}

Usage:
  python3 structure_diagram.py --example > structure.json
  python3 structure_diagram.py -i structure.json --format mermaid
  python3 structure_diagram.py -i structure.json --format dot
"""
import argparse
import json
import sys

SHAPES = {  # mermaid node shapes by type
    "people": ("([", "])"),
    "holdco": ("[", "]"),
    "opco": ("[", "]"),
    "ip": ("[(", ")]"),
    "spv": ("{{", "}}"),
    "fund": ("[/", "/]"),
    "default": ("[", "]"),
}


def _example():
    return {
        "title": "Proposed Structure — Delaware flip with Canadian R&D sub",
        "nodes": [
            {"id": "founders", "label": "Founders + Angels", "type": "people"},
            {"id": "usparent", "label": "US Parent (Delaware C-corp)",
             "type": "holdco"},
            {"id": "casub", "label": "Canadian Sub (R&D, SR&ED)", "type": "opco"},
            {"id": "ip", "label": "IP (held by US Parent)", "type": "ip"},
        ],
        "edges": [
            {"from": "founders", "to": "usparent", "label": "common / SAFEs"},
            {"from": "usparent", "to": "casub", "label": "100%"},
            {"from": "casub", "to": "ip",
             "label": "cost-plus R&D services", "style": "dashed"},
        ],
    }


def to_mermaid(d):
    lines = ["flowchart TD"]
    title = d.get("title")
    if title:
        lines.append(f"  %% {title}")
    for n in d["nodes"]:
        o, c = SHAPES.get(n.get("type", "default"), SHAPES["default"])
        label = n["label"].replace('"', "'")
        lines.append(f'  {n["id"]}{o}"{label}"{c}')
    for e in d["edges"]:
        arrow = "-.->" if e.get("style") == "dashed" else "-->"
        lbl = e.get("label")
        if lbl:
            lines.append(f'  {e["from"]} {arrow}|{lbl}| {e["to"]}')
        else:
            lines.append(f'  {e["from"]} {arrow} {e["to"]}')
    return "\n".join(lines)


def to_dot(d):
    lines = ["digraph structure {", '  rankdir=TB;',
             '  node [shape=box, fontname="Helvetica"];']
    if d.get("title"):
        lines.append(f'  label="{d["title"]}"; labelloc=t;')
    for n in d["nodes"]:
        shape = {"people": "ellipse", "ip": "cylinder", "spv": "hexagon",
                 "fund": "parallelogram"}.get(n.get("type"), "box")
        lines.append(f'  {n["id"]} [label="{n["label"]}", shape={shape}];')
    for e in d["edges"]:
        style = ' style=dashed' if e.get("style") == "dashed" else ""
        lbl = e.get("label", "")
        lines.append(f'  {e["from"]} -> {e["to"]} [label="{lbl}"{style}];')
    lines.append("}")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description="Entity structure diagram generator.")
    p.add_argument("-i", "--input")
    p.add_argument("--format", choices=["mermaid", "dot"], default="mermaid")
    p.add_argument("--example", action="store_true")
    args = p.parse_args(argv)
    if args.example:
        print(json.dumps(_example(), indent=2))
        return 0
    d = _example()
    if args.input:
        with open(args.input) as f:
            d = json.load(f)
    out = to_mermaid(d) if args.format == "mermaid" else to_dot(d)
    if args.format == "mermaid":
        print("```mermaid")
        print(out)
        print("```")
    else:
        print(out)
    if not args.input:
        print("\n(No --input; rendered built-in example.)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
