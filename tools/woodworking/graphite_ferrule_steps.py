#!/usr/bin/env python3
"""Step-by-step figures for the graphite ferrule page.

Usage: python3 tools/woodworking/graphite_ferrule_steps.py
Writes public/static/rod-tools/graphite-ferrules/step{1..6}-*.svg and fixtures.svg

Schematic side views: lengths along the rod are to scale, diameters and layer
thicknesses are exaggerated. x is in inches from the male sleeve's butt-side
end; the mark the section is built to is at x = SLIDE. The lower (butt)
section runs to the left, the stub to the right.
"""
import os

from graphite_ferrule_drawings import (LENGTH, MALE, SLIDE, SOCKET, WASTE, WRAPS,
                                       W_MAX)
from modern_craftsman_drawings import Drawing, frac

STUB = 1.75                              # rod left past the mark (stated)
STUB_END = SLIDE + STUB
S = 100                                  # px per inch
ROD = 0.34                               # half-height of the cane, exaggerated
LEFT = -0.9

CSS = """<style>
  .cane{fill:#e2bd84;stroke:#4a3320;stroke-width:1.2}
  .bore{fill:#fff;stroke:#7a6a5a;stroke-width:1;stroke-dasharray:4 3}
  .wrap{fill:#a9d8ee;stroke:#2d7fa6;stroke-width:1}
  .braid{fill:#55504c;stroke:#222;stroke-width:1}
  .cloth{fill:#777069;stroke:#222;stroke-width:1}
  .weave{stroke:#bdb7b0;stroke-width:.8}
  .shrink{fill:none;stroke:#d2691e;stroke-width:2.2}
  .mask{fill:#f3e2a0;stroke:#9a842c;stroke-width:1}
  .mark{stroke:#c0271c;stroke-width:2}
  .move{stroke:#c0271c;stroke-width:2.4;fill:none}
  .heat{stroke:#d2691e;stroke-width:1.6;fill:none}
  .epoxy{fill:#f0b429;fill-opacity:.35;stroke:#b07d10;stroke-width:1}
  .thread{stroke:#8c2f39;stroke-width:1.6}
  .p{font:600 13px 'Helvetica Neue',Arial,sans-serif;fill:#222}
</style>
<defs><marker id="m" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="5" markerHeight="5" orient="auto">
  <path d="M0,0 L8,4 L0,8 z" fill="#c0271c"/></marker></defs>"""


class Fig(Drawing):
    """A stack of panels; `cy` is the rod centreline of the current one, in px."""

    def __init__(self, height, width=780):
        super().__init__(width, height, 40 - LEFT * S, 0, s=S)
        self.cy = 0

    def y(self, v):                      # v: inches above/below the centreline
        return self.cy + v * self.s

    def panel(self, top, title):
        self.text(14, top + 18, title, "p", "start")
        self.cy = top + 100

    def note(self, x, y, s, anchor="middle"):
        self.text(self.x(x), self.y(y), s, "n", anchor)

    def arrow(self, x1, y1, x2, y2):
        self.add(f'<line class="move" x1="{self.x(x1):.1f}" y1="{self.y(y1):.1f}" '
                 f'x2="{self.x(x2):.1f}" y2="{self.y(y2):.1f}" marker-end="url(#m)"/>')

    def cane(self, x1, x2, hollow=None):
        self.rect(x1, -ROD, x2, ROD, "cane")
        if hollow:
            self.rect(max(x1, hollow[0]), -0.1, min(x2, hollow[1]), 0.1, "bore")

    def layer(self, x1, x2, inner, t, cls):
        """A tube in section: a band above and below the rod."""
        self.rect(x1, -inner - t, x2, -inner, cls)
        self.rect(x1, inner, x2, inner + t, cls)

    def braid(self, x1, x2, inner=ROD, t=0.08):
        self.layer(x1, x2, inner, t, "braid")
        x = x1 + 0.05
        while x + 0.06 < x2:
            for a in (-inner - t, inner):
                self.line(x, a + t, x + 0.06, a, "weave")
            x += 0.1

    def tape(self, x1, x2, r):
        """Spiral shrink tape over a joint of half-height r."""
        x = x1
        while x + 0.22 <= x2 + 1e-9:
            self.line(x, r + 0.03, x + 0.22, -r - 0.03, "shrink")
            x += 0.11

    def mark(self, x, label):
        self.line(x, -ROD - 0.16, x, ROD + 0.16, "mark")
        self.note(x, -ROD - 0.22, label)

    def heat(self, x, r):
        for dx in (0, 0.18, 0.36):
            px, py = self.x(x + dx), self.y(r + 0.32)
            self.add(f'<path class="heat" d="M{px:.1f},{py:.1f} q-6,-7 0,-14 t0,-14"/>')


