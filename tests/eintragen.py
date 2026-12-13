#!/usr/bin/env python3
"""Trägt einen fertigen Block in inhalte/index.json ein und hakt ihn in THEMENPLAN.md ab.
Aufruf: python3 tests/eintragen.py analysis/bestimmtes-integral.md"""
import json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent
datei = sys.argv[1]
bereich = datei.split("/")[0]
idx = W / "inhalte" / "index.json"
d = json.loads(idx.read_text(encoding="utf-8"))
b = next(x for x in d["bereiche"] if x["id"] == bereich)
if datei not in b["bloecke"]:
    # Reihenfolge wie im Themenplan
    plan = (W / "THEMENPLAN.md").read_text(encoding="utf-8")
    pos = lambda f: plan.find(f"`{f}`") if f"`{f}`" in plan else 10**9
    b["bloecke"] = sorted(b["bloecke"] + [datei], key=pos)
idx.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
plan = W / "THEMENPLAN.md"
zeilen = plan.read_text(encoding="utf-8").split("\n")
zeilen = [z.replace("| ⬜", "| ✅", 1) if f"`{datei}`" in z else z for z in zeilen]
plan.write_text("\n".join(zeilen), encoding="utf-8")
print(b["bloecke"])
