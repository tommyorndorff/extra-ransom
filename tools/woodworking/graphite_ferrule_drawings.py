#!/usr/bin/env python3
"""Drawings for the graphite ferrule page.

Usage: python3 tools/woodworking/graphite_ferrule_drawings.py
Writes public/static/rod-tools/graphite-ferrules/{pattern,joint}.svg
Dimensions in inches. The pattern is true scale at 72 px per inch:

  python3 tools/woodworking/print_tiles.py \\
    public/static/rod-tools/graphite-ferrules/pattern.svg --ppi 72 --grid

The cloth pattern is the one Bob Clay draws for the female ferrule of an 11 ft
7/8 wt spey rod's butt joint (video, "Composite Ferrule Construction"). It is
specific to that rod's size: measure your own (see the page).
"""
import math
import os

from modern_craftsman_drawings import Drawing, frac

# Along the rod, from the end that is glued to the female's own section.
WASTE = 0.25
SOCKET = 1.5             # female length glued to its own section (stated)
SLIDE = 2.375            # male 2¼ plus ⅛ that is cut off later (stated)
MALE = 2.25              # finished male (stated)
LENGTH = WASTE + SOCKET + SLIDE + WASTE
JOINT = WASTE + SOCKET   # where the two rod sections meet

# Around the rod.
PERIMETER = 1.375        # one turn of the butt joint (stated)
PLY = 0.010              # 5.7 oz plain-weave graphite (stated)
WRAPS = 6                # (stated)
W_MAX = 9.25             # cloth for six turns (stated)
W_SOCKET = 1.75          # one turn and a margin (stated)
W_MOUTH = 3.25           # two turns and a margin (stated)
FULL_TO = JOINT + 1.0    # full thickness from ¼″ before the joint to 1″ past it

# (around, along), closed.
PATTERN = [(0, 0), (W_SOCKET, 0), (W_MAX, JOINT - WASTE), (W_MAX, FULL_TO),
           (W_MOUTH, LENGTH), (0, LENGTH)]


def wrap_width(perimeter, ply, turns):
    """Cloth to make `turns` wraps, each one bigger than the last (derived)."""
    return turns * perimeter + math.pi * ply * turns * (turns - 1)


def check():
    assert LENGTH == 4.375
    assert abs(wrap_width(PERIMETER, PLY, WRAPS) - W_MAX) < 0.1
    assert W_SOCKET >= PERIMETER and W_MOUTH >= 2 * PERIMETER
    assert WASTE < JOINT - WASTE < JOINT < FULL_TO < LENGTH - WASTE


def pattern(out):
    d = Drawing(1010, 470, 130, 80, s=72)
    d.poly(PATTERN, "face")
    for a, label in ((WASTE, "waste"), (JOINT, "joint: the two sections meet here"),
                     (LENGTH - WASTE, "waste")):
        d.line(0, a, W_MAX, a)
        d.text(d.x(W_MAX) + 8, d.y(a) + 4, label, "n", "start")
    d.text(d.x(3.0), d.y(1.0), "glued to its own section")
    d.text(d.x(5.4), d.y(2.35), f"full {WRAPS} turns")
    d.text(d.x(1.6), d.y(3.2), "slides over the male")
    d.dim_h(0, W_MAX, 40, f"{frac(W_MAX)} ({WRAPS} turns)", pyo=d.y(0))
    d.dim_h(0, W_SOCKET, 68, frac(W_SOCKET), pyo=d.y(0))
    d.dim_h(0, W_MOUTH, d.y(LENGTH) + 30, frac(W_MOUTH), pyo=d.y(LENGTH), below=True)
    d.dim_v(0, LENGTH, 52, frac(LENGTH), pxo=d.x(0))
    d.dim_v(0, JOINT, 92, frac(JOINT), pxo=d.x(0))
    d.dim_v(JOINT, LENGTH, 92, frac(LENGTH - JOINT), pxo=d.x(0))
    d.text(505, 455, "Female ferrule cloth, true scale. The left edge goes on the rod first.", "h")
    d.save(os.path.join(out, "pattern.svg"), "Wrap pattern for the female graphite ferrule")


def joint(out):
    """Side view of the finished joint. Lengths to scale, diameters not."""
    d = Drawing(760, 260, 60, 70, s=90)
    rod, male_t, fem_t = 0.42, 0.07, 0.10
    y0, y1 = 0.35, 0.35 + rod
    end = SLIDE + SOCKET                                   # female's upper end
    d.rect(-0.4, y0, MALE, y1, "leg")                      # lower (butt) section
    d.rect(0, y0 - male_t, MALE, y0, "pull")               # male sleeve
    d.rect(0, y1, MALE, y1 + male_t, "pull")
    d.rect(MALE + 0.125, y0, end + 2.0, y1, "wood")        # upper section
    for a, b in ((y0 - male_t - fem_t, y0 - male_t), (y1 + male_t, y1 + male_t + fem_t)):
        d.rect(0, a, end, b, "spacer")                     # female
    d.dim_h(0, MALE, 40, f"male {frac(MALE)}", pyo=d.y(y0 - male_t - fem_t))
    d.dim_h(SLIDE, end, 40, f"glued on {frac(SOCKET)}", pyo=d.y(y0 - male_t - fem_t))
    base = d.y(y1 + male_t + fem_t)
    d.leader(d.x(0.6), d.y(y1 + male_t / 2), d.x(0.2), base + 45, "male sleeve, glued to the lower section")
    d.leader(d.x(3.0), base, d.x(3.0), base + 70, "female, glued to the upper section")
    d.leader(d.x(MALE + 0.06), d.y(y0 + rod / 2), d.x(4.4), base + 45, "⅛″ gap")
    d.text(d.x(-0.4), 235, "← butt", "n", "start")
    d.text(d.x(end + 2.0), 235, "tip →", "n", "end")
    d.save(os.path.join(out, "joint.svg"), "Section through the finished graphite ferrule joint")


def main():
    check()
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out = os.path.join(root, "public", "static", "rod-tools", "graphite-ferrules")
    os.makedirs(out, exist_ok=True)
    pattern(out)
    joint(out)
    print(f"pattern {frac(W_MAX)} x {frac(LENGTH)}; "
          f"{WRAPS} turns need {wrap_width(PERIMETER, PLY, WRAPS):.2f}″ (derived), "
          f"wall {PLY * WRAPS:.3f}″ nominal")


if __name__ == "__main__":
    main()