def save(fig, out, name, title):
    fig.save(os.path.join(out, name), title, CSS)


def step1(out):
    d = Fig(200)
    d.panel(0, "Leave the butt section long")
    d.cane(LEFT, STUB_END, hollow=(0, SLIDE))
    d.mark(SLIDE, "mark at 45⅝″")
    d.dim_h(SLIDE, STUB_END, d.y(0.62), f"stub {frac(STUB)}", pyo=d.y(ROD), below=True)
    d.dim_h(0, SLIDE, d.y(0.62), f"male goes here, {frac(SLIDE)}", pyo=d.y(ROD), below=True)
    d.note(LEFT, 0.58, "← butt", "start")
    d.note(SLIDE / 2, 0.04, "hollow inside")
    d.note(STUB_END + 0.15, 0.04, "the stub stands in for the tip section", "start")
    save(d, out, "step1-long-section.svg", "Step 1: the butt section left long")


def step2(out):
    d = Fig(1150)
    a, b = -0.15, SLIDE + 0.15

    def base(title, top):
        d.panel(top, title)
        d.cane(LEFT, STUB_END)
        d.line(SLIDE, -ROD, SLIDE, ROD, "mark")

    base("a. Three turns of food wrap: a shim you can pull out later", 0)
    d.layer(a - 0.2, b + 0.2, ROD, 0.05, "wrap")
    d.note(STUB_END + 0.15, -0.36, "wrap, stuck with rubber cement", "start")

    base("b. Slide the braided sleeve on, a little past both ends", 190)
    d.layer(a - 0.2, b + 0.2, ROD, 0.05, "wrap")
    d.braid(a, b, ROD + 0.05)
    d.arrow(STUB_END + 0.9, -0.43, b + 0.1, -0.43)

    base("c. Brush on epoxy, wind shrink tape over it, heat 12 minutes", 380)
    d.layer(a - 0.2, b + 0.2, ROD, 0.05, "wrap")
    d.braid(a, b, ROD + 0.05)
    d.tape(a, b, ROD + 0.13)
    d.heat(SLIDE / 2 - 0.2, ROD)
    d.note(STUB_END + 0.15, -0.36, "shrink tape, half overlapped", "start")

    base("d. Peel the tape, slide the hard sleeve off, throw away the wrap", 570)
    d.braid(a + 1.6, b + 1.6, ROD + 0.05)
    d.arrow(b + 1.75, 0, b + 2.6, 0)
    d.note(LEFT, 0.62, "mark which way up it came off", "start")

    d.panel(780, f"e. Trim the ragged ends: {frac(SLIDE)} long")
    d.braid(0, SLIDE, ROD + 0.05)
    for x in (-0.25, SLIDE + 0.25):
        d.line(x, -0.55, x, 0.55, "hid")
    d.braid(-0.45, -0.3, ROD + 0.05)
    d.braid(SLIDE + 0.3, SLIDE + 0.45, ROD + 0.05)
    d.dim_h(0, SLIDE, d.y(0.65), frac(SLIDE), pyo=d.y(ROD + 0.13), below=True)

    base("f. Glue it back where it came from, tape it, heat again", 970)
    d.braid(0, SLIDE, ROD)
    d.note(STUB_END + 0.15, -0.36, "male is now permanent", "start")
    d.note(STUB_END + 0.15, 0.04, "file and sand it smooth", "start")
    save(d, out, "step2-male.svg", "Step 2: making the male sleeve")


def step3(out):
    d = Fig(330)
    d.panel(0, f"a. Wind masking tape round the male {WRAPS} times (two tapes ≈ one cloth)")
    cx, cy = 150, 100
    pts = []
    import math
    for i in range(WRAPS * 24 + 1):
        t = i / 24
        r = 16 + 7 * t
        pts.append(f"{cx + r * math.sin(2 * math.pi * t):.1f},{cy - r * math.cos(2 * math.pi * t):.1f}")
    d.add(f'<circle class="cane" cx="{cx}" cy="{cy}" r="15"/>')
    d.add(f'<polyline fill="none" stroke="#9a842c" stroke-width="3" points="{" ".join(pts)}"/>')
    d.text(250, 104, "end view", "n", "start")
    d.panel(180, "b. Unwind it and measure: that is the cloth length")
    x0, k = 60, 70
    d.add(f'<rect class="mask" x="{x0}" y="230" width="{W_MAX * k:.0f}" height="14"/>')
    for px in (x0, x0 + W_MAX * k):
        d.add(f'<line class="ext" x1="{px:.0f}" y1="244" x2="{px:.0f}" y2="272"/>')
    d.add(f'<line class="dim" x1="{x0}" y1="266" x2="{x0 + W_MAX * k:.0f}" y2="266" '
          'marker-start="url(#a)" marker-end="url(#a)"/>')
    d.text(x0 + W_MAX * k / 2, 288, f"{frac(W_MAX)} on this rod: the long side of the pattern below", "t")
    save(d, out, "step3-measure.svg", "Step 3: measuring the cloth length")


