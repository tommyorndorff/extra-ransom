#!/usr/bin/env python3
"""
Beginner wiring drawings for the LED candlestick (standard library only).
Writes candlestick-bb-*.svg next to this file:  python3 generate_wiring_drawings.py

PLACEMENT is the single source for the breadboard layout: it is drawn, and check() works out which
holes are joined and compares the result with NETS (the circuit in candlestick-wiring.svg), so a part
in the wrong hole stops the script. The step table on the page repeats PLACEMENT; update it by hand.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RED, BLACK, BLUE, PURPLE, ORANGE = "#d03030", "#222", "#1f6fd0", "#8a3fb0", "#d97a00"

# Pads along the left edge of the FireBeetle 2 ESP32-E, USB-C end first (DFRobot dimension drawing v1.0).
PADS_L = "RST 3V3 - GND EN SCK MO MI SCL SDA D9 D7 D6 D5 D3 D2 TX RX".split()
PADS_R = "VCC 3V3 GND SCL SDA A4 A3 A2 A1 A0 D13 D12 D11 D10".split()
USED = {"3V3": RED, "GND": BLACK, "D7": PURPLE, "D2": BLUE}

# (part.terminal, hole). A hole is row letter + column, or "+col" / "-col" on the top rails.
PLACEMENT = {
    "board.3V3": "+2", "board.GND": "-4", "board.D7": "j5", "board.D2": "j8",
    "collar.wire": "f5",
    "R2.a": "f8", "R2.b": "f15",
    "R3.a": "i10", "R3.b": "i15",
    "J1.a": "j10", "J1.b": "-10",
    "Q1.E": "g14", "Q1.B": "g15", "Q1.C": "g16",
    "J2.a": "j14", "J2.b": "-14",
    "LED.-": "f16", "LED.+": "f20",
    "R1.a": "h20", "R1.b": "h26",
    "J3.a": "j26", "J3.b": "+26",
}
NETS = [
    {"board.3V3", "R1.b"}, {"R1.a", "LED.+"}, {"LED.-", "Q1.C"}, {"board.D2", "R2.a"},
    {"R2.b", "Q1.B", "R3.b"}, {"board.GND", "Q1.E", "R3.a"}, {"board.D7", "collar.wire"},
]


def strip(hole):
    if hole[0] in "+-":
        return hole[0]
    return ("top" if hole[0] in "fghij" else "bottom") + hole[1:]


def check():
    holes = list(PLACEMENT.values())
    assert len(set(holes)) == len(holes), "two leads in one hole"
    parent = {}
    def find(s):
        parent.setdefault(s, s)
        while parent[s] != s:
            s = parent[s]
        return s
    for j in ("J1", "J2", "J3"):
        parent[find(strip(PLACEMENT[j + ".a"]))] = find(strip(PLACEMENT[j + ".b"]))
    got = {}
    for t, h in PLACEMENT.items():
        if t[0] != "J":
            got.setdefault(find(strip(h)), set()).add(t)
    a, b = sorted(map(sorted, got.values())), sorted(map(sorted, NETS))
    assert a == b, f"layout does not match the circuit:\n{a}\n{b}"


STYLE = """<style>
text{font-family:'Helvetica Neue',Arial,sans-serif;fill:#333}
.h{font-size:20px;font-weight:600}.b{font-size:16px;font-weight:600}.n{font-size:14px}.s{font-size:12px;fill:#666}
</style>"""


class Svg:
    def __init__(self, w, h, title):
        self.w, self.h, self.p = w, h, []
        self.text(20, 32, title, "h")

    def add(self, s): self.p.append(s)

    def text(self, x, y, s, cls="n", anchor="start", fill=None, rot=None):
        f = f' style="fill:{fill}"' if fill else ""
        r = f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
        self.add(f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{f}{r}>{s}</text>')

    def rect(self, x, y, w, h, fill, stroke="none", rx=0, sw=1.2):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def circ(self, x, y, r, fill, stroke="none", sw=1.2):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def path(self, d, stroke, sw=2, fill="none", extra=""):
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')

    def wire(self, d, color, sw=5):
        self.path(d, "#fff", sw + 3)
        self.path(d, color, sw)

    def save(self, name):
        with open(os.path.join(HERE, name), "w") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">'
                    f'{STYLE}<rect width="{self.w}" height="{self.h}" fill="#fff"/>' + "".join(self.p) + "</svg>\n")
        print("wrote", name)


BANDS = {"20": ("#c22", "#111", "#111"), "1k": ("#7a4a1e", "#111", "#c22"), "10k": ("#7a4a1e", "#111", "#f08020")}
GOLD = "#c9a227"


def resistor(d, x0, x1, y, value, label, below=False, body=64):
    """Horizontal resistor, leads at x0 and x1, colour bands reading left to right."""
    d.path(f"M{x0},{y} H{x1}", "#8a8a8a", 3)
    c = (x0 + x1) / 2
    d.rect(c - body / 2, y - 9, body, 18, "#e6cfa0", "#8a6d3b", 8)
    for i, col in enumerate(BANDS[value] + (GOLD,)):
        d.rect(c - body / 2 + 10 + i * 12 + (6 if i == 3 else 0), y - 9, 5, 18, col)
    if label:
        w = 8 * len(label) + 6
        ly = y + 25 if below else y - 14
        d.rect(c - w / 2, ly - 13, w, 17, "#fff", rx=3)
        d.text(c, ly, label, "b", "middle")


def filament(d, x, y, length, xm, xp, ytab):
    """Filament hanging down from two tabs; the tab at xp has the hole."""
    c = (xm + xp) / 2
    for tx in (xm, xp):
        d.path(f"M{tx},{ytab} C{tx},{ytab + 30} {c},{y - 25} {c},{y}", "#b87333", 9)
    d.circ(xp, ytab + 5, 2.6, "#fff", "#5a3210", 1)
    d.rect(c - 9, y - 6, 18, length, "#ffc24d", "#b36a00", 9)


# --- breadboard --------------------------------------------------------------------------------
PITCH = 28


class Board:
    def __init__(self, d, x, y, cols=30, bottom_rails=True):
        self.d, self.x, self.y, self.cols = d, x, y, cols
        self.rows = {"+": 26, "-": 26 + PITCH}
        for i, r in enumerate("jihgf"):
            self.rows[r] = 26 + PITCH * (3.1 + i)
        for i, r in enumerate("edcba"):
            self.rows[r] = 26 + PITCH * (10.1 + i)
        self.rows["+b"], self.rows["-b"] = 26 + PITCH * 16.2, 26 + PITCH * 17.2
        self.w, self.h = PITCH * (cols + 1.6), 26 + PITCH * 17.2 + 26
        self.draw()

    def cx(self, col): return self.x + PITCH * (col + 0.3)

    def at(self, hole):
        if hole[0] in "+-":
            return self.cx(int(hole[1:])), self.y + self.rows[hole[0]]
        return self.cx(int(hole[1:])), self.y + self.rows[hole[0]]

    def draw(self):
        d = self.d
        d.rect(self.x, self.y, self.w, self.h, "#f7f5ef", "#aaa", 8)
        ty = self.y + (self.rows["f"] + self.rows["e"]) / 2
        d.rect(self.x + 6, ty - 12, self.w - 12, 24, "#e2dfd5")
        for a, b in (("+", "-"), ("+b", "-b")):
            for r, col, dy in ((a, RED, -14), (b, BLUE, 14)):
                yy = self.y + self.rows[r]
                d.path(f"M{self.cx(1)},{yy + dy} H{self.cx(self.cols)}", col, 1.6)
                for c in range(1, self.cols + 1):
                    if c % 6 != 1:
                        self.hole(self.cx(c), yy)
                for lx in (self.x + 14, self.x + self.w - 12):
                    d.text(lx, yy + 6, "+" if col == RED else "−", "b", "middle", col)
        for r in "jihgfedcba":
            yy = self.y + self.rows[r]
            for c in range(1, self.cols + 1):
                self.hole(self.cx(c), yy)
            for lx in (self.x + 14, self.x + self.w - 12):
                d.text(lx, yy + 5, r, "n", "middle", "#777")
        for c in range(1, self.cols + 1):
            if c == 1 or c % 5 == 0:
                d.text(self.cx(c), self.y + self.rows["j"] - 14, c, "s", "middle")
                d.text(self.cx(c), self.y + self.rows["a"] + 22, c, "s", "middle")

    def hole(self, x, y):
        self.d.rect(x - 3.5, y - 3.5, 7, 7, "#4a4a4a", rx=1.5)


def firebeetle_flat(d, x_first, y_pads, p):
    """Board lying on its side, USB-C to the left, its left edge (PADS_L) facing down. Pad pitch p."""
    k = p / 2.54
    x0, w, h = x_first - 11.6 * k, 60 * k, 25.4 * k
    y0 = y_pads + 1.1 * k - h
    d.rect(x0, y0, w, h, "#3a3d42", "#111", 10)
    d.rect(x0 - 1.3 * k, y0 + h / 2 - 4.5 * k, 7.5 * k, 9 * k, "#c8c8cc", "#777", 5)
    d.text(x0 + 2.6 * k, y0 + h / 2, "USB-C", "b", "middle", "#222", -90)
    d.rect(x0 + 35 * k, y0 + 3 * k, 18 * k, 16 * k, "#d5d5d2", "#888", 3)
    d.text(x0 + 44 * k, y0 + 12.8 * k, "ESP32", "b", "middle")
    d.rect(x0 + 10.6 * k, y0 - 2, 8 * k, 7 * k, "#f3ead0", "#a99", 3)
    d.text(x0 + 14.6 * k, y0 + 3.2 * k, "battery", "s", "middle")
    d.text(x0 + 13.8 * k, y0 + 5 * k, "−", "b", "end")
    d.text(x0 + 15.4 * k, y0 + 5 * k, "+", "b", "start")
    d.text(x0 + 26.5 * k, y0 + 11 * k, "FireBeetle 2", "b", "middle", "#fff")
    d.text(x0 + 26.5 * k, y0 + 13 * k, "ESP32-E", "n", "middle", "#fff")
    out = {}
    for i, s in enumerate(PADS_L):
        x = x_first + i * p
        used = USED.get(s)
        d.circ(x, y_pads, 7, used or "#d8c27a", "#fff" if used else "#8a7a40", 2)
        d.circ(x, y_pads, 2.5, "#fff")
        if s != "-":
            d.text(x + 5, y_pads - 13, s, "b" if used else "s", "start", "#fff" if used else "#aaa", -90)
        out[s] = (x, y_pads)
    return out


def draw_layout():
    d = Svg(960, 1190, "Breadboard layout")
    bb = Board(d, 38, 440)
    pads = firebeetle_flat(d, bb.cx(5), 345, PITCH)
    A = lambda k: bb.at(PLACEMENT[k])
    # board to breadboard
    for s in USED:
        (x0, y0), (x1, y1) = pads[s], A("board." + s)
        ym = {"3V3": 390, "GND": 396, "D7": 424, "D2": 408}[s]
        d.wire(f"M{x0},{y0} C{x0},{ym + 10} {x1},{ym - 10} {x1},{y1}", USED[s])
        d.circ(x1, y1, 4.5, USED[s], "#fff", 1)
    # jumpers
    for j, col in (("J1", BLACK), ("J2", BLACK), ("J3", RED)):
        (x0, y0), (x1, y1) = A(j + ".a"), A(j + ".b")
        d.wire(f"M{x0},{y0} L{x1},{y1}", col)
        for x, y in ((x0, y0), (x1, y1)):
            d.circ(x, y, 4.5, col, "#fff", 1)
    # filament and collar leads, off the front of the board
    yb = bb.y + bb.h
    (xm, ym), (xp, yp) = A("LED.-"), A("LED.+")
    d.wire(f"M{xm},{ym} V{yb + 45}", "#777"); d.wire(f"M{xp},{yp} V{yb + 45}", ORANGE)
    for x, y, c in ((xm, ym, "#777"), (xp, yp, ORANGE)):
        d.circ(x, y, 4.5, c, "#fff", 1)
    filament(d, 0, yb + 115, 105, xm, xp, yb + 45)
    d.text(xm - 14, yb + 55, "− no hole", "b", "end"); d.text(xp + 14, yb + 55, "+ tab with the hole", "b", "start", ORANGE)
    d.text((xm + xp) / 2 + 20, yb + 165, "LED filament", "b")
    cx, cy = A("collar.wire")
    d.wire(f"M{cx},{cy} V{yb + 90}", PURPLE)
    d.circ(cx, cy, 4.5, PURPLE, "#fff", 1)
    d.rect(cx - 32, yb + 88, 64, 72, "#e3c36a", "#6a5210", 5)
    d.text(cx, yb + 180, "brass collar", "b", "middle")
    d.text(cx, yb + 198, "clipped on, loose on the bench", "s", "middle")
    # parts
    (x0, y), (x1, _) = A("R2.a"), A("R2.b"); resistor(d, x0, x1, y, "1k", "R2 1 kΩ", True)
    (x0, y), (x1, _) = A("R3.a"), A("R3.b"); resistor(d, x1, x0, y, "10k", None)
    d.rect((x0 + x1) / 2 - 38, y + 12, 76, 17, "#fff", rx=3); d.text((x0 + x1) / 2, y + 25, "R3 10 kΩ", "b", "middle")
    (x0, y), (x1, _) = A("R1.a"), A("R1.b"); resistor(d, x0, x1, y, "20", "R1 20 Ω", True)
    qx, qy = A("Q1.B")
    for t in "EBC":
        x, y = A("Q1." + t)
        d.circ(x, y, 5, "#bbb", "#333", 1)
    d.path(f"M{qx - 30},{qy + 8} A32,32 0 0 1 {qx + 30},{qy + 8} Z", "#000", 1.5, "#33363b", 'fill-opacity="0.93"')
    for t, dx in (("E", -19), ("B", 0), ("C", 19)):
        d.text(qx + dx, qy + 4, t, "b", "middle", "#fff")
    d.path(f"M{qx + 32},{qy - 8} L{qx + 58},{qy - 22}", "#333", 1.2)
    d.rect(qx + 58, qy - 37, 62, 19, "#fff", rx=3); d.text(qx + 61, qy - 22, "Q1, flat", "n")
    d.rect(qx + 58, qy - 19, 72, 17, "#fff", rx=3); d.text(qx + 61, qy - 6, "faces you", "n")
    d.text(20, 54, "You sit at the bottom edge. The bottom half of the breadboard is empty; the leads only pass over it.", "n")
    d.save("candlestick-bb-layout.svg")


def draw_how():
    d = Svg(960, 610, "Which breadboard holes are joined")
    bb = Board(d, 38, 60)
    for r, col in (("+", RED), ("-", BLUE)):
        y = bb.y + bb.rows[r]
        d.rect(bb.cx(2) - 9, y - 9, bb.cx(30) - bb.cx(2) + 18, 18, col, rx=9)
        d.text(bb.cx(16), y + 5, "whole row joined: 3.3 V" if r == "+" else "whole row joined: ground (GND)", "b", "middle", "#fff")
    for c, col in ((8, "#2a9d5c"), (15, "#d97a00")):
        for a, b in (("j", "f"), ("e", "a")):
            y0, y1 = bb.y + bb.rows[a], bb.y + bb.rows[b]
            d.rect(bb.cx(c) - 9, y0 - 9, 18, y1 - y0 + 18, col if a == "j" else "#999", rx=9)
    def tag(x, y, s):
        d.rect(x, y - 16, 7.6 * len(s) + 10, 23, "#fff", "#999", 4); d.text(x + 6, y, s, "n")
    yt = bb.y + bb.rows["h"]
    tag(bb.cx(16) , yt + 5, "column 15, rows f to j: five holes, one connection")
    tag(bb.cx(16), bb.y + bb.rows["c"] + 5, "column 15, rows a to e: a separate connection")
    ty = bb.y + (bb.rows["f"] + bb.rows["e"]) / 2
    d.text(bb.cx(20), ty + 5, "the trench: nothing crosses it", "n", "middle")
    d.save("candlestick-bb-how.svg")


def draw_parts():
    d = Svg(960, 640, "Which way round each part goes")
    # transistor, front
    d.text(40, 76, "Q1: 2N3904 transistor", "b")
    d.text(40, 96, "flat face toward you, legs down", "n")
    x, y = 150, 130
    d.path(f"M{x - 55},{y + 90} V{y + 14} Q{x - 55},{y} {x - 41},{y} H{x + 41} Q{x + 55},{y} {x + 55},{y + 14} V{y + 90} Z", "#000", 1.5, "#33363b")
    d.text(x, y + 42, "2N", "b", "middle", "#ddd"); d.text(x, y + 62, "3904", "b", "middle", "#ddd")
    for dx, t, name, to in ((-34, "E", "emitter", "GND"), (0, "B", "base", "R2 + R3"), (34, "C", "collector", "filament −")):
        X = x + dx * 2.1
        d.path(f"M{x + dx},{y + 90} V{y + 112} L{X},{y + 140} V{y + 200}", "#999", 6)
        d.text(X, y + 224, t, "h", "middle")
        d.text(X, y + 243, name, "n", "middle")
        d.text(X, y + 261, "→ " + to, "s", "middle")
    d.text(40, y + 292, "Spread the legs gently to fit three neighbouring holes.", "s")
    # top view
    tx, ty = 370, 210
    d.text(tx, 96, "seen from above", "n", "middle")
    d.path(f"M{tx - 48},{ty + 24} A52,52 0 1 1 {tx + 48},{ty + 24} Z", "#000", 1.5, "#33363b")
    for dx, t in ((-28, "E"), (0, "B"), (28, "C")):
        d.text(tx + dx, ty + 6, t, "b", "middle", "#fff")
    d.text(tx, ty + 46, "flat side", "n", "middle"); d.text(tx, ty + 64, "(you are here)", "s", "middle")
    # filament
    d.text(560, 76, "LED filament", "b"); d.text(560, 96, "the tab with the small hole is +", "n")
    d.path("M600,170 C650,170 660,195 700,195", "#b87333", 14); d.path("M600,222 C650,222 660,197 700,197", "#b87333", 14)
    d.circ(606, 170, 4, "#fff", "#5a3210")
    d.rect(690, 182, 220, 28, "#ffc24d", "#b36a00", 14)
    d.text(580, 176, "+", "h", "end", ORANGE); d.text(580, 228, "−", "h", "end")
    d.text(560, 262, "+ goes to R1.   − goes to Q1's collector (C).", "n")
    d.text(560, 282, "The tabs are thin film: solder wires to them first.", "n")
    d.text(560, 302, "Backwards does no lasting harm, it just stays dark.", "n")
    # resistors
    d.path("M30,450 H930", "#ddd", 1)
    d.text(40, 482, "Resistors: either way round. Tell them apart by the bands (gold last).", "b")
    for i, (v, name, bands, job) in enumerate((("20", "R1 20 Ω", "red, black, black, gold", "limits the LED current"),
                                              ("1k", "R2 1 kΩ", "brown, black, red, gold", "D2 to the base"),
                                              ("10k", "R3 10 kΩ", "brown, black, orange, gold", "base to ground, keeps it off"))):
        c = 170 + i * 310
        resistor(d, c - 90, c + 90, 530, v, None)
        d.text(c, 570, name, "b", "middle"); d.text(c, 590, bands, "n", "middle"); d.text(c, 609, job, "s", "middle")
    d.save("candlestick-bb-parts.svg")


def draw_board():
    d = Svg(960, 570, "The four FireBeetle pads you need")
    d.text(20, 58, "Parts side up, USB-C to your left. All four are on the edge nearest you; count from the USB end.", "n")
    p = 36
    pads = firebeetle_flat(d, 224, 430, p)
    for s, c in USED.items():
        x, y = pads[s]
        d.wire(f"M{x},{y} V{y + 50}", c)
        n = PADS_L.index(s) + 1
        what = {"3V3": "3V3", "GND": "GND", "D7": "D7 (13)", "D2": "D2 (25)"}[s]
        d.text(x, y + 74, what, "b", "middle", c)
        d.text(x, y + 93, f"pad {n}", "n", "middle")
        d.text(x, y + 111, {"3V3": "power", "GND": "ground", "D7": "touch", "D2": "LED"}[s], "s", "middle")
    d.save("candlestick-bb-firebeetle.svg")


def draw_solder():
    d = Svg(960, 600, "The same circuit, soldered for the lamp")
    d.text(20, 58, "Q1 lies with its flat face toward you. Dots are solder joints; sleeve every one so no two can touch.", "n")
    ys = {"3V3": 120, "D2": 250, "GND": 400, "D7": 510}
    d.rect(30, 90, 130, 450, "#3a3d42", "#111", 8)
    d.text(95, 330, "FireBeetle", "b", "middle", "#fff", -90)
    for s, y in ys.items():
        d.circ(160, y, 8, USED[s], "#fff", 2); d.text(146, y + 5, s, "b", "end", "#fff")
    J = lambda x, y: d.circ(x, y, 6, "#b9bcc2", "#444", 1.5)
    ex, bx, cx, ly = 470, 520, 570, 250
    # 3V3 - R1 - filament +
    d.wire(f"M168,120 H250", RED); resistor(d, 250, 390, 120, "20", "R1 20 Ω"); d.wire("M390,120 H770", ORANGE)
    # Q1 with legs down
    d.path(f"M{ex - 12},235 V180 Q{ex - 12},170 {ex - 2},170 H{cx + 2} Q{cx + 12},170 {cx + 12},180 V235 Z", "#000", 1.5, "#33363b")
    d.text(bx, 200, "Q1 2N3904", "b", "middle", "#fff")
    for x, t in ((ex, "E"), (bx, "B"), (cx, "C")):
        d.text(x, 226, t, "b", "middle", "#fff")
    d.path(f"M{ex},235 V400", "#999", 5); d.path(f"M{bx},235 V310", "#999", 5); d.path(f"M{cx},235 V270", "#999", 5)
    # D2 - R2 - base
    d.wire("M168,250 H200 V310 H250", BLUE); resistor(d, 250, 390, 310, "1k", "R2 1 kΩ")
    d.path(f"M390,310 H{ex - 14} A14,14 0 0 1 {ex + 14},310 H{bx}", "#8a8a8a", 3)
    J(390, 310)
    # R3 base - gnd (vertical drawn horizontally below)
    d.path(f"M{bx},310 H560 ", "#8a8a8a", 3)
    d.path("M560,310 H700 V400", "#8a8a8a", 3); resistor(d, 560, 700, 310, "10k", "R3 10 kΩ", True)
    J(bx, 310)
    # ground
    d.wire("M168,400 H800", BLACK); J(ex, 400); J(700, 400)
    # collector - filament -
    d.wire(f"M{cx},270 H740 V180 H770", "#777"); J(cx, 270)
    J(250, 120); J(390, 120); J(250, 310)
    # filament
    d.path("M770,120 C800,120 805,148 830,149", "#b87333", 10); d.path("M770,180 C800,180 805,152 830,151", "#b87333", 10)
    d.circ(776, 120, 3, "#fff", "#5a3210"); d.rect(822, 140, 110, 20, "#ffc24d", "#b36a00", 10)
    d.text(770, 106, "+ (hole)", "b", "middle", ORANGE); d.text(770, 205, "−", "b", "middle")
    d.text(877, 130, "filament", "b", "middle")
    # stem, collar
    d.rect(800, 380, 130, 40, "#e3c36a", "#6a5210", 5); d.text(865, 405, "brass stem", "b", "middle"); d.text(865, 438, "printed stem: leave this wire off", "s", "middle")
    d.wire("M168,510 H800", PURPLE)
    d.rect(800, 490, 130, 40, "#e3c36a", "#6a5210", 5); d.text(865, 515, "touch collar", "b", "middle")
    d.text(485, 565, "Up the stem: filament +, filament − and the collar wire. A brass stem's ground wire stops at its bottom end.", "n", "middle")
    d.save("candlestick-bb-soldered.svg")


if __name__ == "__main__":
    check()
    draw_how(); draw_parts(); draw_board(); draw_layout(); draw_solder()
    print("breadboard layout matches the circuit")
