#!/usr/bin/env python3
"""Write an OptiCutter (opticutter.com) sheet-import CSV from a list of parts.

Format (from https://www.opticutter.com/public/doc/import): the first column is a key.
N plan name, M material, K kerf, S stock (length, width, qty, grain), P part (length,
width, qty, grain, label), @ comment row. A plain "Length,Width,Qty" header is rejected.
Length runs along the grain; grain 'h' on stock and parts stops the optimizer rotating them.

Use from a *_drawings.py script:
    import sys, os; sys.path.insert(0, os.path.dirname(__file__))
    from optimizer_csv import write_csv
    write_csv(path, "Plan name", "3/4 in plywood", sheets=1,
              parts=[("Side", 2, 66.5, 11), ...])   # (label, qty, length, width) in inches
"""
import os


def write_csv(path, plan, material, sheets, parts, stock=(96, 48), kerf=0.125, grain="h"):
    names = [p[0] for p in parts]
    assert len(names) == len(set(names)), "duplicate part labels: merge them into one row with a qty"
    for label, qty, length, width in parts:
        assert qty >= 1 and length > 0 and width > 0 and "," not in label, f"bad part {label!r}"
        assert max(length, width) <= max(stock) and min(length, width) <= min(stock), f"{label} does not fit the sheet"
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"N,{plan}\nM,{material}\nK,{kerf:g}\n@,Length,Width,Quantity,Grain,Label\n")
        f.write(f"S,{stock[0]:g},{stock[1]:g},{sheets},{grain}\n")
        for label, qty, length, width in parts:
            f.write(f"P,{length:.4f},{width:.4f},{qty},{grain},{label}\n")
    print("wrote", os.path.relpath(path))