def step4(out):
    d = Fig(1250)
    male_r = ROD + 0.08
    f1, f2 = -WASTE, SLIDE + SOCKET + WASTE           # female as laid up
    cloth_r = male_r + 0.03
    assert abs((f2 - f1) - LENGTH) < 1e-9 and abs(f2 - STUB_END) < 1e-9

    def base(title, top):
        d.panel(top, title)
        d.cane(LEFT, STUB_END)
        d.braid(0, SLIDE)

    def built_up(title, top):
        base(title, top)
        d.layer(SLIDE, STUB_END, ROD, male_r - ROD, "mask")

    built_up("a. Build the stub up with masking tape until it is level with the male", 0)
    d.note(STUB_END + 0.15, -0.36, "no step, or the tube locks on", "start")

    built_up("b. Grease, then one layer of food wrap over male and stub", 200)
    d.layer(f1 - 0.15, f2, male_r, 0.03, "wrap")

    built_up(f"c. Roll the wet cloth on: {WRAPS} turns at the joint, thinner at the ends", 400)
    d.layer(f1 - 0.15, f2, male_r, 0.03, "wrap")
    for sign in (-1, 1):
        pts = [(f1, cloth_r), (f1, cloth_r + 0.08), (SOCKET - 0.1, cloth_r + 0.2),
               (SLIDE + 0.25, cloth_r + 0.2), (f2, cloth_r + 0.05), (f2, cloth_r)]
        # full turns from 1″ butt-side of the joint (x = SLIDE) to ¼″ past it
        pts[2] = (SLIDE - 1.0, cloth_r + 0.2)
        d.poly([(x, sign * y) for x, y in pts], "cloth")
    d.line(SLIDE, 0.72, SLIDE, 0.84, "mark")
    d.note(SLIDE, 1.0, "thickest over the joint")

    built_up("d. Shrink tape, forward and back, pulled hard; heat 12 minutes", 620)
    d.layer(f1, f2, cloth_r, 0.16, "cloth")
    d.tape(f1, f2, cloth_r + 0.16)
    d.heat(1.6, cloth_r + 0.1)

    d.panel(840, "e. Strip the tape and slide the female off; clean out wrap and tape")
    d.cane(LEFT, STUB_END)
    d.braid(0, SLIDE)
    d.layer(f1 + 1.6, f2 + 1.6, cloth_r, 0.16, "cloth")
    d.arrow(f2 + 1.75, 0, f2 + 2.2, 0)
    d.note(LEFT, 0.72, "the male stays on the rod", "start")

    d.panel(1060, "f. Saw off the stub, and ⅛″ of the male's end with it")
    d.cane(LEFT, MALE)
    d.braid(0, MALE)
    d.cane(SLIDE + 0.5, STUB_END + 0.5)
    d.braid(MALE + 0.5, SLIDE + 0.5)
    d.line(MALE + 0.25, -0.5, MALE + 0.25, 0.5, "mark")
    d.note(MALE + 0.25, 0.68, "cut")
    d.dim_h(0, MALE, d.y(0.62), f"finished male {frac(MALE)}", pyo=d.y(ROD + 0.08), below=True)
    d.note(STUB_END + 0.65, 0.04, "scrap", "start")
    save(d, out, "step4-female.svg", "Step 4: forming the female over the male")


def step5(out):
    d = Fig(450)
    end = SLIDE + SOCKET
    r = ROD + 0.11
    d.panel(0, "a. Glue the female onto the tip section: line up the marks, push until it stops")
    d.layer(0, end, r, 0.14, "cloth")
    d.cane(SLIDE + 1.9, STUB_END + 2.4)
    d.arrow(SLIDE + 2.7, 0, SLIDE + 2.0, 0)
    d.note(1.5, 0.04, "female (waste trimmed off)")
    d.note(STUB_END + 1.6, -0.45, "tip section")
    d.panel(220, "b. Put the joint together: the male slides in, with a small gap at the end")
    d.cane(LEFT, MALE)
    d.braid(0, MALE)
    d.cane(SLIDE, STUB_END + 1.0)
    d.layer(0, end, r, 0.14, "cloth")
    d.dim_h(SLIDE, end, d.y(0.72), f"glued {frac(SOCKET)}", pyo=d.y(r + 0.14), below=True)
    d.dim_h(0, MALE, d.y(0.72), f"slides {frac(MALE)}", pyo=d.y(r + 0.14), below=True)
    save(d, out, "step5-glue.svg", "Step 5: gluing the female to the tip section")


