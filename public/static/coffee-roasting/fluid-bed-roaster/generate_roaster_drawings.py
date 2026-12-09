#!/usr/bin/env python3
"""
SVG drawings for the DIY 1 lb fluid-bed (spouted-cone) coffee roaster, all from the
constants below (mm unless noted). Python 3 standard library only.

Usage:  python3 public/static/coffee-roasting/fluid-bed-roaster/generate_roaster_drawings.py

Writes, beside this script:
  roaster-section.svg            section through the air path, side elevation
  roaster-chamber-exploded.svg   exploded chamber stack (throat to hood)
  roaster-flat-patterns.svg      true-scale sheet-metal flat patterns (PX_PER_MM below)
  roaster-wiring-mains.svg       mains schematic
  roaster-safety-chain.svg       24 VAC heater-enable chain, opto taps and ESP32 pins

Print the flat patterns at 1:1 (PX_PER_MM = 3 px/mm = 76.2 px/in):
  python3 tools/woodworking/print_tiles.py \
      public/static/coffee-roasting/fluid-bed-roaster/roaster-flat-patterns.svg --ppi 76.2 --grid

Tags in comments: (stated) from a source or the design brief, (derived) worked out here,
(est.) a judgement or a placeholder until the part is in hand and measured.
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
IN = 25.4

# -- tri-clamp hardware -------------------------------------------------------------------
TC2_BORE = 47.5            # 2″ tri-clamp ferrule bore (stated)
TC2_FLANGE = 64.0          # 2″ ferrule flange OD = orifice-ring OD (stated)
TC2_TUBE_OD = 50.8         # 2″ tube OD
TC4_BORE = 97.3            # 4″ tri-clamp bore, 3.83″ (stated)
TC4_FLANGE = 119.0         # 4″ ferrule flange OD, 4.68″ (est.)
TC4_TUBE_OD = 101.6
F2_LEN = 21.3              # 2″ weld ferrule length, cone module bottom (est.)
F4_LEN = 28.6              # 4″ long weld ferrule, 1-1/8″ (stated)
COLLAR_H = 15.0            # riveted collars (stated)
GASKET_T = 1.6             # 1/16″ flexible graphite (stated)
SHEET_T = 0.64             # 24 ga 304 stainless (stated gauge)
RING_T = 0.79              # 22 ga stainless orifice ring (stated gauge)

# -- intake, blower, orifice meter (cold side; printable) ---------------------------------
SIL_L, SIL_H = 120.0, 130.0         # printed intake silencer (est.)
BELL_D = 80.0                       # bell mouth (stated)
MOTOR_L, MOTOR_D = 150.0, 145.0     # Ametek Lamb 116336-01 can, 5.7″ frame (est., schematic)
SHROUD_W, SHROUD_H = 120.0, 160.0   # printed ASA collector shroud (est., schematic)
SHROUD_OUT_D = 50.8                 # 2″ outlet spigot (stated)
COUPLER_L = 40.0                    # 2″ ID silicone coupler (est.)
METER_L = 150.0                     # printed orifice-meter spool (stated)
METER_BORE = 47.5                   # (stated)
METER_OD = 60.3                     # printed to the pipe OD so one hose coupler fits both (est.)
ORIFICE_D, ORIFICE_T = 38.1, 3.0    # (stated)
ORIFICE_AT = 75.0                   # orifice plate from the meter's inlet end (est.)
TAP_UP, TAP_DN = 47.0, 24.0         # pressure taps from the orifice (stated)
ADPS_TRIP = "0.15–0.20″ WC ≈ 15–17 SCFM"   # (derived in the mechanical report)

# -- heater (lean build: 2″ black-iron pipe) ----------------------------------------------
PIPE_OD = 60.3              # 2″ NPS (stated)
HEATER_BORE = 52.5          # 2″ schedule-40 black iron, 2.067″ (stated); shim sleeve round the elements
HEATER_PIPE_L = 457.2       # 2″ × 18″ nipple (derived: puts ET >= 150 past the last coil)
NPT_ENGAGE = 17.5           # 2″ NPT thread engagement (est.)
ADAPTER_L = 51.0            # the one 2″ NPT × 2″ tri-clamp adapter, at the throat end (est. length)
HOSE_COUPLER_L = 60.0       # silicone hose coupler, meter spool to the pipe's cold end (stated)
ELEMENT_L = 100.0           # each 1,980 W element incl. mica sleeve (est.: measure)
ELEMENT_D = 44.0            # (est.)
ELEMENT_START = 90.0        # first element from the inlet face (stated)
ELEMENT_GAP = 5.0           # (est.)
LIMIT_AT = 40.0               # manual-reset limit thermostat (Honeywell 2455RM) from the inlet face (stated)
LEADS_AT = (20.0, 60.0)     # leads exit through ceramic bushings (stated)
INSUL_T = 25.4              # 1″ ceramic blanket under an aluminum jacket (stated)
ELBOW_A = 57.2              # 2″ malleable-iron 90° elbow, centre to face (est.)
ELBOW_OD = 70.0             # (est.)
Z_AX = 100.0                # heater axis above the floor of the base (est.)
Z_PLATE = 180.0             # top of the base's aluminum top plate (est.)
ET_INSERT = 35.0            # ET tip 30–40 in, on the centreline of the vertical leg (stated)
ET_MIN_PATH = 150.0         # ET at least 150 past the last coil (stated)

# -- chamber ------------------------------------------------------------------------------
RING_OD, RING_ID = 64.0, 35.0       # orifice ring (stated)
CONE_BOT_D, CONE_TOP_D = 47.5, 97.3 # (stated)
CONE_INCL = 60.0                    # included angle (stated)
SCREEN_D = 47.0                     # 1/8″-hole perforated disc (stated)
BT_ABOVE = 28.0                     # BT bulkhead above the throat (stated)
BT_INSERT = (10.0, 15.0)            # square to the cone wall (stated)
F4_RISE = F4_LEN - 3.6              # cone top to the cone module's 4″ ferrule face (est.)
GLASS_L = 304.8                     # 12″ ferrule to ferrule (stated)
GLASS_ID, GLASS_WALL = 97.0, 9.0    # (est.: 95–100 ID, >= 9 wall)
TIE_RODS = 4                        # (est.)
HOOD_D = 97.0                       # hood cylinder OD (stated)
HOOD_CYL_L = 100.0                  # (stated)
HOOD_CYL_START = F4_LEN - COLLAR_H  # cylinder overlaps the top 15 of the hood ferrule (est.)
HOOD_EXIT_D = 51.0                  # (stated)
EXIT_COLLAR_L = 50.0                # 51 ID × 50 exit collar (stated)
PORT_Z = 50.0                       # loading-port centre above the cylinder bottom (stated)
PORT_DEG = 45.0                     # (stated)
PORT_OD = 50.8                      # 2″ tube (stated)
EXIT_BEND_R = 60.0                  # 2″ tube bend to the cyclone (est.)

# -- cyclone and exhaust ------------------------------------------------------------------
CAN_D, CAN_H = 168.0, 191.0         # Basco 1 gal can (est.)
CAN_X = -620.0                      # can axis from the column axis (layout: above the heater)
DROP_X = -430.0                     # x of the 2″ tube's drop to the cyclone inlet (layout)
CAN_LID_Z = 650.0                   # (layout)
CYC_INLET_BELOW_LID = 45.0          # (stated)
VORTEX_DEPTH = 110.0                # (stated)
EXHAUST_D = 76.2                    # 3″ (stated)

# -- bed (mechanical report 1.1; depths above the throat = top of the cone-bottom screen) --
GREEN_G_PER_ML = 0.67               # (est.)
BED = {  # batch: (green depth, roasted depth range), mm above the throat (derived)
    "0.5 lb": (64.0, (100.0, 110.0)),
    "1 lb": (110.0, (182.0, 201.0)),
}

# -- flat patterns ------------------------------------------------------------------------
PX_PER_MM = 3.0                     # flat-pattern scale: 3 px/mm = 76.2 px/in (print_tiles --ppi 76.2)
SEAM_TAB = 10.0                     # (stated)
RIVET_D = 3.3                       # 1/8″ blind rivet, #30 drill (stated)
RIVET_PITCH = 30.0                  # (stated, ~)
RIVET_EDGE = 6.0                    # rivet line from a seam/collar edge (est.)
STRIP_LAP = 10.0                    # lap on rolled strips (derived from 315 − π·97)
STRIPS = [  # name, length, width (stated)
    ("hood cylinder, rolls to Ø97 OD", 315.0, 100.0),
    ("cone-top collar, rolls to Ø97 OD", 315.0, 15.0),
    ("cone-bottom collar, rolls to Ø47 OD", 158.0, 15.0),
]

# -- derived ------------------------------------------------------------------------------
TAN_HALF = math.tan(math.radians(CONE_INCL / 2))
SIN_HALF = math.sin(math.radians(CONE_INCL / 2))
CONE_H = (CONE_TOP_D - CONE_BOT_D) / 2 / TAN_HALF               # 43.1
HOOD_CONE_H = (HOOD_D - HOOD_EXIT_D) / 2 / TAN_HALF             # 39.8 (report: 41)
CONE_SECTOR = (CONE_TOP_D / 2 / SIN_HALF, CONE_BOT_D / 2 / SIN_HALF)   # slant radii (R, r)
HOOD_SECTOR = (HOOD_D / 2 / SIN_HALF, HOOD_EXIT_D / 2 / SIN_HALF)
SECTOR_DEG = 360.0 * SIN_HALF                                    # 180 for a 60° cone
CONE_VOL_ML = math.pi * CONE_H / 3 * ((CONE_TOP_D / 2) ** 2 + CONE_TOP_D * CONE_BOT_D / 4 + (CONE_BOT_D / 2) ** 2) / 1000
COL_AREA_CM2 = math.pi * (TC4_BORE / 20) ** 2

Z_ELBOW_TOP = Z_AX + ELBOW_A
Z_FERRULE = Z_ELBOW_TOP - NPT_ENGAGE + ADAPTER_L       # elbow ferrule face
Z_RING = Z_FERRULE + GASKET_T                          # orifice ring bottom
Z_CM = Z_RING + RING_T + GASKET_T                      # cone-module ferrule face
Z_THROAT = Z_CM + F2_LEN                               # cone bottom / screen
Z_CONE_TOP = Z_THROAT + CONE_H
Z_F4 = Z_CONE_TOP + F4_RISE
Z_GLASS0 = Z_F4 + GASKET_T
Z_GLASS1 = Z_GLASS0 + GLASS_L
Z_HOOD = Z_GLASS1 + GASKET_T                           # hood ferrule face
Z_HCYL0 = Z_HOOD + HOOD_CYL_START
Z_HCYL1 = Z_HCYL0 + HOOD_CYL_L
Z_HCONE1 = Z_HCYL1 + HOOD_CONE_H
Z_EXIT = Z_HCONE1 + EXIT_COLLAR_L
Z_TOP = Z_EXIT + EXIT_BEND_R + TC2_TUBE_OD / 2         # overall height

X_PIPE1 = -ELBOW_A + NPT_ENGAGE                        # hot end of the pipe
X_PIPE0 = X_PIPE1 - HEATER_PIPE_L                      # inlet face (cold end)
X_METER1 = X_PIPE0 - 2.0                               # meter spool butts the pipe inside the hose coupler
X_METER0 = X_METER1 - METER_L
X_COUP0 = X_METER0 - COUPLER_L
X_SHROUD0 = X_COUP0 - SHROUD_W
X_MOTOR0 = X_SHROUD0 - MOTOR_L
X_SIL0 = X_MOTOR0 - SIL_L
ELEMENTS = [(X_PIPE0 + ELEMENT_START + i * (ELEMENT_L + ELEMENT_GAP),
             X_PIPE0 + ELEMENT_START + i * (ELEMENT_L + ELEMENT_GAP) + ELEMENT_L) for i in range(2)]
ET_PATH = (X_PIPE1 - ELEMENTS[1][1]) + (0 - X_PIPE1)   # last coil to the ET tip, along the axis


def mm(v, nd=1):
    return f"{v:.{nd}f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------------------------------------
# SVG helper (adapted from public/static/led-candlestick/generate_candlestick.py)

STYLE = """<style>
  .bg{fill:#fff}
  .st{fill:#d3d8de;stroke:#2f3a45;stroke-width:1.2;stroke-linejoin:round}
  .st2{fill:#bcc5cf;stroke:#2f3a45;stroke-width:1.2;stroke-linejoin:round}
  .ir{fill:#77777c;stroke:#222;stroke-width:1.2;stroke-linejoin:round}
  .prt{fill:#f3dfb4;stroke:#8a6a2a;stroke-width:1.2;stroke-linejoin:round}
  .gl{fill:#e3f1f8;stroke:#4f86a8;stroke-width:1.2}
  .gk{fill:#2b2b2b;stroke:#111;stroke-width:.6}
  .ins{fill:#f6f0e4;stroke:#b4a27c;stroke-width:1;stroke-dasharray:4 2}
  .el{fill:#f0a35e;stroke:#a14d12;stroke-width:1}
  .coil{fill:none;stroke:#a14d12;stroke-width:1.1}
  .air{fill:#f2f8fd;stroke:none}
  .void{fill:#fff;stroke:#2f3a45;stroke-width:1}
  .ply{fill:none;stroke:#8b6b3d;stroke-width:1.4}
  .grn{fill:#b7d48a;stroke:#5d7f2c;stroke-width:1}
  .rst{fill:none;stroke:#6b3d1e;stroke-width:2;stroke-dasharray:6 3}
  .rstb{fill:#6b3d1e;fill-opacity:.22;stroke:none}
  .hatch{fill:url(#hatch);stroke:#c08a2a;stroke-width:1;stroke-dasharray:6 3}
  .hid{fill:none;stroke:#6a7480;stroke-width:1;stroke-dasharray:5 3}
  .cl{fill:none;stroke:#999;stroke-width:.8;stroke-dasharray:14 4 3 4}
  .flow{fill:none;stroke:#2c7bc0;stroke-width:2.2}
  .tube{fill:none;stroke:#2f3a45;stroke-linejoin:round;stroke-linecap:butt}
  .tubein{fill:none;stroke:#f2f8fd;stroke-linejoin:round;stroke-linecap:butt}
  .sil{fill:#d9776a;stroke:#8a2f22;stroke-width:1}
  .hose{fill:none;stroke:#3f8f5a;stroke-width:2}
  .prb{fill:none;stroke:#444;stroke-width:3;stroke-linecap:round}
  .w2{fill:none;stroke:#333;stroke-width:1.5}
  .wl1{fill:none;stroke:#111;stroke-width:2.6}
  .wl2{fill:none;stroke:#c0392b;stroke-width:2.6}
  .wn{fill:none;stroke:#8a8a8a;stroke-width:2.2}
  .wpe{fill:none;stroke:#2e8b3a;stroke-width:2.2}
  .wac{fill:none;stroke:#7a3fb0;stroke-width:2}
  .wlv{fill:none;stroke:#1f5fa8;stroke-width:1.6}
  .dim{stroke:#1f5fa8;stroke-width:1;fill:none}
  .ext{stroke:#8fb0d8;stroke-width:.8}
  .ldr{stroke:#888;stroke-width:.8;fill:none}
  .box{fill:#fff;stroke:#333;stroke-width:1.4}
  .boxs{fill:#eef3f8;stroke:#2f3a45;stroke-width:1.4}
  .boxw{fill:#fdf1e6;stroke:#a14d12;stroke-width:1.4}
  .boxg{fill:#e4f2e0;stroke:#2f5d36;stroke-width:1.4}
  .boxp{fill:#f1e8f8;stroke:#7a3fb0;stroke-width:1.4}
  .cutl{fill:none;stroke:#111;stroke-width:1.2}
  .fold{fill:none;stroke:#c0392b;stroke-width:1;stroke-dasharray:6 3}
  .hole{fill:#fff;stroke:#111;stroke-width:.9}
  .t{font:14px 'Helvetica Neue',Arial,sans-serif;fill:#1f3a5f}
  .n{font:14px 'Helvetica Neue',Arial,sans-serif;fill:#333}
  .s{font:12px 'Helvetica Neue',Arial,sans-serif;fill:#555}
  .b{font:600 14px 'Helvetica Neue',Arial,sans-serif;fill:#222}
  .z{font:italic 13px 'Helvetica Neue',Arial,sans-serif;fill:#a14d12}
  .h{font:600 18px 'Helvetica Neue',Arial,sans-serif;fill:#222}
</style>
<defs><marker id="a" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0,0 L8,4 L0,8 z" fill="#1f5fa8"/></marker>
<marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto">
<path d="M0,0 L10,5 L0,10 z" fill="#2c7bc0"/></marker>
<pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
<rect width="10" height="10" fill="#fdf6e6"/><line x1="0" y1="0" x2="0" y2="10" stroke="#e2b660" stroke-width="2"/></pattern></defs>"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Svg:
    """x right, y (or z) up; k px per mm; (ox, oy) is the pixel position of model (0, 0).
    view() returns another Svg that draws into the same file at a different origin/scale."""

    def __init__(self, w, h, ox, oy, k, parts=None):
        self.w, self.h, self.ox, self.oy, self.k = w, h, ox, oy, k
        self.p = [] if parts is None else parts

    def view(self, ox, oy, k):
        return Svg(self.w, self.h, ox, oy, k, self.p)

    def X(self, v): return self.ox + v * self.k
    def Y(self, v): return self.oy - v * self.k

    def raw(self, s): self.p.append(s)

    def poly(self, pts, cls, extra=""):
        self.p.append(f'<polygon class="{cls}" {extra} points="' + " ".join(f"{self.X(x):.1f},{self.Y(y):.1f}" for x, y in pts) + '"/>')

    def rect(self, x0, x1, y0, y1, cls):
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], cls)

    def circle(self, x, y, d, cls):
        self.p.append(f'<circle class="{cls}" cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{d / 2 * self.k:.2f}"/>')

    def line(self, x0, y0, x1, y1, cls="hid", extra=""):
        self.p.append(f'<line class="{cls}" {extra} x1="{self.X(x0):.1f}" y1="{self.Y(y0):.1f}" x2="{self.X(x1):.1f}" y2="{self.Y(y1):.1f}"/>')

    def path(self, pts, cls, extra=""):
        self.p.append(f'<polyline class="{cls}" {extra} points="' + " ".join(f"{self.X(x):.1f},{self.Y(y):.1f}" for x, y in pts) + '"/>')

    def tube(self, pts, od, idd):
        """A round duct along a centreline, drawn in section: wall stroke, then bore stroke."""
        self.path(pts, "tube", f'style="stroke-width:{od * self.k:.1f}"')
        self.path(pts, "tubein", f'style="stroke-width:{idd * self.k:.1f}"')

    def flow(self, pts):
        self.path(pts, "flow", 'marker-end="url(#f)"')

    def text(self, px, py, s, cls="n", anchor="start"):
        self.p.append(f'<text class="{cls}" x="{px:.1f}" y="{py:.1f}" text-anchor="{anchor}">{esc(s)}</text>')

    def lines(self, px, py, rows, cls="n", anchor="start", dy=17):
        for i, s in enumerate(rows):
            self.text(px, py + i * dy, s, cls, anchor)

    def note(self, x, y, px, py, s, anchor="start", cls="n", rows=None):
        """Leader from model point (x, y) to a label at pixel (px, py)."""
        self.p.append(f'<line class="ldr" x1="{self.X(x):.1f}" y1="{self.Y(y):.1f}" x2="{px:.1f}" y2="{py - 4:.1f}"/>')
        self.p.append(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="1.8" fill="#666"/>')
        tx = px + (4 if anchor == "start" else -4)
        self.text(tx, py, s, cls, anchor)
        for i, r in enumerate(rows or []):
            self.text(tx, py + 16 * (i + 1), r, "s", anchor)

    def balloon(self, x, y, px, py, n, r=11):
        """Numbered callout at pixel (px, py) with a leader to model point (x, y)."""
        mx, my = self.X(x), self.Y(y)
        L = math.hypot(px - mx, py - my) or 1
        self.p.append(f'<line class="ldr" style="stroke:#555" x1="{mx:.1f}" y1="{my:.1f}" x2="{px - (px - mx) / L * r:.1f}" y2="{py - (py - my) / L * r:.1f}"/>')
        self.p.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="1.8" fill="#555"/>')
        self.p.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="#fff" stroke="#333" stroke-width="1.2"/>')
        self.text(px, py + 4.5, str(n), "b", "middle")

    def dim_h(self, x0, x1, y, py, label=None, ty=None):
        for x in (x0, x1):
            self.p.append(f'<line class="ext" x1="{self.X(x):.1f}" y1="{self.Y(y):.1f}" x2="{self.X(x):.1f}" y2="{py + (5 if py > self.Y(y) else -5):.1f}"/>')
        self.p.append(f'<line class="dim" marker-start="url(#a)" marker-end="url(#a)" x1="{self.X(x0):.1f}" y1="{py:.1f}" x2="{self.X(x1):.1f}" y2="{py:.1f}"/>')
        self.text((self.X(x0) + self.X(x1)) / 2, py - 5 if ty is None else ty, label or mm(abs(x1 - x0)), "t", "middle")

    def dim_v(self, y0, y1, x, px, label=None, side="left", ext=True):
        if ext:
            for y in (y0, y1):
                self.p.append(f'<line class="ext" x1="{self.X(x):.1f}" y1="{self.Y(y):.1f}" x2="{px + (5 if px > self.X(x) else -5):.1f}" y2="{self.Y(y):.1f}"/>')
        self.p.append(f'<line class="dim" marker-start="url(#a)" marker-end="url(#a)" x1="{px:.1f}" y1="{self.Y(y0):.1f}" x2="{px:.1f}" y2="{self.Y(y1):.1f}"/>')
        tx = px - 6 if side == "left" else px + 6
        self.text(tx, (self.Y(y0) + self.Y(y1)) / 2 + 5, label or mm(abs(y1 - y0)), "t", "end" if side == "left" else "start")

    def save(self, name, title, heading=None):
        out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">'
               f'<title>{esc(title)}</title>{STYLE}<rect class="bg" width="{self.w}" height="{self.h}"/>'
               f'<text class="h" x="20" y="32">{esc(heading or title)}</text>' + "".join(self.p) + "</svg>\n")
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            f.write(out)


# === DRAWINGS ===

def rounded(pts, r, n=10):
    """Polyline with right-angle corners rounded to radius r (for duct centrelines)."""
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        p0, p1, p2 = pts[i - 1], pts[i], pts[i + 1]
        a = (p0[0] - p1[0], p0[1] - p1[1]); la = math.hypot(*a); a = (a[0] / la, a[1] / la)
        b = (p2[0] - p1[0], p2[1] - p1[1]); lb = math.hypot(*b); b = (b[0] / lb, b[1] / lb)
        c = (p1[0] + (a[0] + b[0]) * r, p1[1] + (a[1] + b[1]) * r)
        t0 = math.atan2(p1[1] + a[1] * r - c[1], p1[0] + a[0] * r - c[0])
        t1 = math.atan2(p1[1] + b[1] * r - c[1], p1[0] + b[0] * r - c[0])
        dt = (t1 - t0 + math.pi) % (2 * math.pi) - math.pi
        out += [(c[0] + r * math.cos(t0 + dt * j / n), c[1] + r * math.sin(t0 + dt * j / n)) for j in range(n + 1)]
    out.append(pts[-1])
    return out


TW = 1.3   # drawn thickness of 24 ga sheet walls (true 0.64; exaggerated so it shows)
RB, RT = CONE_BOT_D / 2, CONE_TOP_D / 2
BT_WALL = (RB + BT_ABOVE * TAN_HALF, Z_THROAT + BT_ABOVE)
N_OUT = (math.cos(math.radians(CONE_INCL / 2)), -math.sin(math.radians(CONE_INCL / 2)))   # out of the cone wall
BT_TIP = (BT_WALL[0] - N_OUT[0] * sum(BT_INSERT) / 2, BT_WALL[1] - N_OUT[1] * sum(BT_INSERT) / 2)
PORT_C = (HOOD_D / 2, Z_HCYL0 + PORT_Z)
PORT_U = (math.cos(math.radians(PORT_DEG)), math.sin(math.radians(PORT_DEG)))
FOUNTAIN = Z_HCONE1 - (Z_THROAT + BED["1 lb"][1][1])     # top of a roasted 1 lb bed to the hood cone top


def sides(v, fn):
    for s in (1, -1):
        fn(s)


def ring_rect(v, r0, r1, z0, z1, cls):
    for s in (1, -1):
        a, b = sorted((s * r0, s * r1))
        v.rect(a, b, z0, z1, cls)


def bed_fill(v, s, depth, cls):
    """Bed from the throat up to depth, in the half-bore on side s (+1 right, -1 left)."""
    h = min(depth, CONE_H)
    pts = [(0, Z_THROAT), (s * RB, Z_THROAT), (s * (RB + h * TAN_HALF), Z_THROAT + h)]
    if depth > CONE_H:
        pts += [(s * GLASS_ID / 2, Z_CONE_TOP), (s * GLASS_ID / 2, Z_THROAT + depth)]
    pts.append((0, Z_THROAT + depth))
    v.poly(pts, cls)


def column(v, beds=True):
    """Elbow, throat stack, cone module, glass and hood, in section (model mm, x=0 on the axis)."""
    # air in the bore
    v.rect(-HEATER_BORE / 2, HEATER_BORE / 2, Z_AX - HEATER_BORE / 2, Z_FERRULE, "air")
    v.rect(-TC2_BORE / 2, TC2_BORE / 2, Z_FERRULE, Z_THROAT, "air")
    v.poly([(-RB, Z_THROAT), (RB, Z_THROAT), (RT, Z_CONE_TOP), (-RT, Z_CONE_TOP)], "air")
    v.rect(-RT, RT, Z_CONE_TOP, Z_HCYL1, "air")
    v.poly([(-HOOD_D / 2, Z_HCYL1), (HOOD_D / 2, Z_HCYL1), (HOOD_EXIT_D / 2, Z_HCONE1), (-HOOD_EXIT_D / 2, Z_HCONE1)], "air")
    v.rect(-HOOD_EXIT_D / 2, HOOD_EXIT_D / 2, Z_HCONE1, Z_EXIT, "air")
    if beds:
        for s, key in ((-1, "0.5 lb"), (1, "1 lb")):
            g, (r0, r1) = BED[key]
            bed_fill(v, s, r1, "rstb")
            bed_fill(v, s, g, "grn")
            for dep in (r0, r1):
                x1 = s * (GLASS_ID / 2 if dep > CONE_H else RB + dep * TAN_HALF)
                v.line(0, Z_THROAT + dep, x1, Z_THROAT + dep, "rst")
        v.line(0, Z_THROAT - 2, 0, Z_THROAT + 230, "w2", 'style="stroke-width:1"')
    # elbow (malleable iron) and the one NPT × tri-clamp adapter
    e, b = ELBOW_OD / 2, HEATER_BORE / 2
    v.poly([(-ELBOW_A, Z_AX - e), (e, Z_AX - e), (e, Z_ELBOW_TOP), (-e, Z_ELBOW_TOP), (-e, Z_AX + e), (-ELBOW_A, Z_AX + e)], "ir")
    v.poly([(-ELBOW_A, Z_AX - b), (b, Z_AX - b), (b, Z_ELBOW_TOP), (-b, Z_ELBOW_TOP), (-b, Z_AX + b), (-ELBOW_A, Z_AX + b)], "air")
    ring_rect(v, TC2_BORE / 2, 30.0, Z_ELBOW_TOP - NPT_ENGAGE, Z_ELBOW_TOP, "st")
    ring_rect(v, TC2_BORE / 2, 33.0, Z_ELBOW_TOP, Z_FERRULE - 6, "st")
    ring_rect(v, TC2_BORE / 2, TC2_FLANGE / 2, Z_FERRULE - 6, Z_FERRULE, "st")
    # throat stack: gasket, orifice ring, gasket
    ring_rect(v, TC2_BORE / 2, TC2_FLANGE / 2, Z_FERRULE, Z_RING, "gk")
    ring_rect(v, RING_ID / 2, RING_OD / 2, Z_RING, Z_RING + RING_T, "st2")
    ring_rect(v, TC2_BORE / 2, TC2_FLANGE / 2, Z_RING + RING_T, Z_CM, "gk")
    ring_rect(v, TC2_FLANGE / 2 + 0.5, TC2_FLANGE / 2 + 6, Z_FERRULE - 7, Z_CM + 7, "ir")      # 2″ wing-nut clamp
    # cone module
    ring_rect(v, TC2_BORE / 2, TC2_FLANGE / 2, Z_CM, Z_CM + 6, "st")
    ring_rect(v, TC2_BORE / 2, TC2_TUBE_OD / 2, Z_CM + 6, Z_THROAT + 1, "st")
    ring_rect(v, SCREEN_D / 2 - TW, SCREEN_D / 2, Z_THROAT - COLLAR_H, Z_THROAT, "st2")
    v.line(-SCREEN_D / 2, Z_THROAT, SCREEN_D / 2, Z_THROAT, "w2", 'style="stroke-dasharray:2 2;stroke-width:2"')
    for s in (1, -1):
        v.poly([(s * RB, Z_THROAT), (s * RT, Z_CONE_TOP), (s * (RT + TW), Z_CONE_TOP), (s * (RB + TW), Z_THROAT)], "st")
    z_f4b = Z_F4 - F4_LEN
    ring_rect(v, RT, TC4_TUBE_OD / 2, z_f4b, Z_F4 - 6, "st")
    ring_rect(v, RT, TC4_FLANGE / 2, Z_F4 - 6, Z_F4, "st")
    ring_rect(v, RT - TW, RT, z_f4b, z_f4b + COLLAR_H, "st2")
    # BT bulkhead, probe and lead
    wx, wz = BT_WALL
    t = (-N_OUT[1], N_OUT[0])
    v.poly([(wx + t[0] * 5, wz + t[1] * 5), (wx + N_OUT[0] * 10 + t[0] * 5, wz + N_OUT[1] * 10 + t[1] * 5),
            (wx + N_OUT[0] * 10 - t[0] * 5, wz + N_OUT[1] * 10 - t[1] * 5), (wx - t[0] * 5, wz - t[1] * 5)], "st2")
    v.path([BT_TIP, (wx + N_OUT[0] * 40, wz + N_OUT[1] * 40)], "prb")
    # gaskets and 4″ clamps
    ring_rect(v, RT, TC4_FLANGE / 2, Z_F4, Z_GLASS0, "gk")
    ring_rect(v, RT, TC4_FLANGE / 2, Z_GLASS1, Z_HOOD, "gk")
    for z0, z1 in ((Z_F4 - 7, Z_GLASS0 + 7), (Z_GLASS1 - 7, Z_HOOD + 7)):
        ring_rect(v, TC4_FLANGE / 2 + 0.5, TC4_FLANGE / 2 + 7, z0, z1, "ir")
    # sight glass: end ferrules, end plates, borosilicate tube, tie rods with Belleville stacks
    ring_rect(v, RT, TC4_FLANGE / 2, Z_GLASS0, Z_GLASS0 + 6, "st")
    ring_rect(v, RT, TC4_FLANGE / 2, Z_GLASS1 - 6, Z_GLASS1, "st")
    ring_rect(v, GLASS_ID / 2 + GLASS_WALL + 1, 80.0, Z_GLASS0 + 8, Z_GLASS0 + 14, "st2")
    ring_rect(v, GLASS_ID / 2 + GLASS_WALL + 1, 80.0, Z_GLASS1 - 14, Z_GLASS1 - 8, "st2")
    ring_rect(v, GLASS_ID / 2, GLASS_ID / 2 + GLASS_WALL, Z_GLASS0 + 6, Z_GLASS1 - 6, "gl")
    for s in (1, -1):
        v.line(s * 73, Z_GLASS0 + 2, s * 73, Z_GLASS1 + 4, "w2")
        v.rect(s * 73 - 4, s * 73 + 4, Z_GLASS0 + 2, Z_GLASS0 + 8, "ir")
        v.path([(s * 73 - 5, Z_GLASS1 - 8), (s * 73 + 5, Z_GLASS1 - 6), (s * 73 - 5, Z_GLASS1 - 4),
                (s * 73 + 5, Z_GLASS1 - 2), (s * 73 - 5, Z_GLASS1)], "w2", 'style="stroke:#a14d12"')
        v.rect(s * 73 - 4, s * 73 + 4, Z_GLASS1, Z_GLASS1 + 5, "ir")
    # hood
    ring_rect(v, RT, TC4_FLANGE / 2, Z_HOOD, Z_HOOD + 6, "st")
    ring_rect(v, RT, TC4_TUBE_OD / 2, Z_HOOD + 6, Z_HOOD + F4_LEN, "st")
    ring_rect(v, HOOD_D / 2 - TW, HOOD_D / 2, Z_HCYL0, Z_HCYL1, "st")
    for s in (1, -1):
        v.poly([(s * HOOD_D / 2, Z_HCYL1), (s * HOOD_EXIT_D / 2, Z_HCONE1), (s * (HOOD_EXIT_D / 2 + TW), Z_HCONE1 + 0.5),
                (s * (HOOD_D / 2 + TW), Z_HCYL1 + 0.5)], "st")
    ring_rect(v, HOOD_EXIT_D / 2, HOOD_EXIT_D / 2 + TW, Z_HCONE1, Z_EXIT, "st")
    # loading port, 2″ at 45°, with slip cap
    px, pz = PORT_C
    end = (px + PORT_U[0] * 52, pz + PORT_U[1] * 52)
    v.tube([(px - PORT_U[0] * 8, pz - PORT_U[1] * 8), end], PORT_OD, PORT_OD - 2 * TW)
    v.path([(px + PORT_U[0] * 44, pz + PORT_U[1] * 44), (px + PORT_U[0] * 60, pz + PORT_U[1] * 60)], "tube",
           f'style="stroke-width:{(PORT_OD + 5) * v.k:.1f};stroke:#5b6670"')


def base(v):
    """Everything below the throat except the elbow: printed cold side, meter, heater pipe."""
    zc = Z_AX
    # printable zone, plywood base, top plate
    v.rect(X_SIL0 - 6, X_METER1 + 1, 6, Z_PLATE - 8, "hatch")
    v.rect(X_MOTOR0 - 8, 130, 0, Z_PLATE - 3, "ply")
    v.rect(X_MOTOR0 - 8, -40, Z_PLATE - 3, Z_PLATE, "st2")
    v.rect(40, 130, Z_PLATE - 3, Z_PLATE, "st2")
    # intake silencer: bell mouth, two baffles, foam
    v.rect(X_SIL0, X_MOTOR0, zc - SIL_H / 2, zc + SIL_H / 2, "prt")
    v.rect(X_SIL0 + 6, X_MOTOR0 - 6, zc - SIL_H / 2 + 6, zc + SIL_H / 2 - 6, "air")
    v.rect(X_SIL0 - 1, X_SIL0 + 7, zc - BELL_D / 2, zc + BELL_D / 2, "air")
    for xb, up in ((X_SIL0 + 40, True), (X_SIL0 + 75, False)):
        z0, z1 = (zc - 30, zc + SIL_H / 2 - 6) if up else (zc - SIL_H / 2 + 6, zc + 30)
        v.rect(xb, xb + 5, z0, z1, "prt")
    v.rect(X_SIL0 + 90, X_MOTOR0 - 6, zc - SIL_H / 2 + 6, zc + SIL_H / 2 - 6, "ins")
    # blower: motor can + printed collector shroud with a 2″ outlet
    v.rect(X_MOTOR0, X_SHROUD0, zc - MOTOR_D / 2, zc + MOTOR_D / 2, "st2")
    v.rect(X_SHROUD0, X_SHROUD0 + SHROUD_W - 30, zc - SHROUD_H / 2, zc + SHROUD_H / 2, "prt")
    v.rect(X_SHROUD0 + 12, X_SHROUD0 + SHROUD_W - 42, zc - SHROUD_H / 2 + 12, zc + SHROUD_H / 2 - 12, "hid")
    v.rect(X_SHROUD0 + SHROUD_W - 30, X_COUP0 + 25, zc - SHROUD_OUT_D / 2, zc + SHROUD_OUT_D / 2, "prt")
    v.rect(X_SHROUD0 + SHROUD_W - 30, X_COUP0 + 25, zc - SHROUD_OUT_D / 2 + 3, zc + SHROUD_OUT_D / 2 - 3, "air")
    # 2″ silicone coupler, shroud to meter
    v.rect(X_COUP0 - 5, X_METER0 + 25, zc - SHROUD_OUT_D / 2 - 5, zc + SHROUD_OUT_D / 2 + 5, "sil")
    v.rect(X_COUP0 - 5, X_METER0 + 25, zc - SHROUD_OUT_D / 2, zc + SHROUD_OUT_D / 2, "air")
    # printed orifice-meter spool: 2″ inlet spigot, body at the pipe OD
    v.rect(X_METER0, X_METER0 + 30, zc - SHROUD_OUT_D / 2, zc + SHROUD_OUT_D / 2, "prt")
    v.rect(X_METER0 + 30, X_METER1, zc - METER_OD / 2, zc + METER_OD / 2, "prt")
    v.rect(X_METER0, X_METER1, zc - METER_BORE / 2, zc + METER_BORE / 2, "air")
    xo = X_METER0 + ORIFICE_AT
    for s in (1, -1):
        a, b = sorted((zc + s * METER_BORE / 2, zc + s * ORIFICE_D / 2))
        v.rect(xo - ORIFICE_T / 2, xo + ORIFICE_T / 2, a, b, "prt")
    for xt in (xo - TAP_UP, xo + TAP_DN):
        v.rect(xt - 3, xt + 3, zc - METER_OD / 2 - 10, zc - METER_OD / 2, "prt")
    # hose coupler, meter to the pipe's cold end
    xh0 = X_PIPE0 - HOSE_COUPLER_L / 2
    v.rect(xh0, xh0 + HOSE_COUPLER_L, zc - PIPE_OD / 2 - 5, zc + PIPE_OD / 2 + 5, "sil")
    # heater pipe in ceramic blanket + aluminum jacket
    v.rect(X_PIPE0 + HOSE_COUPLER_L / 2 + 4, X_PIPE1 - 2, zc - PIPE_OD / 2 - INSUL_T, zc + PIPE_OD / 2 + INSUL_T, "ins")
    v.rect(X_PIPE0, X_PIPE1, zc - PIPE_OD / 2, zc + PIPE_OD / 2, "ir")
    v.rect(X_PIPE0 - 1, X_PIPE1 + 1, zc - HEATER_BORE / 2, zc + HEATER_BORE / 2, "air")
    v.rect(X_METER1 - 1, X_PIPE0 + 1, zc - METER_BORE / 2, zc + METER_BORE / 2, "air")
    v.rect(ELEMENTS[0][0] - 3, ELEMENTS[1][1] + 3, zc - HEATER_BORE / 2, zc - ELEMENT_D / 2, "st2")   # shim sleeve
    v.rect(ELEMENTS[0][0] - 3, ELEMENTS[1][1] + 3, zc + ELEMENT_D / 2, zc + HEATER_BORE / 2, "st2")
    for x0, x1 in ELEMENTS:
        v.rect(x0, x1, zc - ELEMENT_D / 2, zc + ELEMENT_D / 2, "el")
        n = 9
        v.path([(x0 + (x1 - x0) * i / n, zc + (ELEMENT_D / 2 - 4) * (1 if i % 2 else -1)) for i in range(n + 1)], "coil")
    # limit thermostat clamped to the pipe, lead exit to the terminal box
    v.rect(X_PIPE0 + LIMIT_AT - 9, X_PIPE0 + LIMIT_AT + 9, zc + PIPE_OD / 2, zc + PIPE_OD / 2 + 9, "boxw")
    v.rect(X_PIPE0 + LEADS_AT[0] + 10, X_PIPE0 + LEADS_AT[1] + 30, 8, zc - PIPE_OD / 2 - INSUL_T, "st2")
    for xl in (X_PIPE0 + LEADS_AT[0] + 18, X_PIPE0 + LEADS_AT[1] + 4):
        v.line(xl, zc - PIPE_OD / 2, xl, 30, "w2", 'style="stroke:#a14d12"')
    # ADPS across the orifice
    ax0, ax1, az0, az1 = xo - 80, xo + 45, 8, 42
    v.rect(ax0, ax1, az0, az1, "boxs")
    for xt in (xo - TAP_UP, xo + TAP_DN):
        v.path([(xt, zc - METER_OD / 2 - 10), (xt, az1 + 1)], "hose")
    # microswitch on a bracket, touching the cone module's 4″ ferrule
    zb = Z_F4 - F4_LEN
    v.rect(-80, -74, Z_PLATE, zb - 12, "st2")
    v.rect(-86, -64, zb - 12, zb - 2, "boxs")
    v.line(-64, zb - 2, -TC4_TUBE_OD / 2 + 2, zb, "w2")


def probes(v):
    # ET: tapped into the elbow's outer wall, tip on the riser centreline
    e = ELBOW_OD / 2
    v.rect(e, e + 10, Z_AX - 6, Z_AX + 6, "st2")
    v.path([(e - ET_INSERT, Z_AX), (e + 60, Z_AX)], "prb")
    # Inkbird's own K probe, up through the elbow's outside corner
    v.rect(10, 22, Z_AX - e - 10, Z_AX - e, "st2")
    v.path([(16, Z_AX - e - 40), (16, Z_AX - 12)], "prb")


def cyclone(v):
    lid, bot = CAN_LID_Z, CAN_LID_Z - CAN_H
    r = CAN_D / 2
    z_in = lid - CYC_INLET_BELOW_LID
    zh = Z_EXIT + EXIT_BEND_R
    for xl in (CAN_X - 50, CAN_X + 50):
        v.line(xl, bot, xl, Z_PLATE, "ply", 'style="stroke-width:3"')
    v.tube(rounded([(0, Z_EXIT - 25), (0, zh), (DROP_X, zh), (DROP_X, z_in), (CAN_X + r - 14, z_in)], 50),
           TC2_TUBE_OD, TC2_TUBE_OD - 2.5)
    v.rect(CAN_X - r, CAN_X + r, bot, lid, "st")
    v.rect(CAN_X - r + 2, CAN_X + r - 2, bot + 2, lid - 2, "air")
    v.rect(CAN_X - r + 6, CAN_X + r - 6, bot + 2, bot + 22, "rstb")
    v.rect(CAN_X - r - 4, CAN_X + r + 4, lid - 2, lid + 4, "st2")
    v.tube([(CAN_X, lid - VORTEX_DEPTH), (CAN_X, lid + 40)], TC2_TUBE_OD, TC2_TUBE_OD - 2.5)
    v.poly([(CAN_X - 26, lid + 40), (CAN_X + 26, lid + 40), (CAN_X + 39, lid + 70), (CAN_X - 39, lid + 70)], "st2")
    v.tube(rounded([(CAN_X, lid + 69), (CAN_X, lid + 150), (CAN_X - 130, lid + 150)], 50), EXHAUST_D + 4, EXHAUST_D - 2)
    v.flow([(CAN_X, lid + 90), (CAN_X, lid + 125)])
    v.flow([(CAN_X - 80, lid + 150), (CAN_X - 128, lid + 150)])
    v.flow([(CAN_X, lid - 100), (CAN_X, lid - 30)])


LEGEND = [
    "printed intake silencer, PETG: Ø80 bell, 2 baffles, foam",
    "Ametek Lamb 116336-01 blower, peripheral bypass, 8.0 A max",
    "printed ASA collector shroud, 2″ outlet (schematic)",
    "2″ ID silicone coupler",
    f"orifice-meter spool, ASA: Ø{mm(METER_BORE)} bore × {mm(METER_L)},\nØ{mm(ORIFICE_D)} × {mm(ORIFICE_T)} orifice, taps {mm(TAP_UP)} up / {mm(TAP_DN)} down",
    f"Dwyer ADPS-04-2-N across the orifice taps,\ntrip {ADPS_TRIP}",
    f"{mm(HOSE_COUPLER_L)} mm silicone hose coupler, meter to the pipe",
    f"manual-reset limit thermostat, 120 °C NC\n(Honeywell 2455RM), {mm(LIMIT_AT)} from the inlet face",
    "2 × 1,980 W heat-gun elements end to end, in a\nshim sleeve; wired in parallel on 240 V",
    f"2″ sch-40 black iron × {mm(HEATER_PIPE_L / IN)}″, Ø{mm(HEATER_BORE)} bore;\n1″ ceramic blanket, aluminum jacket",
    "leads exit 20–60 from the inlet face through ceramic\nbushings into a grounded steel terminal box",
    "2″ malleable-iron 90° elbow\n(upgrade: stainless tri-clamp spool + elbow)",
    f"ET probe tapped into the elbow, tip on the riser\ncentreline, {mm(ET_PATH, 0)} past the last coil",
    "Inkbird ITC-100RH K probe at the heater outlet:\nindependent 330 °C limit",
    "the one 2″ NPT × 2″ tri-clamp adapter (elbow ferrule)",
    "2″ wing-nut clamp on the throat stack (detail A)",
    "chamber-seated microswitch on a bracket",
    f"cone module: 60° cone Ø{mm(CONE_BOT_D)} → Ø{mm(CONE_TOP_D)}, BT bulkhead (detail A)",
    "4″ clamp + graphite gasket, both glass joints",
    f"4″ × 12″ borosilicate sight glass, Ø{mm(GLASS_ID)} ID (est.);\ntie rods with Belleville washers",
    f"hood: Ø{mm(HOOD_D)} × {mm(HOOD_CYL_L)} cylinder + 60° cone, 24 ga 304, ≈ 230 °C",
    f"2″ loading port at {mm(PORT_DEG)}°, centre {mm(PORT_Z)} up the cylinder, slip cap",
    f"Ø{mm(HOOD_EXIT_D)} ID × {mm(EXIT_COLLAR_L)} exit collar; 2″ tube to the cyclone",
    f"1 gal steel-can cyclone: tangential inlet {mm(CYC_INLET_BELOW_LID)} below\nthe lid, vortex finder {mm(VORTEX_DEPTH)} down; empty every roast",
    "2→3″ increaser, 3″ semi-rigid duct to a window, ≤ 3 m",
]
LEGEND_COLS = [(0, 9), (9, 17), (17, 25)]


def draw_section():
    K = 0.75
    W, ox = 1460, 30 - X_SIL0 * K
    oy = 72 + Z_TOP * K
    d = Svg(W, 0, ox, oy, K)
    base(d)
    column(d)
    probes(d)
    cyclone(d)
    d.line(X_MOTOR0 - 8, 0, 200, 0, "w2")
    zc = Z_AX
    d.flow([(X_SIL0 - 45, zc), (X_SIL0 + 2, zc)])
    d.flow([(X_METER0 + 5, zc - 12), (X_METER0 + 50, zc - 12)])
    d.flow([(X_PIPE1 - 30, zc), (X_PIPE1 + 5, zc)])
    d.flow([(-12, Z_AX + 30), (-12, Z_FERRULE - 2)])
    d.flow([(0, Z_THROAT + 250), (0, Z_THROAT + 330)])
    d.flow([(0, Z_HCONE1 - 5), (0, Z_EXIT + 10)])
    d.flow([(DROP_X + 120, Z_EXIT + EXIT_BEND_R), (DROP_X + 70, Z_EXIT + EXIT_BEND_R)])

    # ---- balloons
    xo = X_METER0 + ORIFICE_AT
    B = [  # n, model target, balloon pixel
        (1, (X_SIL0 + 30, zc + 40), (d.X(X_SIL0 + 30), d.Y(Z_PLATE + 42))),
        (2, (X_MOTOR0 + 75, zc + 40), (d.X(X_MOTOR0 + 75), d.Y(Z_PLATE + 42))),
        (3, (X_SHROUD0 + 40, zc + 60), (d.X(X_SHROUD0 + 40), d.Y(Z_PLATE + 42))),
        (4, (X_COUP0 + 15, zc + 28), (d.X(X_COUP0 + 5), d.Y(Z_PLATE + 42))),
        (5, (X_METER0 + 110, zc + METER_OD / 2), (d.X(X_METER0 + 125), d.Y(Z_PLATE + 42))),
        (6, (xo - 80, 25), (d.X(xo - 105), d.Y(25))),
        (7, (X_PIPE0 + 10, zc + PIPE_OD / 2 + 5), (d.X(X_PIPE0 + 22), d.Y(Z_PLATE + 42))),
        (8, (X_PIPE0 + LIMIT_AT, zc + PIPE_OD / 2 + 9), (d.X(X_PIPE0 + 72), d.Y(Z_PLATE + 42))),
        (9, (ELEMENTS[1][0] + 30, zc + 10), (d.X(ELEMENTS[1][0] + 30), d.Y(Z_PLATE + 42))),
        (10, (X_PIPE1 - 25, zc + PIPE_OD / 2 + INSUL_T), (d.X(-105), d.Y(Z_PLATE + 24))),
        (11, (X_PIPE0 + 85, 24), (d.X(X_PIPE0 + 135), d.Y(24))),
        (12, (-ELBOW_OD / 2 + 4, zc - 28), (d.X(-70), d.Y(18))),
        (13, (ELBOW_OD / 2 + 55, zc), (d.X(150), d.Y(zc + 8))),
        (14, (16, zc - ELBOW_OD / 2 - 35), (d.X(150), d.Y(30))),
        (15, (33, Z_FERRULE - 20), (d.X(150), d.Y(Z_FERRULE - 38))),
        (16, (TC2_FLANGE / 2 + 6, Z_CM), (d.X(150), d.Y(Z_CM + 20))),
        (17, (-86, Z_F4 - F4_LEN - 7), (d.X(-125), d.Y(Z_F4 + 8))),
        (18, (BT_WALL[0] + N_OUT[0] * 40, BT_WALL[1] + N_OUT[1] * 40), (d.X(150), d.Y(Z_THROAT + 50))),
        (19, (TC4_FLANGE / 2 + 7, Z_GLASS1), (d.X(110), d.Y(Z_GLASS1 - 25))),
        (20, (GLASS_ID / 2 + GLASS_WALL, Z_GLASS1 - 90), (d.X(110), d.Y(Z_GLASS1 - 90))),
        (21, (HOOD_D / 2 + 1, Z_HCYL1 - 5), (d.X(110), d.Y(Z_HCYL1 + 25))),
        (22, (PORT_C[0] + PORT_U[0] * 56, PORT_C[1] + PORT_U[1] * 56), (d.X(110), d.Y(Z_HCYL1 - 25))),
        (23, (HOOD_EXIT_D / 2 + TW, Z_EXIT - 20), (d.X(110), d.Y(Z_EXIT))),
        (24, (CAN_X - CAN_D / 2, CAN_LID_Z - 120), (d.X(CAN_X - CAN_D / 2 - 40), d.Y(CAN_LID_Z - 120))),
        (25, (CAN_X - 39, CAN_LID_Z + 55), (d.X(CAN_X - 90), d.Y(CAN_LID_Z + 55))),
    ]
    for n, (x, z), (px, py) in B:
        d.balloon(x, z, px, py, n)

    # ---- bed levels and fountain room (left of the column)
    xa = d.X(-RT - 30)
    for z0, z1, lab in ((Z_THROAT, Z_CONE_TOP, f"{mm(CONE_H)}"), (Z_GLASS0, Z_GLASS1, f"{mm(GLASS_L)} glass (12″)"),
                        (Z_HCYL0, Z_HCYL1, f"{mm(HOOD_CYL_L)} hood"), (Z_HCYL1, Z_HCONE1, f"{mm(HOOD_CONE_H)}"),
                        (Z_HCONE1, Z_EXIT, f"{mm(EXIT_COLLAR_L)} exit")):
        d.dim_v(z0, z1, -RT, xa, lab)
    xb = d.X(-RT - 175)
    top1 = Z_THROAT + BED["1 lb"][1][1]
    d.dim_v(Z_THROAT, top1, -RB, xb, f"{mm(BED['1 lb'][1][1], 0)} roasted 1 lb bed")
    d.dim_v(top1, Z_HCONE1, -RT, xb, f"{mm(FOUNTAIN, 0)} fountain room")
    d.text(xb - 6, d.Y((top1 + Z_HCONE1) / 2) + 22, "(need ≈ 200–300, est.)", "s", "end")
    # bed legend
    lx, ly = 30, d.Y(Z_PLATE + 420)
    d.text(lx, ly, "Bed levels above the throat (derived)", "b")
    d.lines(lx, ly + 18, ["left half of the bore: 0.5 lb, right half: 1 lb",
                          f"0.5 lb: green {mm(BED['0.5 lb'][0])}, roasted {mm(BED['0.5 lb'][1][0])}–{mm(BED['0.5 lb'][1][1])}",
                          f"1 lb: green {mm(BED['1 lb'][0])}, roasted {mm(BED['1 lb'][1][0])}–{mm(BED['1 lb'][1][1])}"], "n", dy=17)
    d.raw(f'<rect x="{lx}" y="{ly + 62}" width="18" height="11" class="grn"/>')
    d.text(lx + 24, ly + 72, "green beans", "s")
    d.raw(f'<rect x="{lx + 110}" y="{ly + 62}" width="18" height="11" class="rstb" style="stroke:#6b3d1e;stroke-dasharray:4 2"/>')
    d.text(lx + 134, ly + 72, "roasted (range)", "s")

    # ---- overall and throat heights (right edge of the column area)
    d.dim_v(0, Z_TOP, 0, d.X(175), f"{mm(Z_TOP, 0)} overall ({mm(Z_TOP / IN)}″)", "right")
    d.dim_v(0, Z_THROAT, 0, d.X(195), " ", "right")
    d.lines(d.X(195) + 6, d.Y(80), [f"{mm(Z_THROAT, 0)} floor", "to throat"], "t", dy=16)

    # ---- dims along the heater (below the floor)
    yb = d.Y(0)
    yd = yb + 22
    d.dim_h(X_PIPE0, ELEMENTS[0][0], 0, yd, f"{mm(ELEMENT_START)}")
    d.dim_h(ELEMENTS[0][0], ELEMENTS[0][1], 0, yd, f"{mm(ELEMENT_L)} (est.)")
    d.dim_h(ELEMENTS[1][0], ELEMENTS[1][1], 0, yd, f"{mm(ELEMENT_L)} (est.)")
    d.dim_h(ELEMENTS[1][1], 0, 0, yd, f"{mm(ET_PATH, 0)} last coil → ET")
    d.dim_h(X_METER0, X_METER1, 0, yd, f"{mm(METER_L)} meter")
    d.dim_h(X_PIPE0, X_PIPE1, 0, yd + 34, f"{mm(HEATER_PIPE_L)} pipe ({mm(HEATER_PIPE_L / IN)}″ nipple), from the inlet face")
    d.text(d.X(X_SIL0), yd + 4, f"heater bore Ø{mm(HEATER_BORE)}, meter Ø{mm(METER_BORE)}, orifice Ø{mm(ORIFICE_D)}", "t")

    # ---- zones
    d.lines(d.X(X_SIL0) + 2, d.Y(Z_PLATE + 150), ["3D printing allowed (hatched): cold side only,",
                                                  "room air to ≈ 60 °C. Nothing downstream of",
                                                  "the pipe's cold end is printable."], "z", dy=16)
    d.text(d.X(X_SIL0 + 45), d.Y(Z_PLATE) - 6, "room air", "z")
    d.text(d.X(X_METER0 + 10), d.Y(Z_PLATE) - 8, "30–60 °C", "z")
    d.text(d.X(X_PIPE0 + 130), d.Y(Z_PLATE) + 14, "ET up to 300 °C (330 °C limit)", "z")
    d.text(d.X(DROP_X + 30), d.Y(Z_TOP) - 8, "to the cyclone, 20–45 SCFM", "z")

    # ---- legend
    ly0 = yd + 74
    d.text(20, ly0, "Parts (numbers on the drawing)", "b")
    ybot = ly0
    for c, (i0, i1) in enumerate(LEGEND_COLS):
        x, y = 20 + c * 480, ly0 + 26
        for i in range(i0, i1):
            d.raw(f'<circle cx="{x + 9}" cy="{y - 5}" r="9" fill="#fff" stroke="#333" stroke-width="1"/>')
            d.text(x + 9, y - 1, str(i + 1), "s", "middle")
            for k, row in enumerate(LEGEND[i].split("\n")):
                d.text(x + 24, y + k * 15, row, "s")
            y += 15 * len(LEGEND[i].split("\n")) + 7
        ybot = max(ybot, y)
    d.h = int(ybot + 6)
    detail_throat(d)
    d.save("roaster-section.svg", "Fluid-bed roaster: section through the air path (mm)")


def detail_throat(d):
    KI = 1.7
    fx0, fy0, fx1, fy1 = 1012, 46, 1452, 352
    ox, oy = 1231, fy0 + 40 + (Z_F4 + 10) * KI
    v = d.view(ox, oy, KI)
    d.raw(f'<rect x="{fx0}" y="{fy0}" width="{fx1 - fx0}" height="{fy1 - fy0}" fill="#fff" stroke="#999" stroke-width="1"/>')
    d.raw(f'<clipPath id="cA"><rect x="{fx0 + 1}" y="{fy0 + 1}" width="{fx1 - fx0 - 2}" height="{fy1 - fy0 - 2}"/></clipPath><g clip-path="url(#cA)">')
    column(v)
    d.raw("</g>")
    d.raw(f'<rect x="{fx0 + 1}" y="{fy0 + 1}" width="{fx1 - fx0 - 2}" height="28" fill="#fff"/>')
    d.text(fx0 + 10, fy0 + 20, "Detail A: throat and cone module (×2.3)", "b")
    v.dim_h(-RING_ID / 2, RING_ID / 2, Z_RING, v.Y(Z_FERRULE) + 24, f"Ø{mm(RING_ID)} ring")
    v.dim_h(-RT, RT, Z_F4, v.Y(Z_F4) - 8, f"Ø{mm(TC4_BORE)}")
    v.dim_v(Z_THROAT, Z_CONE_TOP, -RT, v.X(-RT - 7), f"{mm(CONE_H)}")
    L, R = fx0 + 100, fx1 - 72
    v.note(-RT + 1, Z_F4 - F4_LEN + 8, L, v.Y(Z_CONE_TOP + 20), "97×15 collar", "end", "s")
    v.note(-(RB + 30 * TAN_HALF) - 1, Z_THROAT + 30, L, v.Y(Z_CONE_TOP + 3), "60° cone, 24 ga", "end", "s")
    v.note(-RB + 3, Z_THROAT, L, v.Y(Z_THROAT) + 10, "Ø47.5 throat,", "end", "s", rows=["Ø47 perf. disc"])
    v.note(-TC2_FLANGE / 2 + 3, Z_RING + 0.4, L, v.Y(Z_RING) + 20, f"ring {mm(RING_OD)}/{mm(RING_ID)}", "end", "s")
    v.note(-TC2_FLANGE / 2 + 3, Z_FERRULE + 0.8, L, v.Y(Z_FERRULE) + 40, "graphite gaskets", "end", "s")
    v.note(BT_WALL[0] + N_OUT[0] * 38, BT_WALL[1] + N_OUT[1] * 38, fx1 - 136, v.Y(Z_THROAT - 6), "BT: 1/8 NPT bulkhead,", "start", "s",
           rows=[f"{mm(BT_ABOVE)} above the throat,", f"{mm(BT_INSERT[0])}–{mm(BT_INSERT[1])} in, square to", "the wall; tip in the", "down-moving annulus"])


def rivets_round(d):
    return max(3, round(math.pi * d / RIVET_PITCH))


def rivets_line(L):
    return math.ceil((L - 2 * RIVET_EDGE) / RIVET_PITCH) + 1


RIVETS = {
    "cone seam": rivets_line(CONE_SECTOR[0] - CONE_SECTOR[1]),
    "cone to Ø47 collar": rivets_round(SCREEN_D),
    "cone to Ø97 collar": rivets_round(97.0),
    "hood cylinder seam": rivets_line(HOOD_CYL_L),
    "hood cylinder to ferrule": rivets_round(HOOD_D),
    "hood cone to cylinder": rivets_round(HOOD_D),
    "hood cone seam": rivets_line(HOOD_SECTOR[0] - HOOD_SECTOR[1]),
    "hood cone to exit collar": rivets_round(HOOD_EXIT_D),
}


def draw_exploded():
    K, G = 1.25, 30.0
    GK_DRAW, RING_DRAW = 4.0, 3.0          # drawn thickness of gaskets and the ring (exaggerated)
    GLASS_SHOWN = 130.0                     # the 305 glass is drawn broken
    d = Svg(980, 0, 300, 0, K)
    items = []                              # (key, height)
    items += [("ferrule", 32.0), ("gk2", GK_DRAW), ("ring", RING_DRAW), ("gk2b", GK_DRAW),
              ("cone", F2_LEN + CONE_H + F4_RISE), ("gk4", GK_DRAW), ("glass", GLASS_SHOWN), ("gk4b", GK_DRAW),
              ("hood", HOOD_CYL_START + HOOD_CYL_L + HOOD_CONE_H + EXIT_COLLAR_L)]
    total = sum(h for _, h in items) + G * (len(items) - 1)
    d.oy = 70 + total * K
    d.h = int(d.oy + 40)
    z = 0.0
    pos = {}
    for key, h in items:
        pos[key] = (z, z + h)
        z += h + G
    d.line(0, -8, 0, total + 10, "cl")

    def flange2(z0, up=True):
        a, b = (z0, z0 + 6) if up else (z0 - 6, z0)
        ring_rect(d, TC2_BORE / 2, TC2_FLANGE / 2, a, b, "st")

    def flange4(z0, up=True):
        a, b = (z0, z0 + 6) if up else (z0 - 6, z0)
        ring_rect(d, RT, TC4_FLANGE / 2, a, b, "st")

    # 1 elbow ferrule (the NPT adapter's tri-clamp end)
    z0, z1 = pos["ferrule"]
    d.rect(-TC2_BORE / 2, TC2_BORE / 2, z0, z1, "air")
    ring_rect(d, TC2_BORE / 2, 33.0, z0, z1 - 6, "st")
    flange2(z1, up=False)
    d.raw(f'<line class="w2" style="stroke-dasharray:3 3" x1="{d.X(-40):.1f}" y1="{d.Y(z0):.1f}" x2="{d.X(40):.1f}" y2="{d.Y(z0):.1f}"/>')
    # gaskets and ring
    for key in ("gk2", "gk2b"):
        a, b = pos[key]
        ring_rect(d, TC2_BORE / 2, TC2_FLANGE / 2, a, b, "gk")
    a, b = pos["ring"]
    ring_rect(d, RING_ID / 2, RING_OD / 2, a, b, "st2")
    for key in ("gk4", "gk4b"):
        a, b = pos[key]
        ring_rect(d, RT, TC4_FLANGE / 2, a, b, "gk")
    # cone module
    z0, z1 = pos["cone"]
    zt, zct = z0 + F2_LEN, z0 + F2_LEN + CONE_H
    d.rect(-TC2_BORE / 2, TC2_BORE / 2, z0, zt, "air")
    d.poly([(-RB, zt), (RB, zt), (RT, zct), (-RT, zct)], "air")
    d.rect(-RT, RT, zct, z1, "air")
    flange2(z0)
    ring_rect(d, TC2_BORE / 2, TC2_TUBE_OD / 2, z0 + 6, zt + 1, "st")
    ring_rect(d, SCREEN_D / 2 - TW, SCREEN_D / 2, zt - COLLAR_H, zt, "st2")
    d.line(-SCREEN_D / 2, zt, SCREEN_D / 2, zt, "w2", 'style="stroke-dasharray:2 2;stroke-width:2"')
    for sgn in (1, -1):
        d.poly([(sgn * RB, zt), (sgn * RT, zct), (sgn * (RT + TW), zct), (sgn * (RB + TW), zt)], "st")
    ring_rect(d, RT, TC4_TUBE_OD / 2, z1 - F4_LEN, z1 - 6, "st")
    flange4(z1, up=False)
    ring_rect(d, RT - TW, RT, z1 - F4_LEN, z1 - F4_LEN + COLLAR_H, "st2")
    wx, wz = RB + BT_ABOVE * TAN_HALF, zt + BT_ABOVE
    t = (-N_OUT[1], N_OUT[0])
    d.poly([(wx + t[0] * 5, wz + t[1] * 5), (wx + N_OUT[0] * 10 + t[0] * 5, wz + N_OUT[1] * 10 + t[1] * 5),
            (wx + N_OUT[0] * 10 - t[0] * 5, wz + N_OUT[1] * 10 - t[1] * 5), (wx - t[0] * 5, wz - t[1] * 5)], "st2")
    for i in range(3):   # rivet marks on the collars
        for sgn in (1, -1):
            d.circle(sgn * (TC4_TUBE_OD / 2 + 1), z1 - F4_LEN + COLLAR_H / 2, 2.6, "ir")
            d.circle(sgn * (TC2_TUBE_OD / 2 + 1), zt - COLLAR_H / 2, 2.6, "ir")
    # glass (broken)
    z0, z1 = pos["glass"]
    d.rect(-RT, RT, z0, z1, "air")
    flange4(z0)
    flange4(z1, up=False)
    ring_rect(d, GLASS_ID / 2 + GLASS_WALL + 1, 80.0, z0 + 8, z0 + 14, "st2")
    ring_rect(d, GLASS_ID / 2 + GLASS_WALL + 1, 80.0, z1 - 14, z1 - 8, "st2")
    zm = (z0 + z1) / 2
    for a, b in ((z0 + 6, zm - 6), (zm + 6, z1 - 6)):
        ring_rect(d, GLASS_ID / 2, GLASS_ID / 2 + GLASS_WALL, a, b, "gl")
    for sgn in (1, -1):
        d.line(sgn * 73, z0 + 2, sgn * 73, zm - 6, "w2")
        d.line(sgn * 73, zm + 6, sgn * 73, z1 + 8, "w2")
        d.rect(sgn * 73 - 4, sgn * 73 + 4, z0 + 2, z0 + 8, "ir")
        zz = z1 - 8
        d.rect(sgn * 73 - 6, sgn * 73 + 6, zz, zz + 1.6, "st2")
        d.path([(sgn * 73 - 6, zz + 1.6), (sgn * 73 + 6, zz + 4.2), (sgn * 73 - 6, zz + 6.8)], "w2", 'style="stroke:#a14d12;stroke-width:2"')
        d.rect(sgn * 73 - 6, sgn * 73 + 6, zz + 6.8, zz + 8.4, "st2")
        d.rect(sgn * 73 - 4, sgn * 73 + 4, zz + 8.4, zz + 14, "ir")
    d.line(-110, zm - 6, 110, zm - 6, "hid")
    d.line(-110, zm + 6, 110, zm + 6, "hid")
    # hood
    z0, z1 = pos["hood"]
    zc0 = z0 + HOOD_CYL_START
    zc1 = zc0 + HOOD_CYL_L
    zh1 = zc1 + HOOD_CONE_H
    d.rect(-RT, RT, z0, zc1, "air")
    d.poly([(-HOOD_D / 2, zc1), (HOOD_D / 2, zc1), (HOOD_EXIT_D / 2, zh1), (-HOOD_EXIT_D / 2, zh1)], "air")
    d.rect(-HOOD_EXIT_D / 2, HOOD_EXIT_D / 2, zh1, z1, "air")
    flange4(z0)
    ring_rect(d, RT, TC4_TUBE_OD / 2, z0 + 6, z0 + F4_LEN, "st")
    ring_rect(d, HOOD_D / 2 - TW, HOOD_D / 2, zc0, zc1, "st")
    for sgn in (1, -1):
        d.poly([(sgn * HOOD_D / 2, zc1), (sgn * HOOD_EXIT_D / 2, zh1), (sgn * (HOOD_EXIT_D / 2 + TW), zh1 + 0.5),
                (sgn * (HOOD_D / 2 + TW), zc1 + 0.5)], "st")
    ring_rect(d, HOOD_EXIT_D / 2, HOOD_EXIT_D / 2 + TW, zh1, z1, "st")
    pc = (HOOD_D / 2, zc0 + PORT_Z)
    d.tube([(pc[0] - PORT_U[0] * 8, pc[1] - PORT_U[1] * 8), (pc[0] + PORT_U[0] * 52, pc[1] + PORT_U[1] * 52)], PORT_OD, PORT_OD - 2 * TW)

    # ---- labels, right
    LX = d.X(150)
    def lab(z, text, sub=(), tx=None):
        d.note(text_x_model, z, LX, d.Y(z) + 5 if tx is None else tx, text, rows=list(sub))
    rows = [
        ("ferrule", pos["ferrule"][1] - 3, TC2_FLANGE / 2, "elbow ferrule: tri-clamp end of the 2″ NPT adapter", ["stays on the base"]),
        ("gk2", pos["gk2"][0] + 2, TC2_FLANGE / 2, "graphite gasket, 2″ (Ø64 / Ø47.5)", []),
        ("ring", pos["ring"][0] + 1.5, RING_OD / 2, f"orifice ring Ø{mm(RING_OD)} / Ø{mm(RING_ID)}, 22 ga stainless", ["stays on the base"]),
        ("gk2b", pos["gk2b"][0] + 2, TC2_FLANGE / 2, "graphite gasket, 2″", []),
        ("cone", pos["cone"][0] + 30, TC2_FLANGE / 2, f"cone module, 24 ga 304: 60° cone Ø{mm(CONE_BOT_D)} → Ø{mm(CONE_TOP_D)}",
         [f"2″ weld ferrule + Ø47 × 15 collar + perforated disc;", f"Ø97 × 15 collar in a long 4″ ferrule; BT bulkhead",
          f"rivets: {RIVETS['cone seam']} on the seam, {RIVETS['cone to Ø47 collar']} + {RIVETS['cone to Ø97 collar']} at the collars"]),
        ("gk4", pos["gk4"][0] + 2, TC4_FLANGE / 2, "graphite gasket, 4″ (Ø119 / Ø97.3)", []),
        ("glass", pos["glass"][0] + 60, 80.0, "4″ × 12″ borosilicate sight glass (304.8 ferrule to ferrule)",
         [f"{TIE_RODS} tie rods; at each top nut: flat washer, 2 Belleville", "washers in series, flat washer (stack order est.)",
          "tighten evenly: finger-tight + 1/4 turn (stated)"]),
        ("gk4b", pos["gk4b"][0] + 2, TC4_FLANGE / 2, "graphite gasket, 4″", []),
        ("hood", pos["hood"][0] + 60, HOOD_D / 2, f"hood module: long 4″ ferrule, Ø{mm(HOOD_D)} × {mm(HOOD_CYL_L)} cylinder,",
         [f"60° cone to Ø{mm(HOOD_EXIT_D)}, Ø{mm(HOOD_EXIT_D)} × {mm(EXIT_COLLAR_L)} exit collar, 2″ port at 45°",
          f"rivets: {RIVETS['hood cylinder seam']} + {RIVETS['hood cone seam']} on the seams, {RIVETS['hood cylinder to ferrule']} + {RIVETS['hood cone to cylinder']} + {RIVETS['hood cone to exit collar']} round"]),
    ]
    # text rows placed bottom-up with a minimum gap so they never collide
    last = 1e9
    for key, z, xr, text, sub in rows:
        ty = min(d.Y(z) + 5, last - 20)
        d.note(xr, z, LX, ty, text, rows=sub)
        last = ty - 16 * len(sub)
    # ---- clamps, left
    for (k0, k1, text, sub) in (("ferrule", "cone", "2″ wing-nut tri-clamp", "Ø64 flanges; the quick release"),
                                ("cone", "glass", "4″ tri-clamp", "Ø119 flanges"), ("glass", "hood", "4″ tri-clamp", "Ø119 flanges")):
        za, zb = pos[k0][1] - 6, pos[k1][0] + 6
        xc = d.X(-TC4_FLANGE / 2 - 40)
        d.raw(f'<polyline class="w2" points="{xc + 10:.1f},{d.Y(za):.1f} {xc:.1f},{d.Y(za):.1f} {xc:.1f},{d.Y(zb):.1f} {xc + 10:.1f},{d.Y(zb):.1f}"/>')
        ym = (d.Y(za) + d.Y(zb)) / 2
        d.text(xc - 8, ym + 4, text, "b", "end")
        if sub:
            d.text(xc - 8, ym + 20, sub, "s", "end")
    d.lines(20, 60, ["Order, bottom to top. Gasket and ring thickness exaggerated;",
                     "the glass is drawn broken."], "s", dy=15)
    d.save("roaster-chamber-exploded.svg", "Fluid-bed roaster: exploded chamber stack (mm)")


def arc_pts(cx, cy, r, a0, a1, n=90):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def port_hole(u0, v0, R=HOOD_D / 2, a=PORT_OD / 2, n=60):
    """Developed outline of a 2″ tube entering the hood cylinder at PORT_DEG, centred (u0, v0) on the strip.
    Tube axis crosses the wall at the port centre; on the developed strip u = R·θ, v = height."""
    c, s_ = math.cos(math.radians(PORT_DEG)), math.sin(math.radians(PORT_DEG))
    tmax = math.asin(a / R)
    up, dn = [], []
    for i in range(n + 1):
        t = -tmax + 2 * tmax * i / n
        x, y = R * math.cos(t), R * math.sin(t)
        # point P = (x, y, z); tube axis through C = (R, 0, 0) along (c, 0, s_): |P−C|² − ((P−C)·u)² = a²
        dx = x - R
        A = 1 - s_ * s_
        B = -2 * dx * c * s_
        Cq = dx * dx + y * y - (dx * c) ** 2 - a * a
        disc = max(B * B - 4 * A * Cq, 0.0)
        z1, z2 = (-B - math.sqrt(disc)) / (2 * A), (-B + math.sqrt(disc)) / (2 * A)
        up.append((u0 + R * t, v0 + z2))
        dn.append((u0 + R * t, v0 + z1))
    return dn + list(reversed(up))


def draw_flat_patterns():
    k = PX_PER_MM
    Wmm, Hmm = 465.0, 368.0
    d = Svg(int(Wmm * k), int(Hmm * k), 0, Hmm * k, k)

    def holes(pts):
        for x, y in pts:
            d.circle(x, y, RIVET_D, "hole")

    def sector(cx, cy, R, r, name, n_out, n_in, label_rows):
        # 180° annular sector, straight edges on y = cy; seam tab under the right-hand edge
        outer = arc_pts(cx, cy, R, 0, SECTOR_DEG)
        inner = arc_pts(cx, cy, r, SECTOR_DEG, 0)
        d.poly([(cx + r, cy - SEAM_TAB), (cx + R, cy - SEAM_TAB)] + outer + inner, "cutl", 'style="fill:#f4f6f8"')
        d.line(cx + r, cy, cx + R, cy, "fold")
        slant = R - r
        nl = rivets_line(slant)
        for i in range(nl):
            rr = r + RIVET_EDGE + (slant - 2 * RIVET_EDGE) * i / (nl - 1)
            holes([(cx + rr, cy - SEAM_TAB / 2), (cx - rr, cy + SEAM_TAB / 2)])
        holes([(cx + (R - RIVET_EDGE) * math.cos(math.radians(SECTOR_DEG * (i + .5) / n_out)),
                cy + (R - RIVET_EDGE) * math.sin(math.radians(SECTOR_DEG * (i + .5) / n_out))) for i in range(n_out)])
        holes([(cx + (r + RIVET_EDGE) * math.cos(math.radians(SECTOR_DEG * (i + .5) / n_in)),
                cy + (r + RIVET_EDGE) * math.sin(math.radians(SECTOR_DEG * (i + .5) / n_in))) for i in range(n_in)])
        d.circle(cx, cy, 2.0, "ir")
        d.line(cx - R, cy, cx - r, cy, "cutl")
        px, py = d.X(cx), d.Y(cy + r * 0.55)
        d.text(px, py - 6, name, "b", "middle")
        d.lines(px, py + 14, label_rows, "s", "middle", dy=15)
        d.dim_h(cx + r, cx + R, cy, d.Y(cy - SEAM_TAB) + 22, f"slant {mm(slant)}")
        d.text(d.X(cx + R) + 4, d.Y(cy - SEAM_TAB / 2) + 4, f"{mm(SEAM_TAB)} tab", "s")

    # sectors
    cy = 228.0
    for cx, (R, r), name, nm in ((108.0, CONE_SECTOR, "CONE  (cut 1)", "cone"), (325.0, HOOD_SECTOR, "HOOD CONE  (cut 1)", "hood")):
        if nm == "cone":
            rows = [f"R {mm(R)} / r {mm(r)}, {mm(SECTOR_DEG)}° + {mm(SEAM_TAB)} tab", f"arcs {mm(math.pi * 2 * R * SECTOR_DEG / 360)} / {mm(math.pi * 2 * r * SECTOR_DEG / 360)} = π·{mm(CONE_TOP_D)} / π·{mm(CONE_BOT_D)}",
                    f"rolls to Ø{mm(CONE_TOP_D)} → Ø{mm(CONE_BOT_D)}, {mm(CONE_H)} tall"]
            sector(cx, cy, R, r, name, RIVETS["cone to Ø97 collar"], RIVETS["cone to Ø47 collar"], rows)
        else:
            rows = [f"R {mm(R)} / r {mm(r)}, {mm(SECTOR_DEG)}° + {mm(SEAM_TAB)} tab", f"arcs {mm(math.pi * 2 * R * SECTOR_DEG / 360)} / {mm(math.pi * 2 * r * SECTOR_DEG / 360)} = π·{mm(HOOD_D)} / π·{mm(HOOD_EXIT_D)}",
                    f"rolls to Ø{mm(HOOD_D)} → Ø{mm(HOOD_EXIT_D)}, {mm(HOOD_CONE_H)} tall"]
            sector(cx, cy, R, r, name, RIVETS["hood cone to cylinder"], RIVETS["hood cone to exit collar"], rows)

    # strips
    def strip(x0, y0, L, Wd, name, n_bot, n_top, edge_bot, port=False, seam_n=None):
        d.rect(x0, x0 + L, y0, y0 + Wd, "cutl")
        d.raw(f'<polygon points="{d.X(x0):.1f},{d.Y(y0):.1f} {d.X(x0 + L):.1f},{d.Y(y0):.1f} {d.X(x0 + L):.1f},{d.Y(y0 + Wd):.1f} {d.X(x0):.1f},{d.Y(y0 + Wd):.1f}" style="fill:#f4f6f8;stroke:#111;stroke-width:1.2"/>')
        lap = x0 + L - STRIP_LAP
        d.line(lap, y0, lap, y0 + Wd, "fold")
        circ = L - STRIP_LAP
        skip = (x0 + circ / 2 - 36, x0 + circ / 2 + 36) if port else None
        def row(n, y):
            for i in range(n):
                x = x0 + circ * (i + .5) / n
                if skip and skip[0] < x < skip[1]:
                    continue
                d.circle(x, y, RIVET_D, "hole")
        if n_bot:
            row(n_bot, y0 + edge_bot)
        if n_top:
            row(n_top, y0 + Wd - RIVET_EDGE)
        sn = seam_n or 1
        for i in range(sn):
            yy = y0 + Wd / 2 if sn == 1 else y0 + RIVET_EDGE + (Wd - 2 * RIVET_EDGE) * i / (sn - 1)
            d.circle(lap + STRIP_LAP / 2, yy, RIVET_D, "hole")
            d.circle(x0 + STRIP_LAP / 2, yy, RIVET_D, "hole")
        if port:
            d.poly(port_hole(x0 + circ / 2, y0 + PORT_Z), "cutl", 'style="fill:#fff"')
            d.circle(x0 + circ / 2, y0 + PORT_Z, 2.0, "ir")
        return lap

    y_h = 76.0
    strip(10, y_h, 315, 100, "", RIVETS["hood cylinder to ferrule"], RIVETS["hood cone to cylinder"], COLLAR_H / 2, port=True,
          seam_n=RIVETS["hood cylinder seam"])
    d.text(d.X(10 + 40), d.Y(y_h + 72), "HOOD CYLINDER  315 × 100  (cut 1)", "b")
    d.lines(d.X(10 + 40), d.Y(y_h + 72) + 18, [f"rolls to Ø{mm(HOOD_D)} OD, {mm(STRIP_LAP)} lap",
                                                "bottom holes 7.5 up: into the 4″ ferrule",
                                                "top holes: to the hood cone"], "s", dy=15)
    d.text(d.X(10 + 152.4), d.Y(y_h + PORT_Z) + 40, f"2″ port at {mm(PORT_DEG)}°", "s", "middle")
    d.text(d.X(10 + 152.4), d.Y(y_h + PORT_Z) + 55, f"centre {mm(PORT_Z)} up", "s", "middle")
    d.dim_h(10, 325, y_h + 100, d.Y(y_h + 100) - 14, "315")
    strip(10, 48, 315, 15, "", RIVETS["cone to Ø97 collar"], 0, COLLAR_H / 2)
    d.text(d.X(330), d.Y(48 + 7.5) + 5, "CONE-TOP COLLAR", "b")
    d.text(d.X(330), d.Y(48 + 7.5) + 21, "315 × 15, rolls to Ø97 OD", "s")
    strip(10, 20, 158, 15, "", RIVETS["cone to Ø47 collar"], 0, COLLAR_H / 2)
    d.text(d.X(173), d.Y(20 + 7.5) - 3, "CONE-BOTTOM COLLAR", "b")
    d.text(d.X(173), d.Y(20 + 7.5) + 13, "158 × 15, rolls to Ø47 OD", "s")

    # disc and ring
    for cx, cyy, D, hole, name, sub in ((368.0, 140.0, SCREEN_D, 0, f"DISC Ø{mm(SCREEN_D)}", "1/8″-hole perf. 304"),
                                        (428.0, 140.0, RING_OD, RING_ID, f"RING Ø{mm(RING_OD)} / Ø{mm(RING_ID)}", "22 ga stainless")):
        fill = "url(#perf)" if not hole else "#f4f6f8"
        d.raw(f'<circle cx="{d.X(cx):.1f}" cy="{d.Y(cyy):.1f}" r="{D / 2 * k:.1f}" fill="{fill}" stroke="#111" stroke-width="1.2"/>')
        if hole:
            d.circle(cx, cyy, hole, "hole")
        d.circle(cx, cyy, 1.5, "ir")
        d.text(d.X(cx), d.Y(cyy - RING_OD / 2) + 18, name, "b", "middle")
        d.text(d.X(cx), d.Y(cyy - RING_OD / 2) + 33, sub, "s", "middle")

    # header, legend, scale bar
    d.lines(20, 58, [f"True scale: {mm(PX_PER_MM)} px per mm ({mm(PX_PER_MM * IN)} px per inch). Print at 100 % and check the 100 mm bar.",
                     f"24 ga 304 stainless unless noted. Holes Ø{mm(RIVET_D)} for 1/8″ stainless-mandrel blind rivets, ≈ {mm(RIVET_PITCH)} pitch, {mm(RIVET_EDGE)} from the edge;",
                     "drill the collar and ferrule to match on assembly. Red dashes: seam line; the tab or lap goes under the opposite edge."], "n", dy=18)
    bx, by = d.w - 40 - 100 * k, 70
    d.raw(f'<line x1="{bx}" y1="{by}" x2="{bx + 100 * k}" y2="{by}" stroke="#000" stroke-width="2"/>')
    for i in range(11):
        hgt = 10 if i % 5 == 0 else 5
        d.raw(f'<line x1="{bx + i * 10 * k}" y1="{by}" x2="{bx + i * 10 * k}" y2="{by - hgt}" stroke="#000" stroke-width="1.5"/>')
    d.text(bx, by - 14, "0", "s", "middle")
    d.text(bx + 50 * k, by - 14, "50", "s", "middle")
    d.text(bx + 100 * k, by - 14, "100 mm", "s", "middle")
    d.raw('<defs><pattern id="perf" width="9.5" height="8.2" patternUnits="userSpaceOnUse">'
          '<rect width="9.5" height="8.2" fill="#f4f6f8"/><circle cx="4.75" cy="4.1" r="2" fill="#fff" stroke="#888" stroke-width=".6"/></pattern></defs>')
    d.save("roaster-flat-patterns.svg", "Fluid-bed roaster: sheet-metal flat patterns, true scale (3 px/mm)")


class Sch:
    """Pixel-space schematic helpers on top of Svg (y down, px)."""

    def __init__(self, w, h):
        self.d = Svg(w, h, 0, 0, 1)
        self.p = self.d.p

    def wire(self, pts, cls="w2"):
        self.p.append(f'<polyline class="{cls}" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>')

    def dot(self, x, y):
        self.p.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#222"/>')

    def term(self, x, y):
        self.p.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#fff" stroke="#222" stroke-width="1.5"/>')

    def box(self, x, y, w, h, cls="box", rows=(), first="b", size=None):
        self.p.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/>')
        n = len(rows)
        y0 = y + h / 2 - (n - 1) * 8 + 5
        for i, r in enumerate(rows):
            self.d.text(x + w / 2, y0 + i * 16, r, first if i == 0 else "s", "middle")

    def text(self, x, y, s, cls="n", anchor="start"):
        self.d.text(x, y, s, cls, anchor)

    def lines(self, x, y, rows, cls="n", anchor="start", dy=16):
        self.d.lines(x, y, rows, cls, anchor, dy)

    def fuse(self, x, y, w=50):
        self.p.append(f'<rect x="{x}" y="{y - 8}" width="{w}" height="16" rx="3" fill="#fff" stroke="#222" stroke-width="1.5"/>')
        self.p.append(f'<line x1="{x}" y1="{y}" x2="{x + w}" y2="{y}" stroke="#222" stroke-width="1.2"/>')

    def contact(self, x, y, w=50):
        """Normally-open power contact: x..x+w on a horizontal wire."""
        self.p.append(f'<line x1="{x}" y1="{y}" x2="{x + 14}" y2="{y}" stroke="#222" stroke-width="2"/>')
        self.p.append(f'<line x1="{x + 14}" y1="{y}" x2="{x + w - 10}" y2="{y - 14}" stroke="#222" stroke-width="2"/>')
        self.p.append(f'<line x1="{x + w - 14}" y1="{y}" x2="{x + w}" y2="{y}" stroke="#222" stroke-width="2"/>')
        self.term(x + 14, y); self.term(x + w - 14, y)

    def nc(self, x, y, w=50):
        """Normally-closed contact (breaks on its trip)."""
        self.p.append(f'<line x1="{x}" y1="{y}" x2="{x + 14}" y2="{y}" stroke="#7a3fb0" stroke-width="2"/>')
        self.p.append(f'<line x1="{x + 12}" y1="{y + 6}" x2="{x + w - 12}" y2="{y - 2}" stroke="#7a3fb0" stroke-width="2"/>')
        self.p.append(f'<line x1="{x + w - 14}" y1="{y - 8}" x2="{x + w - 14}" y2="{y}" stroke="#7a3fb0" stroke-width="2"/>')
        self.p.append(f'<line x1="{x + w - 14}" y1="{y}" x2="{x + w}" y2="{y}" stroke="#7a3fb0" stroke-width="2"/>')

    def mov(self, x, y, vertical=True, label=""):
        if vertical:
            self.p.append(f'<rect x="{x - 9}" y="{y - 18}" width="18" height="36" fill="#fff" stroke="#222" stroke-width="1.5"/>')
            self.p.append(f'<polyline points="{x - 14},{y + 14} {x - 6},{y + 14} {x + 8},{y - 14}" fill="none" stroke="#222" stroke-width="1.3"/>')
        else:
            self.p.append(f'<rect x="{x - 18}" y="{y - 9}" width="36" height="18" fill="#fff" stroke="#222" stroke-width="1.5"/>')
            self.p.append(f'<polyline points="{x - 14},{y + 13} {x - 14},{y + 5} {x + 14},{y - 9}" fill="none" stroke="#222" stroke-width="1.3"/>')

    def res_v(self, x, y0, y1, label=""):
        self.p.append(f'<rect x="{x - 12}" y="{y0}" width="24" height="{y1 - y0}" class="el"/>')
        n = 8
        pts = [(x + (8 if i % 2 else -8), y0 + 4 + (y1 - y0 - 8) * i / n) for i in range(n + 1)]
        self.wire(pts, "coil")

    def ground(self, x, y):
        for i, w in enumerate((22, 14, 6)):
            self.p.append(f'<line x1="{x - w / 2}" y1="{y + i * 5}" x2="{x + w / 2}" y2="{y + i * 5}" stroke="#2e8b3a" stroke-width="2"/>')

    def save(self, name, title):
        self.d.save(name, title)


def draw_mains():
    S = Sch(1420, 940)
    yL2, yL1, yC, yB, yN, yPE = 150, 320, 440, 545, 650, 760
    xT = 230
    # cord and TB1
    S.box(26, 110, 120, 680, "boxs")
    S.lines(86, 140, ["NEMA", "14-30P"], "b", "middle", 17)
    S.lines(86, 190, ["10/4 SRDT", "dryer cord", "6 ft"], "s", "middle", 15)
    S.lines(86, 420, ["no main", "switch: the", "plug is the", "disconnect"], "s", "middle", 15)
    S.lines(86, 830 - 20, [], "s")
    for y, pin, cls in ((yL2, "Y  red", "wl2"), (yL1, "X  black", "wl1"), (yN, "W  white", "wn"), (yPE, "G  green", "wpe")):
        S.wire([(146, y), (xT - 12, y)], cls)
        S.text(152, y - 7, pin, "s")
    S.box(xT - 12, 120, 34, 680, "box")
    S.text(xT + 5, 112, "TB1", "b", "middle")
    for y, t in ((yL2, "L2"), (yL1, "L1"), (yN, "N"), (yPE, "PE")):
        S.term(xT + 5, y)
        S.text(xT + 5, y + 22, t, "s", "middle")
    x0 = xT + 22
    # ---- heater: L2 row and L1 row, F1/F2, MOV1, K1, SSR1, TB2, elements
    S.wire([(x0, yL2), (310, yL2)], "wl2"); S.fuse(310, yL2); S.wire([(360, yL2), (470, yL2)], "wl2")
    S.wire([(x0, yL1), (310, yL1)], "wl1"); S.fuse(310, yL1); S.wire([(360, yL1), (470, yL1)], "wl1")
    S.lines(335, yL2 - 34, ["F2 25 A", "(KLKD025)"], "s", "middle", 14)
    S.lines(335, yL1 - 34, ["F1 25 A", "(KLKD025)"], "s", "middle", 14)
    S.dot(410, yL2); S.dot(410, yL1)
    S.wire([(410, yL2), (410, (yL2 + yL1) / 2 - 18)]); S.wire([(410, (yL2 + yL1) / 2 + 18), (410, yL1)])
    S.mov(410, (yL2 + yL1) / 2)
    S.lines(424, (yL2 + yL1) / 2 - 4, ["MOV1", "275 VAC"], "s", dy=14)
    S.contact(470, yL2, 56); S.contact(470, yL1, 56)
    S.p.append(f'<line x1="498" y1="{yL2 - 10}" x2="498" y2="{yL1 + 40}" stroke="#555" stroke-width="1.2" stroke-dasharray="5 4"/>')
    S.box(470, yL1 + 40, 56, 30, "boxp", ["K1 coil"], "s")
    S.lines(536, yL1 + 52, ["K1: White-Rodgers 90-244S1, 2-pole 30 A, 24 VAC coil", "coil is fed by the safety chain (drawing 5); opens L1 and L2"], "s", dy=15)
    S.lines(498, yL2 - 30, ["K1"], "b", "middle")
    S.wire([(526, yL2), (880, yL2)], "wl2")
    S.wire([(526, yL1), (610, yL1)], "wl1")
    S.box(610, yL1 - 30, 130, 60, "boxw", ["SSR1", "1 → 2"], "b")
    S.lines(675, yL1 - 98, ["40–50 A zero-cross SSR", "(Gefran GQ-50-60-D-1-3)", "in 3+/4−: Q1 ← GPIO 25;", "on a heatsink bonded to PE"], "s", "middle", 15)
    S.wire([(740, yL1), (880, yL1)], "wl1")
    S.text(300, yL2 + 22, "10 AWG", "t"); S.text(300, yL1 + 22, "10 AWG", "t")
    S.text(560, yL2 - 8, "10 AWG", "t")
    for y, t in ((yL2, "TB2-H2"), (yL1, "TB2-H1")):
        S.term(880, y); S.text(880, y - 12, t, "s", "middle")
    S.wire([(880, yL2), (1090, yL2)], "wl2"); S.wire([(880, yL1), (1090, yL1)], "wl1")
    S.lines(985, yL2 - 26, ["10/3 SJOOW: H1, H2, G"], "t", "middle")
    for x in (1010, 1090):
        S.dot(x, yL2) if x == 1010 else None
        S.dot(x, yL1) if x == 1010 else None
        S.wire([(x, yL2), (x, yL2 + 40)]); S.res_v(x, yL2 + 40, yL1 - 40); S.wire([(x, yL1 - 40), (x, yL1)])
    S.p.append(f'<rect x="960" y="{yL2 + 18}" width="170" height="{yL1 - yL2 - 36}" fill="none" stroke="#a14d12" stroke-dasharray="6 3"/>')
    S.lines(1145, yL2 + 40, ["heater: 2 × 1,980 W", "in parallel on 240 V", "3.96–4.71 kW, 16.5–19.6 A", "(measure R: 29.1 or 24.4 Ω each)", "ceramic block in the heater box,", "14 AWG MG to each element"], "s", dy=16)
    # ---- control (F4) and blower (F3) taps off L1
    S.dot(270, yL1)
    S.wire([(270, yL1), (270, yB)], "wl1")
    S.dot(270, yC)
    S.wire([(270, yC), (310, yC)], "wl1"); S.fuse(310, yC); S.wire([(360, yC), (1078, yC)], "wl1")
    S.lines(335, yC - 34, ["F4 2 A TD", "(FLQ002)"], "s", "middle", 14)
    S.text(400, yC - 8, "18 AWG", "t")
    S.wire([(270, yB), (310, yB)], "wl1"); S.fuse(310, yB); S.wire([(360, yB), (520, yB)], "wl1")
    S.lines(335, yB - 34, ["F3 15 A TD", "(FLQ015)"], "s", "middle", 14)
    S.text(390, yB + 22, "14 AWG", "t")
    # control loads: T1, PSU1, Inkbird
    for x, rows in ((1018, ["T1", "120 → 24 VAC", "40 VA Class 2", "→ safety chain"]),
                    (1150, ["PSU1", "HDR-15-5", "5 V 2.4 A", "→ 1N5819 → ESP32"]),
                    (1282, ["Inkbird", "ITC-100RH supply", "(its relay is in", "the safety chain)"])):
        S.dot(x + 60, yC) if x < 1282 else None
        S.wire([(x + 60, yC), (x + 60, yC + 20)], "wl1")
        S.box(x, yC + 20, 120, 74, "boxp" if x == 1018 else "boxs", rows)
        S.wire([(x + 60, yC + 94), (x + 60, yN)], "wn")
        S.dot(x + 60, yN) if x < 1282 else None
    S.wire([(1040, yC), (1342, yC)], "wl1")
    # blower: SSR2, MOV2, TB3, motor, Quencharc
    S.box(520, yB - 28, 130, 56, "boxw", ["SSR2", "1 → 2"], "b")
    S.lines(585, yB + 48, ["25 A random-turn-on SSR", "(Carlo Gavazzi RM1B23D25)", "in: Q2 ← GPIO 27 (fails to full)"], "s", "middle", 15)
    S.dot(500, yB); S.dot(670, yB)
    S.wire([(500, yB), (500, yB - 48), (567, yB - 48)]); S.mov(585, yB - 48, vertical=False); S.wire([(603, yB - 48), (670, yB - 48), (670, yB)])
    S.lines(612, yB - 64, ["MOV2 150 VAC"], "s")
    S.wire([(650, yB), (790, yB)], "wl1")
    S.term(790, yB); S.text(790, yB - 12, "TB3-M", "s", "middle")
    S.wire([(790, yB), (880, yB), (880, yB + 22)], "wl1")
    S.p.append(f'<circle cx="880" cy="{yB + 48}" r="26" fill="#fff" stroke="#222" stroke-width="1.8"/>')
    S.text(880, yB + 54, "M", "b", "middle")
    S.wire([(880, yB + 74), (880, yN)], "wn")
    S.dot(880, yB); S.dot(880, yN - 20)
    S.wire([(880, yB), (950, yB), (950, yB + 30)]); S.box(936, yB + 30, 28, 36, "box", ["RC"], "s"); S.wire([(950, yB + 66), (950, yN - 20), (880, yN - 20)])
    S.lines(820, yB + 34, ["blower", "116336-01", "120 V, 8.0 A"], "s", "end", 15)
    S.lines(972, yB + 40, ["Quencharc", "104M06QC100", "0.1 µF + 100 Ω"], "s", dy=15)
    S.lines(700, yB + 22, ["14/3 SJOOW"], "t")
    # N bus
    S.wire([(x0, yN), (1342, yN)], "wn")
    S.dot(880, yN)
    S.text(560, yN + 20, "N (white), 14 AWG on the blower return, 18 AWG on control", "s")
    # PE star
    S.wire([(x0, yPE), (1342, yPE)], "wpe")
    S.text(x0 + 10, yPE - 10, "PE bar (star): one bonding wire per item", "s")
    S.ground(x0 + 46, yPE + 22)
    S.dot(x0 + 46, yPE)
    S.wire([(x0 + 46, yPE), (x0 + 46, yPE + 22)], "wpe")
    drops = [("heater housing", "10 AWG"), ("blower frame", "14 AWG"), ("chamber + frame,", "bond every clamp joint"),
             ("SSR heatsinks", "and DIN rail"), ("T1 frame,", "PSU1 FG"), ("Inkbird case", "(if metal)"), ("low-voltage 0 V", "one 18 AWG wire")]
    for i, (a, b) in enumerate(drops):
        x = 360 + i * 150
        S.dot(x, yPE)
        S.wire([(x, yPE), (x, yPE + 26)], "wpe")
        S.lines(x, yPE + 44, [a, b], "s", "middle", 15)
    # notes
    S.lines(26, 870, ["Supply: 30 A 2-pole breaker (GFCI where code requires it), 10 AWG Cu, NEMA 14-30R. Load: L1 ≈ 28 A peak, ≈ 24 A typical (heater + blower + control); L2 16.5–19.6 A.",
                      "Inside the box: cord, TB1, fuses and the whole heater circuit 10 AWG, 90 °C (MTW/THHN or UL1015); blower 14 AWG; control 18 AWG. Ferrules on stranded wire.",
                      "MOVs are line-to-line only and there are no Y capacitors, so a GFCI breaker will not nuisance-trip on them. Class 2 (24 VAC) wiring kept apart from mains."], "s", dy=17)
    S.save("roaster-wiring-mains.svg", "Fluid-bed roaster: mains wiring (240/120 V, NEMA 14-30)")


def draw_safety_chain():
    S = Sch(1560, 850)
    yR = 200
    P = S.p

    def netC(x, y, side="down"):
        """24 VAC common (T1-C) net label."""
        P.append(f'<polygon points="{x - 7},{y} {x + 7},{y} {x},{y + 9}" fill="#7a3fb0"/>')
        S.text(x, y + 22, "T1-C", "s", "middle")

    def net(x, y, label, up=True):
        if up:
            P.append(f'<line x1="{x - 9}" y1="{y}" x2="{x + 9}" y2="{y}" stroke="#1f5fa8" stroke-width="2"/>')
            S.text(x, y - 6, label, "s", "middle")
        else:
            for i, w in enumerate((18, 11, 4)):
                P.append(f'<line x1="{x - w / 2}" y1="{y + i * 4}" x2="{x + w / 2}" y2="{y + i * 4}" stroke="#1f5fa8" stroke-width="1.6"/>')
            S.text(x + 12, y + 8, label, "s")

    def res_v(x, y0, y1, label, anchor="start", dx=10):
        P.append(f'<rect x="{x - 7}" y="{y0}" width="14" height="{y1 - y0}" fill="#fff" stroke="#222" stroke-width="1.4"/>')
        S.text(x + dx if anchor == "start" else x - dx, (y0 + y1) / 2 + 4, label, "s", anchor)

    def lamp(x, y, label, color):
        P.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{color}" stroke="#222" stroke-width="1.4"/>')
        P.append(f'<line x1="{x - 9}" y1="{y - 9}" x2="{x + 9}" y2="{y + 9}" stroke="#222"/><line x1="{x - 9}" y1="{y + 9}" x2="{x + 9}" y2="{y - 9}" stroke="#222"/>')

    def opto(x, y, name, sub):
        S.box(x - 38, y, 76, 54, "boxs", [name, "H11AA1", sub])

    # header notes
    S.lines(20, 58, ["24 VAC Class 2, 18 AWG. Every contact is in series with the K1 coil: any one opening drops K1, which opens both heater legs.",
                     "U2, U3, U4 are H11AA1 optos, each fed through 3.3 kΩ ½ W; their outputs go to the ESP32 (outputs pulled up to 3V3).",
                     "K2 closes last (on ARM), so PS1 and the other contacts only ever break the sealed coil current, never make the pull-in."], "s", dy=16)
    # T1
    S.box(20, yR - 30, 86, 90, "boxp", ["T1", "24 VAC", "40 VA"])
    S.text(110, yR - 6, "R", "s")
    S.wire([(106, yR), (300, yR)], "wac")
    S.wire([(63, yR + 60), (63, yR + 78)], "wac"); netC(63, yR + 78)
    S.text(20, yR + 175, "T1 primary: L1 via F4", "s"); S.text(20, yR + 190, "and N (drawing 4)", "s")
    # POWER lamp and U2 (upstream of everything)
    S.dot(140, yR); S.wire([(140, yR), (140, yR + 50)], "wac"); lamp(140, yR + 63, "", "#9fdc8a"); S.wire([(140, yR + 76), (140, yR + 96)], "wac"); netC(140, yR + 96)
    S.lines(140, yR + 136, ["green", "POWER"], "s", "middle", 14)
    S.dot(220, yR); S.wire([(220, yR), (220, yR + 20)], "wac"); res_v(220, yR + 20, yR + 58, "3.3 k", "end", 11); S.wire([(220, yR + 58), (220, yR + 72)], "wac")
    opto(220, yR + 72, "U2", "zero cross")
    S.wire([(258, yR + 99), (276, yR + 99), (276, yR + 112)], "wac"); netC(276, yR + 112)
    # chain items
    items = [
        ("nc", "S1 E-stop", ["NC, latching", "mushroom"]),
        ("nc", "TS1 limit stat", ["120 °C NC, manual", "reset, on the pipe", "(Honeywell 2455RM)"]),
        ("fuse", "TCO1 fuse", ["thermal fuse", "240 °C, one-shot"]),
        ("nc", "Inkbird relay", ["ITC-100RH MAIN", "relay, ON/OFF mode,", "SV 330 °C, own K", "probe; opens on", "over-temp or on", "loss of its power"]),
        ("nc", "LS1 microswitch", ["closed only with", "the chamber seated"]),
        ("no", "PS1 airflow", ["Dwyer ADPS-04-2-N", "closes on ΔP across", "the orifice, set", "≈ 15–17 SCFM"]),
    ]
    x = 290
    for kind, name, sub in items:
        if kind == "fuse":
            S.fuse(x, yR, 56)
            P.append(f'<rect x="{x}" y="{yR - 8}" width="56" height="16" rx="3" fill="#f1e8f8" stroke="#7a3fb0" stroke-width="1.5"/>')
            S.wire([(x, yR), (x + 56, yR)], "wac")
        elif kind == "nc":
            S.nc(x, yR, 56)
        else:
            S.contact(x, yR, 56)
        S.text(x + 28, yR - 22, name, "b", "middle")
        S.lines(x + 28, yR + 28, sub, "s", "middle", 15)
        S.wire([(x + 56, yR), (x + 130, yR)], "wac")
        x += 130
    # PERMIT tap -> U3
    xp = x - 40
    S.dot(xp, yR)
    S.wire([(xp, yR), (xp, yR + 110)], "wac"); res_v(xp, yR + 110, yR + 148, "3.3 k", "end", 11); S.wire([(xp, yR + 148), (xp, yR + 160)], "wac")
    opto(xp, yR + 160, "U3", "PERMIT tap")
    S.wire([(xp - 38, yR + 187), (xp - 56, yR + 187), (xp - 56, yR + 200)], "wac"); netC(xp - 56, yR + 200)
    # K2 contact, then K1 coil
    xk2 = x
    S.contact(xk2, yR, 56)
    S.text(xk2 + 28, yR - 40, "K2 enable", "b", "middle")
    S.text(xk2 + 28, yR - 22, "G5LE COM→NO", "s", "middle")
    xk1 = xk2 + 150
    S.wire([(xk2 + 56, yR), (xk1, yR), (xk1, yR + 40)], "wac")
    S.box(xk1 - 22, yR + 40, 44, 60, "boxp", ["K1", "coil"])
    S.text(xk1, yR - 40, "K1 contactor", "b", "middle")
    S.text(xk1, yR - 22, "90-244S1 coil", "s", "middle")
    S.wire([(xk1, yR + 100), (xk1, yR + 132)], "wac"); S.dot(xk1, yR + 120); netC(xk1, yR + 132)
    # U4 + amber lamp across the K1 coil
    xu4, xl = xk1 + 100, xk1 + 200
    S.dot(xk1, yR + 20)
    S.wire([(xk1, yR + 20), (xl, yR + 20), (xl, yR + 50)], "wac"); lamp(xl, yR + 63, "", "#ffc65c"); S.wire([(xl, yR + 76), (xl, yR + 96)], "wac"); netC(xl, yR + 96)
    S.lines(xl, yR + 136, ["amber", "HEAT ARMED"], "s", "middle", 14)
    S.dot(xu4, yR + 20)
    S.wire([(xu4, yR + 20), (xu4, yR + 34)], "wac"); res_v(xu4, yR + 34, yR + 70, "3.3 k", "end", 11); S.wire([(xu4, yR + 70), (xu4, yR + 80)], "wac")
    opto(xu4, yR + 80, "U4", "K1 sense")
    S.wire([(xu4 - 38, yR + 120), (xk1, yR + 120)], "wac")
    # K2 coil, flyback, Q3, 74HC123
    xc = xk2 + 28
    P.append(f'<line x1="{xc}" y1="{yR - 6}" x2="{xc}" y2="{yR + 118}" stroke="#555" stroke-width="1.2" stroke-dasharray="5 4"/>')
    S.box(xc - 20, yR + 118, 40, 46, "box", ["K2", "5 V"], "s")
    S.wire([(xc, yR + 118), (xc, yR + 104), (xc + 34, yR + 104)], "wlv"); net(xc + 34, yR + 104, "+5 V")
    P.append(f'<polygon points="{xc + 34},{yR + 152} {xc + 26},{yR + 136} {xc + 42},{yR + 136}" fill="#fff" stroke="#222"/>'
             f'<line x1="{xc + 26}" y1="{yR + 133}" x2="{xc + 42}" y2="{yR + 133}" stroke="#222" stroke-width="1.6"/>')
    S.wire([(xc + 34, yR + 112), (xc + 34, yR + 133)], "wlv"); S.wire([(xc + 34, yR + 152), (xc + 34, yR + 176), (xc, yR + 176)], "wlv")
    S.text(xc + 48, yR + 148, "1N4148", "s")
    S.dot(xc, yR + 176)
    S.wire([(xc, yR + 164), (xc, yR + 196)], "wlv")
    P.append(f'<circle cx="{xc}" cy="{yR + 214}" r="17" fill="#fff" stroke="#222" stroke-width="1.5"/>')
    S.text(xc, yR + 219, "Q3", "s", "middle")
    S.wire([(xc, yR + 231), (xc, yR + 246)], "wlv"); net(xc, yR + 246, "GND", up=False)
    S.wire([(xc + 17, yR + 214), (xc + 40, yR + 214)], "wlv")
    P.append(f'<rect x="{xc + 40}" y="{yR + 207}" width="34" height="14" fill="#fff" stroke="#222" stroke-width="1.4"/>')
    S.text(xc + 57, yR + 202, "1 k", "s", "middle")
    xh = xc + 110
    S.wire([(xc + 74, yR + 214), (xh, yR + 214), (xh, yR + 262)], "wlv")
    S.box(xh - 62, yR + 262, 124, 56, "boxg", ["74HC123", "one-shot ≈ 0.45 s", "1Q out, 1B in"])
    # ESP32
    ey = 610
    S.box(150, ey, 1390, 200, "boxg")
    S.text(170, ey + 56, "ESP32 DevKit (WROOM-32), lean build: no OLED, pots, LOCAL switch, buzzer or third thermocouple", "b")
    for xpin, pin, src, note, anchor in (
            (220, "GPIO 34", (220, yR + 126), ["HIGH pulse at each zero crossing", "10 kΩ to 3V3, no cap (input-only pin)"], "start"),
            (xp, "GPIO 35", (xp, yR + 214), ["LOW = chain closed through PS1", "10 kΩ to 3V3 + 1 µF (input-only pin)"], "end2"),
            (xh, "GPIO 26", (xh, yR + 318), ["software-toggled pulse train;", "K2 drops ≈ 0.45 s after it stops"], "end"),
            (xu4, "GPIO 33", (xu4, yR + 134), ["LOW = K1 coil energized", "10 kΩ to 3V3 + 1 µF"], "start")):
        S.wire([src, (xpin, ey)], "wlv")
        S.text(xpin, ey - 6 + 22, pin, "b", "middle")
        dx = 8 if anchor == "start" else -8
        S.lines(xpin + dx, ey - (110 if anchor == "end2" else 52), note, "s", "start" if anchor == "start" else "end", 15)
    rows = [("GPIO 4", "CS, MAX31856 inlet / ET (10 kΩ pull-up)"), ("GPIO 5", "CS, MAX31856 BT (strapping pin, pull-up)"),
            ("GPIO 18 / 19 / 23", "SPI SCK / MISO (10 kΩ pull-up) / MOSI"),
            ("GPIO 25", "Q1 → SSR1 heater; pull-down, off when floating"), ("GPIO 27", "Q2 → SSR2 blower; pull-up, full when floating"),
            ("GPIO 32", "FAULT LED via 330 Ω"), ("GPIO 16 / 17", "UART2 RX / TX ↔ FTDI Friend (Artisan, TC4)"),
            ("5V / GND", "HDR-15-5 via 1N5819; 0 V bonded to PE once")]
    for i, (pin, what) in enumerate(rows):
        c, r = divmod(i, 4)
        px, py = 170 + c * 700, ey + 100 + r * 22
        S.text(px, py, pin, "b")
        S.text(px + 150, py, what, "n")
    S.save("roaster-safety-chain.svg", "Fluid-bed roaster: 24 VAC heater-enable chain and ESP32 sense lines")


def main():
    print(f"cone: Ø{CONE_TOP_D} → Ø{CONE_BOT_D}, {CONE_H:.2f} tall, {CONE_VOL_ML:.0f} mL; sector R {CONE_SECTOR[0]:.2f} / r {CONE_SECTOR[1]:.2f}, {SECTOR_DEG:.1f}°")
    print(f"hood cone: Ø{HOOD_D} → Ø{HOOD_EXIT_D}, {HOOD_CONE_H:.2f} tall; sector R {HOOD_SECTOR[0]:.2f} / r {HOOD_SECTOR[1]:.2f}")
    print(f"throat {Z_THROAT:.1f} above the floor, overall {Z_TOP:.0f} ({Z_TOP / IN:.1f} in); fountain room {FOUNTAIN:.0f}")
    print(f"last coil to ET tip {ET_PATH:.0f} mm (want >= {ET_MIN_PATH:.0f})")
    for name, (g, (r0, r1)) in BED.items():
        print(f"  {name}: green {g} mm, roasted {r0}-{r1} mm above the throat")
    draw_section()
    for fn in ("draw_exploded", "draw_flat_patterns", "draw_mains", "draw_safety_chain"):
        if fn in globals():
            globals()[fn]()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