def step6(out):
    d = Fig(540)
    r = ROD + 0.11

    def base(title, top):
        d.panel(top, title)
        d.cane(LEFT + 0.3, 2.6)
        d.layer(0.6, 2.6, ROD, 0.2, "cloth")

    base("a. File and sand: flatten the ridges and taper the step down to the cane", 0)
    for sign in (-1, 1):
        d.poly([(0.6, sign * ROD), (1.1, sign * (ROD + 0.2)), (0.6, sign * (ROD + 0.2))], "bg")
        d.line(0.6, sign * ROD, 1.1, sign * (ROD + 0.2), "mark")
    d.note(2.8, -0.36, "this is the glued end of the female", "start")

    def tapered(title, top):
        d.panel(top, title)
        d.cane(LEFT + 0.3, 2.6)
        for sign in (-1, 1):
            d.poly([(0.6, sign * ROD), (1.1, sign * (ROD + 0.2)), (2.6, sign * (ROD + 0.2)),
                    (2.6, sign * ROD)], "cloth")

    tapered("b. A coat of epoxy, lapping just onto the cane", 180)
    for sign in (-1, 1):
        d.poly([(0.35, sign * ROD), (1.1, sign * (ROD + 0.25)), (2.6, sign * (ROD + 0.25)),
                (2.6, sign * (ROD + 0.2)), (1.1, sign * (ROD + 0.2)), (0.6, sign * ROD)], "epoxy")
    tapered("c. Wrap with thread from the cane up onto the ferrule", 360)
    x = 0.3
    while x < 2.5:
        y = ROD + 0.22 * min(max((x - 0.6) / 0.5, 0), 1)
        d.line(x, -y - 0.02, x + 0.03, y + 0.02, "thread")
        x += 0.045
    save(d, out, "step6-finish.svg", "Step 6: finishing")


def fixtures(out):
    """Heat box and holding jig, seen from the front. Not to scale."""
    d = Fig(330)
    R = lambda x, y, w, h, c: d.add(f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}"/>')
    T = lambda x, y, s, a="middle": d.text(x, y, s, "n", a)
    d.text(14, 20, "Heat box and holding jig, front view with the door off (not to scale)", "p", "start")
    R(60, 285, 660, 18, "leg")                          # base
    for x in (215, 485):
        R(x, 130, 16, 155, "leg")                       # uprights
    R(70, 150, 145, 10, "leg")
    R(501, 150, 145, 10, "leg")
    for x in (95, 160):
        R(x, 124, 28, 26, "face")                       # clamp blocks
        R(x + 11, 108, 6, 16, "pull")
    R(280, 90, 180, 12, "face")                         # lid
    R(285, 102, 10, 183, "face")
    R(445, 102, 10, 183, "face")
    R(80, 132, 330, 8, "cane")                          # rod
    R(335, 130, 70, 12, "braid")                        # ferrule
    d.add('<path class="move" d="M315,196 l14,-10 l14,8 l16,-10 l14,9 l16,-8 l14,7"/>')  # baffle
    d.add('<circle cx="370" cy="238" r="24" fill="#ffe9a8" stroke="#b07d10"/>')
    R(295, 228, 52, 20, "shelf")                        # socket
    d.leader(420, 90, 520, 60, "lift-off top")
    d.leader(400, 192, 520, 200, "sheet-metal baffle")
    d.leader(392, 245, 520, 250, "100 W bulb in a porcelain socket")
    d.leader(370, 136, 520, 110, "ferrule being cured")
    T(20, 66, "slotted clamp blocks with wing nuts", "start")
    T(150, 180, "rod held at one side only,")
    T(150, 195, "so it can be wrapped")
    save(d, out, "fixtures.svg", "Heat box and holding jig")


def main():
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out = os.path.join(root, "public", "static", "rod-tools", "graphite-ferrules")
    for f in (step1, step2, step3, step4, step5, step6, fixtures):
        f(out)
    print("7 figures written")


if __name__ == "__main__":
    main()
