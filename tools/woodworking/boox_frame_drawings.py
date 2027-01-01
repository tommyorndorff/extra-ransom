#!/usr/bin/env python3
"""Cherry frame and stand for a Boox Note Air 3 C, landscape, leaning back on two feet.

Usage: python3 tools/woodworking/boox_frame_drawings.py
Writes public/static/electronics/boox-frame-{front,section,back,parts}.svg and prints the
page's numbers. Inches; the tablet's millimetres are converted once, below.
Axes, in the frame's own plane: u = left to right seen from the FRONT, v = up from the frame's
bottom edge, w = back from its front face. On the counter: y = back from the feet's tips, z = up.
Tags: (stated) by Onyx, (derived), (chosen), (est.) until the real tablet is measured.
"""
import math
import os
from modern_craftsman_drawings import Drawing, frac as _frac

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                   "public", "static", "electronics")
MM = 1 / 25.4

# ---- the tablet, landscape, wide bezel down: USB-C on the bottom edge, power button on the left ----
TAB_W, TAB_H, TAB_T = 226 * MM, 193 * MM, 5.8 * MM      # (stated)
TAB_LB = 430 / 453.6                                    # (stated)
ACT_W, ACT_H = 210.0 * MM, 157.5 * MM                   # (derived) 2480 x 1860 at 300 ppi
BEZ_BOTTOM = 27.5 * MM                                  # (est.) MEASURE: glass edge to lit screen
BEZ_LEFT = 8.0 * MM                                     # (est.) MEASURE
BEZ_ERR = 2.0 * MM                                      # how wrong either one may be
BEZ_TOP = TAB_H - ACT_H - BEZ_BOTTOM                    # 8 mm
BEZ_RIGHT = TAB_W - ACT_W - BEZ_LEFT
USB_OFF = 0.0                   # (est.) MEASURE: port centre, right of the tablet's centre
BTN_UP = 0.875                  # (est.) MEASURE: button centre above the tablet's bottom edge
BTN_L, BTN_ERR = 0.5, 0.25      # (est.) button length; error the bored hole forgives
BATT_KEEP = 0.5                 # (est.) pads stay out of the middle half of the back, each way

# ---- right-angle USB-C plug, cord leaving straight back (est.: measure the one you buy) ----
PLUG_W, PLUG_DROP = 12.5 * MM, 10 * MM      # across; below the tablet's edge
PLUG_HALF_T = 3.25 * MM                     # body in front of the port's centre
PLUG_BACK = 20 * MM                         # body behind the port's centre
CORD_D = 4 * MM

# ---- frame (chosen) ----
FACE_W, FACE_T = 1.75, 1.0625               # every member, one profile
SIGHT_W, SIGHT_H = 8.5, 6.4375
LIP_T = 0.25
RAB_W = 0.25                                # first rabbet: holds the tablet
STEP_W, STEP_D = 0.25, 0.25                 # second rabbet, at the back: seats the panel
FELT = 1 * MM                               # adhesive felt on lip, side walls and ledges
POCKET_V = 0.4375                           # floor of the pocket routed in the bottom rail
BLOCK_L, BLOCK_H = 1.5, 0.3125              # ledge blocks; the height sets the tablet's height
BLOCK_U = 3.0                               # block centres in from each side of the frame
CH_W, CH_V, CH_LIP = 0.75, 0.3125, 0.1875   # plug channel: width, floor, wood left at the front
ROUTER_R = 0.25                             # pocket corners, 1/2" bit
BORE_D, BORE_U, BORE_V, BORE_DEEP = 1.25, 1.1875, 1.6875, 0.75      # finger hole, from the back
SPL_T, SPL_DIAG, SPL_W = 0.125, 1.125, (0.3125, 0.75)   # two splines a corner: thickness, depth, centres
# ---- back panel (chosen) ----
PLY, PLAY = 0.25, 1 / 32
NOTCH_W, NOTCH_H = 0.75, 0.4375             # cord notch in the panel's bottom edge
VENT_D, VENT_V, VENT_U = 0.5, (2.75, 7.875), [3.5 + i for i in range(6)]
PAD, PAD_T = 1.0, 0.375                     # soft foam corner pads, free thickness
PAD_U, PAD_V = 2.5625, (1.625, 7.8125)      # pad centres (mirrored)
TB_L, TB_W, TB_T, TB_IN = 1.25, 0.375, 0.25, 0.25       # turn button; pivot in from its end
TB_U, TB_V = 0.875, (3.5, 7.25)
# ---- feet (chosen) ----
LEAN = 15.0
FOOT_L, FOOT_T, FOOT_END = 8.5, 1.0625, 0.5
FOOT_U = 0.625                              # foot and screw centre, in from each side
SEAT_Y, SEAT_Z = 2.5, 0.625                 # frame's bottom front corner behind the tips; wood under its back corner
SH_F, SH_B = 0.375, 0.75                    # notch shoulders, up the frame's front and back
SCREW_L, SCREW_D, CBORE, CBORE_D = 1.5, 0.164, 0.25, 0.375      # brass #8; counterbore depth, diameter
BEVEL = 0.25                                # panel's bottom corners, to clear the pocket's round ones
# ---- stock and loads ----
BOARD_W, BOARD_L = 6.0, 30.0                # one 5/4 cherry board
KERF, TRIM = 0.125, 0.25
CHERRY, BIRCH = 35 / 1728, 42 / 1728        # (est.) lb per cubic inch
PUSH_LB = 1.0
LIP_MIN = 0.10

OUT_W, OUT_H = SIGHT_W + 2 * FACE_W, SIGHT_H + 2 * FACE_W
WALL = FACE_W - RAB_W                       # outside edge to the tablet's rabbet
STEP = WALL - STEP_W                        # outside edge to the panel's rabbet
CU = OUT_W / 2
PORT_U = CU + USB_OFF
W_GLASS = LIP_T + FELT
W_BACK = W_GLASS + TAB_T
W_PANEL = FACE_T - STEP_D
GAP = W_PANEL - W_BACK
W_PORT = W_GLASS + TAB_T / 2
TAB_V = POCKET_V + BLOCK_H + FELT           # tablet's bottom edge
TAB_U = CU - TAB_W / 2
ACT_V, ACT_U = TAB_V + BEZ_BOTTOM, TAB_U + BEZ_LEFT
PLAY_U = (OUT_W - 2 * WALL - 2 * FELT - TAB_W) / 2     # each side, after the side felt
PW, PH = OUT_W - 2 * STEP - 2 * PLAY, OUT_H - STEP - POCKET_V - 2 * PLAY
P_U, P_V = STEP + PLAY, POCKET_V + PLAY
EAR_W, EAR_H = STEP_W, STEP - POCKET_V      # cut off the panel's bottom corners
SPL_SUM = SPL_DIAG * math.sqrt(2)           # the spline slot's floor is the line u + v = this
SI, CO = math.sin(math.radians(LEAN)), math.cos(math.radians(LEAN))
Z0 = SEAT_Z + FACE_T * SI                   # height of the frame's bottom front corner


def frac(v):
    s = _frac(v)
    w = int(math.floor(round(v * 16) / 16))
    return f"{w} {s[len(str(w)):]}" if w and not s[len(str(w)):].startswith("″") else s


def stand(v, w):
    """Frame (v, w) -> counter (y, z)."""
    return SEAT_Y + v * SI + w * CO, Z0 + v * CO - w * SI


def foot():
    """(y, z) outline of a foot."""
    return [(0, 0), (0, FOOT_END), stand(SH_F, 0), stand(0, 0), stand(0, FACE_T),
            stand(SH_B, FACE_T), (FOOT_L, FOOT_END), (FOOT_L, 0)]


def area_cg(p):
    a = cx = cy = 0
    for (x0, y0), (x1, y1) in zip(p, p[1:] + p[:1]):
        c = x0 * y1 - x1 * y0
        a += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
    return abs(a / 2), cx / (3 * a), cy / (3 * a)


def masses():
    """[(name, lb, y, z)]. Frame bodies are boxes, added and subtracted."""
    def box(u0, u1, v0, v1, w0, w1):
        return (u1 - u0) * (v1 - v0) * (w1 - w0), (v0 + v1) / 2, (w0 + w1) / 2
    fr = [(1, box(0, OUT_W, 0, OUT_H, 0, FACE_T)),
          (-1, box(FACE_W, OUT_W - FACE_W, FACE_W, OUT_H - FACE_W, 0, LIP_T)),
          (-1, box(WALL, OUT_W - WALL, WALL, OUT_H - WALL, LIP_T, W_PANEL)),
          (-1, box(STEP, OUT_W - STEP, STEP, OUT_H - STEP, W_PANEL, FACE_T)),
          (-1, box(WALL, OUT_W - WALL, POCKET_V, WALL, LIP_T, W_PANEL)),
          (-1, box(WALL, OUT_W - WALL, POCKET_V, STEP, W_PANEL, FACE_T)),
          (1, box(0, 2 * BLOCK_L, POCKET_V, POCKET_V + BLOCK_H, LIP_T, W_PANEL))]
    vol = sum(s * b[0] for s, b in fr)
    out = [("frame", vol * CHERRY, *stand(*(sum(s * b[0] * b[i] for s, b in fr) / vol for i in (1, 2)))),
           ("tablet", TAB_LB, *stand(TAB_V + TAB_H / 2, W_GLASS + TAB_T / 2)),
           ("back panel", PW * PH * PLY * BIRCH, *stand(P_V + PH / 2, W_PANEL + PLY / 2))]
    a, y, z = area_cg(foot())
    return out + [("two feet", 2 * a * FOOT_T * CHERRY, y, z)]


def tipping():
    m = masses()
    lb = sum(r[1] for r in m)
    y, z = (sum(r[1] * r[i] for r in m) / lb for i in (2, 3))
    top_f, top_b = stand(OUT_H, 0), stand(OUT_H, FACE_T)
    return dict(lb=lb, y=y, z=z, fwd_deg=math.degrees(math.atan(y / z)),
                back_deg=math.degrees(math.atan((FOOT_L - y) / z)),
                fwd_lb=lb * y / top_b[1], back_lb=lb * (FOOT_L - y) / top_f[1], top=max(top_f[1], top_b[1]))


def check():
    def need(ok, msg):
        if not ok:
            raise SystemExit("CHECK FAILED: " + msg)
    # the tablet in its rabbet
    need(0.005 <= PLAY_U <= 0.04, "side clearance after the felt is wrong")
    top_gap = OUT_H - WALL - TAB_V - TAB_H
    need(top_gap >= 0.04, "no clearance over the tablet")
    need(BEZ_RIGHT > 0 and BEZ_TOP > 0, "bezels do not add up")
    # lip contact: fixed by the body, not the bezel; worst case is ledges re-cut to even up a bezel 2 mm off
    side, top, bottom = (TAB_W - SIGHT_W) / 2, TAB_V + TAB_H - (OUT_H - FACE_W), FACE_W - TAB_V
    need(side - PLAY_U >= LIP_MIN, "side lip holds too little")
    need(top - BEZ_ERR >= LIP_MIN, "top lip holds too little")
    need(bottom - BEZ_ERR >= LIP_MIN, "bottom lip holds too little")
    # the sight opening against the lit screen
    rev = dict(left=ACT_U - FACE_W, right=OUT_W - FACE_W - ACT_U - ACT_W,
               bottom=ACT_V - FACE_W, top=OUT_H - FACE_W - ACT_V - ACT_H)
    for k, r in rev.items():
        need(r - BEZ_ERR - (PLAY_U if k in ("left", "right") else 0) >= 0.01, f"lip covers the screen: {k}")
    # depth
    need(GAP >= 0.25, "swelling gap under 1/4 in")
    need(PAD_T > GAP, "pads do not reach the tablet")
    for v in PAD_V:
        need(abs(v - TAB_V - TAB_H / 2) - PAD / 2 >= BATT_KEEP * TAB_H / 2, "pad presses on the battery")
        need(TAB_V <= v - PAD / 2 and v + PAD / 2 <= TAB_V + TAB_H, "pad misses the tablet")
    need(CU - PAD_U - PAD / 2 >= BATT_KEEP * TAB_W / 2, "pad presses on the battery")
    # plug, channel, ledges
    need(TAB_V - PLUG_DROP - CH_V >= 0.06, "plug hits the channel floor")
    need(W_PORT - PLUG_HALF_T - CH_LIP >= 0.06, "plug hits the lip")
    need((CH_W - PLUG_W) / 2 >= 0.1, "channel too narrow for the plug")
    need(CH_V >= 0.25, "too little wood under the channel")
    need(CH_LIP >= 0.1875, "too little lip in front of the channel")
    usb_room = CU - BLOCK_U - BLOCK_L / 2 - CH_W / 2 - 0.125
    need(abs(USB_OFF) <= usb_room, "channel runs into a ledge block")
    need(BLOCK_U - BLOCK_L / 2 >= WALL + ROUTER_R, "block sits in the pocket's round corner")
    need(POCKET_V + ROUTER_R <= TAB_V, "tablet's corner hits the pocket's round corner")
    need(P_V + NOTCH_H - TAB_V >= 0.1 and NOTCH_W >= PLUG_W + 0.2, "plug hits the back panel")
    need(NOTCH_W >= CORD_D + 0.25, "cord does not fit the notch")
    need(BEVEL >= ROUTER_R - PLAY, "back panel's corner hits the pocket's round corner")
    # power button, reached from behind
    dv = TAB_V + BTN_UP - BORE_V
    chord = math.sqrt((BORE_D / 2) ** 2 - (WALL - BORE_U) ** 2)
    need(chord - abs(dv) >= BTN_L / 2 + BTN_ERR, "finger hole misses the button")
    finger = TAB_U - (BORE_U - BORE_D / 2)
    need(finger >= 0.75, "no room for a fingertip beside the tablet")
    need(FACE_T - BORE_DEEP >= LIP_T + 0.05, "finger hole breaks into the lip")
    need(FACE_T - BORE_DEEP <= W_PORT - 0.06, "finger hole stops short of the button")
    need(BORE_U - BORE_D / 2 >= 0.5, "finger hole too near the outside edge")
    need(math.hypot(PAD_U - PAD / 2 - BORE_U, 0) > BORE_D / 2 + 0.1, "pad sits in the finger hole")
    # splines: the slot's floor is a line across the corner
    need(SPL_SUM <= WALL + POCKET_V - 0.2, "spline breaks into the pocket")
    need(SPL_SUM <= 2 * STEP - 0.2, "spline breaks into the panel's rabbet")
    need((BORE_U + BORE_V) / math.sqrt(2) - BORE_D / 2 - SPL_DIAG >= 0.2, "spline breaks into the finger hole")
    need(SPL_W[0] - SPL_T / 2 >= 0.1875 and SPL_W[1] + SPL_T / 2 <= FACE_T - 0.1875, "spline too near a face")
    # back panel and turn buttons
    need(TB_U + TB_L - TB_IN - P_U >= 0.25, "turn button barely catches the panel")
    need(TB_U + TB_W / 2 <= STEP - 0.05, "turned button still blocks the panel")
    for v in TB_V:
        need(abs(v - BORE_V) - (TB_L - TB_IN) >= BORE_D / 2 + 0.05, "turn button hangs over the finger hole")
    for u in VENT_U:
        need(abs(u - PAD_U) > PAD / 2 + VENT_D / 2 or min(abs(a - b) for a in VENT_V for b in PAD_V) > 0.8,
             "vent under a pad")
    # feet
    need(FOOT_U + FOOT_T / 2 <= P_U - 0.05, "foot blocks the back panel")
    need(CU - abs(USB_OFF) - CH_W / 2 - FOOT_U - FOOT_T / 2 >= 1, "foot crowds the cord")
    need(stand(CH_V, FACE_T)[1] >= 0.75, "no room for the cord to bend over the counter")
    under = (SEAT_Z + (FACE_T / 2) * SI) / CO
    bite = SCREW_L - (under - CBORE)
    need(under - CBORE >= 0.4 and 0.75 <= bite <= 1.1, "foot screw the wrong length")
    need(SPL_W[0] + SPL_T / 2 + 0.05 <= FACE_T / 2 - SCREW_D / 2 and
         SPL_W[1] - SPL_T / 2 - 0.05 >= FACE_T / 2 + SCREW_D / 2, "foot screw hits a spline")
    need(math.hypot(BORE_U - FOOT_U, BORE_V - bite) >= BORE_D / 2 + 0.2, "foot screw reaches the finger hole")
    need(TAB_U - FOOT_U >= 0.75, "screw too near the tablet")
    t = tipping()
    need(t["fwd_lb"] >= PUSH_LB and t["back_lb"] >= PUSH_LB, f"tips under a {PUSH_LB} lb push {t}")
    need(min(t["fwd_deg"], t["back_deg"]) >= 20, "tips too easily")
    # the board: rail + stile end to end, twice, and a strip for the feet and small parts
    strip, foot_h = FACE_W + 0.125, max(z for _, z in foot())
    foot_strip = foot_h + 0.125
    run = OUT_W + OUT_H + KERF + 2 * TRIM
    frun = 2 * FOOT_L + 2 * BLOCK_L + 4 * KERF + 2 * TRIM
    need(2 * strip + foot_strip + 3 * KERF <= BOARD_W, "parts wider than the board")
    need(max(run, frun) <= BOARD_L, "parts longer than the board")

    I = lambda v: f"{v:.3f} in ({v / MM:.1f} mm)"
    print(f"outside {frac(OUT_W)} x {frac(OUT_H)} x {frac(FACE_T)}; sight {frac(SIGHT_W)} x {frac(SIGHT_H)}; tablet rabbet {frac(OUT_W - 2 * WALL)} wide")
    print(f"lip contact: sides {I(side)}, top {I(top)}, bottom {I(bottom)}; worst case sides {I(side - PLAY_U)}, top {I(top - BEZ_ERR)}")
    print("bezel showing round the lit screen: " + ", ".join(f"{k} {I(r)}" for k, r in rev.items()))
    print(f"bezel {BEZ_ERR / MM:.0f} mm off: narrowest margin {I(min(rev['left'], rev['right']) - BEZ_ERR - PLAY_U)} at a side, {I(min(rev['top'], rev['bottom']) - BEZ_ERR)} top or bottom; no lit screen covered")
    print(f"play: side {PLAY_U:.3f} each way after felt, top {top_gap:.3f}; tablet's bottom edge {TAB_V:.3f} above the frame's")
    print(f"depth: lip {LIP_T}, felt {FELT:.3f}, tablet {TAB_T:.3f}, gap {GAP:.3f}, panel {PLY}")
    print(f"plug clearances: below {TAB_V - PLUG_DROP - CH_V:.3f}, in front {W_PORT - PLUG_HALF_T - CH_LIP:.3f}, sides {(CH_W - PLUG_W) / 2:.3f}; wood under the channel {CH_V}; plug stands {W_PORT + PLUG_BACK - FACE_T:.3f} out of the back; port may be {usb_room:.2f} off centre")
    print(f"finger hole {frac(BORE_D)}, {frac(BORE_DEEP)} deep, centre {frac(BORE_U)} in and {frac(BORE_V)} up; {finger:.2f} beside the tablet; forgives the button being {chord - abs(dv) - BTN_L / 2:.2f} off")
    print(f"vent area {len(VENT_U) * len(VENT_V) * math.pi * VENT_D ** 2 / 4:.1f} sq in")
    for n, lb, y, z in masses():
        print(f"  {n}: {lb:.2f} lb at y {y:.2f}, z {z:.2f}")
    print(f"total {t['lb']:.2f} lb, centre of gravity {t['y']:.2f} behind the tips, {t['z']:.2f} up; stands {t['top']:.2f} tall, {FOOT_L} deep")
    print(f"tips at {t['fwd_deg']:.0f} deg forward, {t['back_deg']:.0f} deg back; push at the top edge to tip it: {t['fwd_lb']:.2f} lb forward, {t['back_lb']:.2f} lb back")
    print(f"foot screw: {under:.2f} of foot on its line, counterbore {CBORE}, bites {bite:.2f}")
    print("cut list (qty, part, T x W x L, stock):")
    for row in cuts():
        print("  " + " | ".join(str(c) for c in row))
    net = (sum(2 * x * FACE_W for x in (OUT_W, OUT_H)) + 2 * FOOT_L * foot_h) * 1.25 / 144
    print(f"board: 5/4 x {BOARD_W:g} x {BOARD_L:g} = {1.25 * BOARD_W * BOARD_L / 144:.2f} bf bought, {net:.2f} bf net; uses {2 * strip + foot_strip + 3 * KERF:.2f} wide, {max(run, frun):.2f} long")
    print("checks passed")


def cuts():
    f = frac
    return [
        (2, "rails (top, bottom)", f"{f(FACE_T)} x {f(FACE_W)} x {f(OUT_W)} long point", "cherry"),
        (2, "stiles (sides)", f"{f(FACE_T)} x {f(FACE_W)} x {f(OUT_H)} long point", "cherry"),
        (2, "feet", f"{f(FOOT_T)} x {f(max(z for _, z in foot()))} x {f(FOOT_L)}", "cherry"),
        (2, "ledge blocks", f"{f(BLOCK_H)} x {f(W_PANEL - LIP_T)} x {f(BLOCK_L)}", "cherry offcut"),
        (4, "turn buttons", f"{f(TB_T)} x {f(TB_W)} x {f(TB_L)}", "cherry offcut"),
        (8, "splines", f"{f(SPL_T)} x {f(SPL_DIAG)} x {f(2 * SPL_DIAG)} triangle, cut oversize", "walnut or cherry"),
        (1, "back panel", f"{f(PLY)} x {f(PW)} x {f(PH)}, two corners notched {f(EAR_W)} x {f(EAR_H)} then bevelled {f(BEVEL)}", "1/4 in plywood"),
    ]


# ---- drawings ----
CSS = """<style>.ply{fill:#f4e7cb;stroke:#4a3320;stroke-width:1.2}.tab{fill:#4b5563;stroke:#1f2937;stroke-width:1.2}
.scr{fill:#eef0ec;stroke:#1f2937;stroke-width:.8}.felt{fill:#3f7f5f;stroke:none}.foam{fill:#b9c6d6;stroke:#5a6671;stroke-width:1}
.plug{fill:#9aa6b2;stroke:#2f3b46;stroke-width:1.1}.cord{fill:none;stroke:#2f3b46;stroke-linecap:round}.void{fill:#fff;stroke:#4a3320;stroke-width:1.2}
.far{fill:#f7ecd9;stroke:#a08a70;stroke-width:1}.edge{stroke:#4a3320;stroke-width:1.1}.spl{fill:#6b4426;stroke:#3a2414;stroke-width:.8}
.brass{fill:#d8b04a;stroke:#6b5214;stroke-width:1}.cut{stroke:#b0452b;stroke-width:1;stroke-dasharray:9 3 2 3;fill:none}</style>"""


def circ(d, x, y, dia, cls):
    d.add(f'<circle class="{cls}" cx="{d.x(x):.1f}" cy="{d.y(y):.1f}" r="{dia / 2 * d.s:.1f}"/>')


def save(d, name, title):
    d.save(os.path.join(OUT, f"boox-frame-{name}.svg"), title, CSS)


def miters(d):
    a, b = FACE_W, OUT_W - FACE_W
    for x0, y0, x1, y1 in ((0, 0, a, a), (OUT_W, 0, b, a), (0, OUT_H, a, OUT_H - a), (OUT_W, OUT_H, b, OUT_H - a)):
        d.line(x0, y0, x1, y1, "edge")


def front():
    s = 44
    d = Drawing(860, 680, 150, 110, s=s)
    V = lambda v: OUT_H - v
    R = lambda u0, v0, u1, v1, c: d.rect(u0, V(v1), u1, V(v0), c)
    d.text(430, 26, "Front, seen square to the face", "h")
    R(0, 0, OUT_W, OUT_H, "wood")
    R(FACE_W, FACE_W, OUT_W - FACE_W, OUT_H - FACE_W, "tab")
    R(ACT_U, ACT_V, ACT_U + ACT_W, ACT_V + ACT_H, "scr")
    miters(d)
    R(TAB_U, TAB_V, TAB_U + TAB_W, TAB_V + TAB_H, "hid")
    R(PORT_U - CH_W / 2, CH_V, PORT_U + CH_W / 2, TAB_V, "hid")
    for u in (BLOCK_U, OUT_W - BLOCK_U):
        R(u - BLOCK_L / 2, POCKET_V, u + BLOCK_L / 2, POCKET_V + BLOCK_H, "hid")
    circ(d, BORE_U, V(BORE_V), BORE_D, "hid")
    # feet, projected square to the face
    pv = lambda y, z: (y - SEAT_Y) * SI + (z - Z0) * CO
    for u in (FOOT_U, OUT_W - FOOT_U):
        R(u - FOOT_T / 2, pv(0, 0), u + FOOT_T / 2, SH_F, "leg")
        d.line(u - FOOT_T / 2, V(pv(0, FOOT_END)), u + FOOT_T / 2, V(pv(0, FOOT_END)), "edge")
    cx = d.x(CU)
    d.text(cx, d.y(V(6.6)), f"lit screen {ACT_W:.2f}″ × {ACT_H:.2f}″ (210 × 157.5 mm)", "t")
    d.text(cx, d.y(V(6.2)), f"sight opening {frac(SIGHT_W)} × {frac(SIGHT_H)}", "t")
    d.text(cx, d.y(V(5.6)), "dark band: the bezel left showing, about ⅛″ all round", "n")
    d.text(cx, d.y(V(5.2)), f"dashed: tablet {TAB_W:.2f}″ × {TAB_H:.2f}″ (226 × 193 mm), its two ledge", "n")
    d.text(cx, d.y(V(4.85)), "blocks, the plug channel and the finger hole, all behind the wood", "n")
    d.dim_h(0, OUT_W, 58, f"{frac(OUT_W)} overall", d.y(0))
    d.dim_h(FACE_W, OUT_W - FACE_W, 88, f"{frac(SIGHT_W)} sight", d.y(FACE_W))
    d.dim_v(0, OUT_H, 62, f"{frac(OUT_H)} overall", d.x(0))
    d.dim_v(FACE_W, OUT_H - FACE_W, 102, f"{frac(SIGHT_H)} sight", d.x(FACE_W))
    x = d.x(OUT_W)
    d.dim_v_text(0, FACE_W, x + 22, frac(FACE_W), x)
    d.dim_v_text(V(FACE_W), V(0), x + 22, frac(FACE_W), x)
    yb = d.y(V(pv(0, 0))) + 26
    d.dim_h(FOOT_U, OUT_W - FOOT_U, yb, f"{frac(OUT_W - 2 * FOOT_U)} between foot centres", d.y(V(pv(0, 0))), below=True)
    d.leader(d.x(PORT_U), d.y(V(CH_V)), d.x(PORT_U + .6), d.y(V(-.55)), "plug channel (est. centred)")
    d.leader(d.x(BLOCK_U), d.y(V(POCKET_V)), d.x(BLOCK_U - .9), d.y(V(-.95)), "ledge block, one each side")
    d.leader(d.x(BORE_U - .3), d.y(V(BORE_V - .2)), d.x(-.35), d.y(V(1.1)), "finger hole", "end")
    d.leader(d.x(OUT_W - FOOT_U), d.y(V(-.3)), x + 22, d.y(V(-.3)), "foot")
    save(d, "front", "Front of the cherry tablet frame on its two feet")


def rail_sections(P, plug=False, block=False, top=True):
    """Centre section pieces; P(points in (v, w), class) draws one."""
    box = lambda v0, v1, w0, w1, c: P([(v0, w0), (v1, w0), (v1, w1), (v0, w1)], c)
    fl, lip = (CH_V, CH_LIP) if plug else (POCKET_V, LIP_T)
    pts = [(0, 0), (FACE_W, 0), (FACE_W, LIP_T)]
    if plug:
        pts += [(TAB_V, LIP_T), (TAB_V, CH_LIP)]
    P(pts + [(fl, lip), (fl, FACE_T), (0, FACE_T)], "wood")
    if top:
        H = OUT_H
        P([(H, 0), (H - FACE_W, 0), (H - FACE_W, LIP_T), (H - WALL, LIP_T), (H - WALL, W_PANEL),
           (H - STEP, W_PANEL), (H - STEP, FACE_T), (H, FACE_T)], "wood")
    if block:
        box(POCKET_V, POCKET_V + BLOCK_H, LIP_T, W_PANEL, "face")
        box(POCKET_V + BLOCK_H, TAB_V, LIP_T, W_PANEL, "felt")
    t = TAB_V + TAB_H
    vt = t if top else 2.35
    box(TAB_V, vt, W_GLASS, W_BACK, "tab")
    box(TAB_V + .06, FACE_W - .06, LIP_T, W_GLASS, "felt")
    if top:
        box(OUT_H - FACE_W + .04, t, LIP_T, W_GLASS, "felt")
    pb = P_V + NOTCH_H if plug else P_V
    box(pb, P_V + PH if top else 2.35, W_PANEL, FACE_T, "ply")
    if plug:
        box(TAB_V - PLUG_DROP, TAB_V, W_PORT - PLUG_HALF_T, W_PORT + PLUG_BACK, "plug")
        box(TAB_V, TAB_V + .24, W_PORT - .05, W_PORT + .05, "plug")


def section():
    s = 52
    d = Drawing(1120, 790, 60, 700, s=s)
    Z = lambda z: -z
    d.text(280, 40, "Section through the centre", "h")

    def P(pts, c):
        d.poly([(y, Z(z)) for y, z in (stand(*p) for p in pts)], c)
    F = foot()
    d.poly([(y, Z(z)) for y, z in F], "leg")
    rail_sections(P, plug=True)
    # cord
    v = TAB_V - PLUG_DROP / 2
    a, b = stand(v, W_PORT + PLUG_BACK), stand(v, W_PORT + PLUG_BACK + .3)
    d.add(f'<path class="cord" stroke-width="{CORD_D * s:.1f}" d="M{d.x(a[0]):.1f},{d.y(Z(a[1])):.1f} '
          f'L{d.x(b[0]):.1f},{d.y(Z(b[1])):.1f} C{d.x(b[0] + .7):.1f},{d.y(Z(b[1] - .2)):.1f} '
          f'{d.x(b[0] + .6):.1f},{d.y(Z(.1)):.1f} {d.x(b[0] + 1.6):.1f},{d.y(Z(.1)):.1f} L{d.x(FOOT_L + .8):.1f},{d.y(Z(.1)):.1f}"/>')
    d.line(-1, 0, FOOT_L + 1.2, 0, "floor")
    t = tipping()
    gx, gy = d.x(t["y"]), d.y(Z(t["z"]))
    d.add(f'<line class="cut" x1="{gx:.1f}" y1="{gy:.1f}" x2="{gx:.1f}" y2="{d.y(0):.1f}"/>')
    d.add(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="6" fill="#fff" stroke="#b0452b" stroke-width="2"/>')
    # lean
    y0, z0 = stand(OUT_H, 0)
    f0 = stand(0, 0)
    d.line(f0[0], Z(f0[1]), f0[0], Z(f0[1] + 6.3), "hid")
    d.text(d.x(f0[0] - .1), d.y(Z(f0[1] + 6.5)), f"{LEAN:g}° lean", "t")
    d.leader(gx, gy, d.x(5.9), d.y(Z(t["z"] + .2)), "centre of gravity")
    for (vv, w, yy, zz, lab) in ((8.9, FACE_T, 6.9, 10.2, "top rail"), (7.3, FACE_T, 6.9, 8.9, "¼″ plywood back"),
                                 (6.4, W_BACK + GAP / 2, 6.9, 7.9, "air gap"), (5.9, W_BACK - .1, 6.9, 7.1, "tablet")):
        p = stand(vv, w)
        d.leader(d.x(p[0]), d.y(Z(p[1])), d.x(yy), d.y(Z(zz)), lab)
    d.leader(d.x(6.3), d.y(Z(.1)), d.x(6.8), d.y(Z(2.0)), "cord")
    d.text(d.x(1.1), d.y(Z(.25)) + 4, "foot, beyond", "n")
    d.dim_v(Z(t["top"]), 0, d.x(-.5), f"{t['top']:.1f}″ tall", d.x(0))
    d.dim_h(0, FOOT_L, d.y(0) + 60, f"{frac(FOOT_L)} foot", d.y(0) + 3, below=True)
    d.dim_h(0, t["y"], d.y(0) + 24, f"{t['y']:.1f}″", d.y(0) + 3, below=True)
    d.dim_h(t["y"], FOOT_L, d.y(0) + 24, f"{FOOT_L - t['y']:.1f}″", d.y(0) + 3, below=True)

    # details, frame stood upright, front face at the left
    def detail(ox, oy, title, **kw):
        q = Drawing(d.w, d.h, ox, oy, s=118)
        q.p = d.p
        rail_sections(lambda pts, c: q.poly([(w, -v) for v, w in pts], c), top=False, **kw)
        q.text(ox + 62, oy - 2.35 * 118 - 24, title, "h")
        for w0, w1 in ((W_GLASS - .05, W_BACK + .05), (W_PANEL - .05, FACE_T + .05)):
            q.add(f'<line class="cut" x1="{q.x(w0):.1f}" y1="{q.y(-2.35):.1f}" x2="{q.x(w1):.1f}" y2="{q.y(-2.35):.1f}"/>')
        return q
    q = detail(660, 341, "A: bottom rail at the plug", plug=True)
    L = lambda w, v, px, py, t, a="start": q.leader(q.x(w), q.y(-v), px, py, t, a)
    rx = 660 + 1.3 * 118 + 34
    L(W_PANEL + .12, 1.9, rx, 86, "plywood back, notched for the plug")
    L(W_BACK + GAP / 2, 1.6, rx, 116, f"{GAP:.2f}″ air gap")
    L(W_BACK - .05, 1.3, rx, 146, "tablet: glass faces left")
    L(W_PORT + PLUG_BACK - .1, TAB_V - .1, rx, 261, f"right-angle plug, {PLUG_DROP / MM:.0f} mm below the edge (est.)")
    L(W_PANEL, CH_V, rx, 291, f"channel {frac(CH_W)} wide, floor {frac(CH_V)} up")
    q.dim_v_text(-FACE_W, 0, 636, frac(FACE_W), 658, side="left")
    q.dim_h(0, FACE_T, 341 + 22, frac(FACE_T), 344, below=True)
    q = detail(660, 720, "B: bottom rail at a ledge block", block=True)
    L = lambda w, v, px, py, t, a="start": q.leader(q.x(w), q.y(-v), px, py, t, a)
    L(W_GLASS - .02, 1.55, rx, 490, "1 mm felt between lip and glass")
    L(W_PANEL - .1, TAB_V - .02, rx, 580, "felt on the block")
    L(W_PANEL - .1, POCKET_V + .15, rx, 610, f"ledge block {frac(BLOCK_H)} tall: carries the tablet,")
    q.text(rx + 3, 629, "and its back end stops the panel", "n", "start")
    L(.8, POCKET_V, rx, 665, f"pocket floor {frac(POCKET_V)} up")
    q.dim_v_text(-FACE_W, 0, 636, frac(FACE_W), 658, side="left")
    q.dim_h(0, LIP_T, 744, "", 723)
    q.text(q.x(LIP_T / 2), 762, f"{frac(LIP_T)} lip", "t")
    q.dim_h(W_PANEL, FACE_T, 744, "", 723)
    q.text(q.x(W_PANEL + PLY / 2) + 4, 762, f"{frac(STEP_D)} panel", "t")
    save(d, "section", "Side section of the tablet frame, with two enlarged details of the bottom rail")


def panel_pts():
    u0, u1, v0, v1 = P_U, P_U + PW, P_V, P_V + PH
    n0, n1 = PORT_U - NOTCH_W / 2, PORT_U + NOTCH_W / 2
    c = BEVEL
    pts = [(u0, v1), (u0, v0 + EAR_H), (u0 + EAR_W, v0 + EAR_H), (u0 + EAR_W, v0 + c), (u0 + EAR_W + c, v0),
           (n0, v0), (n0, v0 + NOTCH_H), (n1, v0 + NOTCH_H), (n1, v0), (u1 - EAR_W - c, v0), (u1 - EAR_W, v0 + c),
           (u1 - EAR_W, v0 + EAR_H), (u1, v0 + EAR_H), (u1, v1)]
    return pts


def back():
    s = 44
    d = Drawing(960, 600, 190, 96, s=s)
    U = lambda u: OUT_W - u         # seen from behind
    V = lambda v: OUT_H - v
    R = lambda u0, v0, u1, v1, c: d.rect(min(U(u0), U(u1)), V(v1), max(U(u0), U(u1)), V(v0), c)
    d.text(455, 26, "Back, seen square to the panel (feet left off)", "h")
    R(0, 0, OUT_W, OUT_H, "wood")
    miters(d)
    R(STEP, STEP, OUT_W - STEP, OUT_H - STEP, "void")
    R(WALL, POCKET_V, OUT_W - WALL, STEP + .02, "void")
    R(PORT_U - CH_W / 2, CH_V, PORT_U + CH_W / 2, POCKET_V + .02, "void")
    d.poly([(U(u), V(v)) for u, v in panel_pts()], "ply")
    circ(d, U(BORE_U), V(BORE_V), BORE_D, "void")
    # what shows in the finger hole: the tablet's back
    r, e = BORE_D / 2, TAB_U
    h = math.sqrt(r * r - (e - BORE_U) ** 2)
    d.add(f'<path class="tab" d="M{d.x(U(e)):.1f},{d.y(V(BORE_V + h)):.1f} A{r * s:.1f},{r * s:.1f} 0 0 0 '
          f'{d.x(U(e)):.1f},{d.y(V(BORE_V - h)):.1f} Z"/>')
    R(TAB_U, TAB_V, TAB_U + TAB_W, TAB_V + TAB_H, "hid")
    for u in VENT_U:
        for v in VENT_V:
            circ(d, U(u), V(v), VENT_D, "tab")
    for u in (PAD_U, OUT_W - PAD_U):
        for v in PAD_V:
            R(u - PAD / 2, v - PAD / 2, u + PAD / 2, v + PAD / 2, "hid")
    for side in (0, 1):
        m = (lambda u: OUT_W - u) if side else (lambda u: u)
        for v in TB_V:
            R(m(TB_U - TB_IN), v - TB_W / 2, m(TB_U + TB_L - TB_IN), v + TB_W / 2, "pull")
            circ(d, U(m(TB_U)), V(v), .2, "brass")
        R(m(FOOT_U - FOOT_T / 2), 0, m(FOOT_U + FOOT_T / 2), SH_B, "hid")
    # plug end and cord
    vp = TAB_V - PLUG_DROP / 2
    R(PORT_U - PLUG_W / 2, TAB_V - PLUG_DROP, PORT_U + PLUG_W / 2, TAB_V, "plug")
    d.add(f'<path class="cord" stroke-width="{CORD_D * s:.1f}" d="M{d.x(U(PORT_U)):.1f},{d.y(V(vp)):.1f} v46"/>')
    d.dim_h(0, OUT_W, 62, f"{frac(OUT_W)} overall", d.y(0))
    d.dim_h(U(P_U + PW), U(P_U), d.y(V(6.3)), f"panel {frac(PW)} wide", None)
    d.dim_v(V(P_V + PH), V(P_V), d.x(U(4.0)), f"panel {frac(PH)} tall", None, left=True)
    lx, rx = d.x(0) - 24, d.x(OUT_W) + 24
    yb = d.y(OUT_H)
    d.leader(d.x(U(BORE_U)) + 12, d.y(V(BORE_V)), rx, d.y(V(1.9)), "finger hole: reach in and")
    d.text(rx + 3, d.y(V(1.9)) + 20, "press the power button", "n", "start")
    d.text(rx + 3, d.y(V(1.9)) + 36, "toward the tablet", "n", "start")
    d.leader(d.x(U(TB_U - TB_IN + .1)), d.y(V(TB_V[0])), rx, d.y(V(TB_V[0])), "turn button, 4")
    d.leader(d.x(U(OUT_W - FOOT_U)) - 10, d.y(V(.4)), lx, d.y(V(.4)), "foot covers this", "end")
    d.leader(d.x(U(OUT_W - PAD_U + .5)), d.y(V(PAD_V[1])), lx, d.y(V(PAD_V[1] + .4)), "foam pad inside, 4", "end")
    d.leader(d.x(U(OUT_W - P_U - .25)), d.y(V(1.1)), lx, d.y(V(1.5)), "corner notched", "end")
    d.leader(d.x(U(VENT_U[-1])), d.y(V(VENT_V[0])), lx, d.y(V(2.6)), f"{len(VENT_U) * 2} vents, {frac(VENT_D)}", "end")
    d.leader(d.x(U(PORT_U)) + 4, yb + 24, d.x(U(PORT_U)) + 50, yb + 30, "cord and right-angle plug")
    save(d, "back", "Back of the tablet frame: plywood panel, turn buttons, vents, finger hole and cord")


def parts():
    d = Drawing(1160, 1180, 0, 0, s=1)
    d.text(580, 26, "Parts", "h")

    def sub(ox, oy, s):
        q = Drawing(d.w, d.h, ox, oy, s=s)
        q.p = d.p
        return q

    # rail profiles, twice full size (96 px = 1 in)
    d.text(40, 58, "Rail profiles, 2:1 at 96 px per inch. Front face down, inside edge to the right.", "t", "start")
    for ox, name, pocket in ((120, "All four members", False), (680, "Bottom rail, through the pocket", True)):
        q = sub(ox, 110 + FACE_T * 192, 192)
        if pocket:
            p = [(0, 0), (FACE_W, 0), (FACE_W, -LIP_T), (POCKET_V, -LIP_T), (POCKET_V, -FACE_T), (0, -FACE_T)]
        else:
            p = [(0, 0), (FACE_W, 0), (FACE_W, -LIP_T), (WALL, -LIP_T), (WALL, -W_PANEL), (STEP, -W_PANEL), (STEP, -FACE_T), (0, -FACE_T)]
        q.poly(p, "wood")
        yb, yt = q.y(0), q.y(-FACE_T)
        q.text(q.x(FACE_W / 2), yb + 62, name, "h")
        q.dim_h(0, FACE_W, yb + 24, frac(FACE_W), yb + 3, below=True)
        q.dim_v(-FACE_T, 0, ox - 26, frac(FACE_T), ox - 3)
        q.dim_v_text(-LIP_T, 0, q.x(FACE_W) + 20, f"{frac(LIP_T)} lip", q.x(FACE_W) + 3)
        if pocket:
            q.dim_h(0, POCKET_V, yt - 18, frac(POCKET_V), yt - 3)
            q.dim_h(POCKET_V, FACE_W, q.y(-.62), f"{frac(FACE_W - POCKET_V)} pocket", q.y(-LIP_T))
            q.line(CH_V, -FACE_T, CH_V, -CH_LIP, "hid"); q.line(CH_V, -CH_LIP, TAB_V, -CH_LIP, "hid"); q.line(TAB_V, -CH_LIP, TAB_V, -LIP_T, "hid")
            q.leader(q.x(TAB_V - .1), q.y(-CH_LIP), q.x(FACE_W) + 20, q.y(-.85), "dashed: plug channel,")
            q.text(q.x(FACE_W) + 23, q.y(-.85) + 20, f"floor {frac(CH_V)}, {frac(CH_LIP)}", "n", "start")
            q.text(q.x(FACE_W) + 23, q.y(-.85) + 36, "of lip left", "n", "start")
        else:
            q.dim_h(0, STEP, yt - 18, frac(STEP), yt - 3)
            q.dim_h(STEP, FACE_W, yt - 18, frac(FACE_W - STEP), None)
            q.line(FACE_W, -FACE_T - .09, FACE_W, -LIP_T, "ext")
            q.dim_v_text(-FACE_T, -W_PANEL, q.x(FACE_W) + 20, f"{frac(STEP_D)} deep: back panel", q.x(STEP) + 4)
            q.dim_v_text(-W_PANEL, -LIP_T, q.x(FACE_W) + 20, f"{frac(W_PANEL - LIP_T)}: tablet and gap", q.x(WALL) + 4)
            for w in SPL_W:
                q.rect(0, -w - SPL_T / 2, .6, -w + SPL_T / 2, "hid")
            q.text(q.x(.64), q.y(-SPL_W[0]) + 4, f"splines, {frac(SPL_W[0])} and {frac(SPL_W[1])}", "n", "start")
            q.text(q.x(.64), q.y(-SPL_W[0]) + 19, "from the front (corners)", "n", "start")

    # bottom rail from the back
    q = sub(120, 470, 44)
    V = lambda v: FACE_W - v
    d.text(120, 418, "Bottom rail from the back, after the frame is glued: pocket, channel and ledge blocks", "t", "start")
    q.poly([(0, V(0)), (OUT_W, V(0)), (OUT_W - FACE_W, V(FACE_W)), (FACE_W, V(FACE_W))], "wood")
    q.rect(WALL, V(WALL), OUT_W - WALL, V(POCKET_V), "face")
    q.line(WALL, V(FACE_W), WALL, V(WALL), "hid"); q.line(OUT_W - WALL, V(FACE_W), OUT_W - WALL, V(WALL), "hid")
    q.rect(OUT_W - PORT_U - CH_W / 2, V(TAB_V), OUT_W - PORT_U + CH_W / 2, V(CH_V), "shelf")
    for u in (BLOCK_U, OUT_W - BLOCK_U):
        q.rect(u - BLOCK_L / 2, V(POCKET_V + BLOCK_H), u + BLOCK_L / 2, V(POCKET_V), "leg")
    y1 = q.y(FACE_W)
    q.dim_h(0, WALL, y1 + 24, frac(WALL), y1 + 3, below=True)
    q.dim_h(WALL, OUT_W - WALL, y1 + 24, f"{frac(OUT_W - 2 * WALL)} pocket, corners left round", y1 + 3, below=True)
    q.dim_h(0, OUT_W, y1 + 56, f"{frac(OUT_W)} long point to long point", y1 + 3, below=True)
    q.dim_h(0, BLOCK_U, 454, f"{frac(BLOCK_U)} to block", q.y(V(POCKET_V + BLOCK_H)))
    q.dim_h(BLOCK_U, CU, 454, f"{frac(CU - BLOCK_U)} to channel (est.)", q.y(V(TAB_V)))
    x1 = q.x(OUT_W) + 40
    q.leader(q.x(OUT_W - BLOCK_U + .5), q.y(V(POCKET_V + .2)), x1, 478, f"ledge block {frac(BLOCK_H)} × {frac(W_PANEL - LIP_T)} × {frac(BLOCK_L)}, make 2")
    q.leader(q.x(OUT_W - PORT_U + .3), q.y(V(TAB_V - .1)), x1, 504, f"plug channel {frac(CH_W)} wide")
    q.text(x1 + 3, 560, f"Top rail: same, no pocket. Stiles: {frac(OUT_H)} long point to", "n", "start")
    q.text(x1 + 3, 577, "long point. Finger hole in the left stile (from the front),", "n", "start")
    q.text(x1 + 3, 594, "on the right when you work from the back.", "n", "start")

    # foot
    q = sub(120, 830, 62)
    F = foot()
    hmax = max(z for _, z in F)
    d.text(120, 700, f"Foot, {frac(FOOT_T)} thick, make 2. Front at the left.", "t", "start")
    q.poly([(y, -z) for y, z in F], "leg")
    a, b = stand(0, FACE_T / 2), (SEAT_Y + FACE_T / 2 * CO - (SEAT_Z + FACE_T / 2 * SI) * SI / CO, 0)
    q.line(a[0], -a[1], b[0], 0, "cut")
    q.dim_h(0, FOOT_L, 830 + 76, frac(FOOT_L), 833, below=True)
    q.dim_h(0, SEAT_Y, 830 + 46, frac(SEAT_Y), 833, below=True)
    q.dim_h(0, b[0], 830 + 18, "", 833)
    q.text(q.x(b[0]) + 8, 830 + 22, f"screw hole {b[0]:.2f}″ back; counterbore {frac(CBORE_D)} wide, {frac(CBORE)} deep", "n", "start")
    q.dim_v(-FOOT_END, 0, 94, frac(FOOT_END), 117)
    q.dim_v(-FOOT_END, 0, q.x(FOOT_L) + 24, frac(FOOT_END), q.x(FOOT_L) + 3, left=False)
    sb, sf, c0, c1 = stand(SH_B, FACE_T), stand(SH_F, 0), stand(0, 0), stand(0, FACE_T)
    q.dim_v_text(-sb[1], 0, q.x(9.35), frac(hmax), None)
    q.line(sb[0], -sb[1], 9.45, -sb[1], "ext")
    q.leader(q.x(c1[0] + .05), q.y(-c1[1] + .02), q.x(4.3), q.y(-.3), f"{frac(SEAT_Z)} of wood under this corner")
    q.text(q.x((c0[0] + c1[0]) / 2 + .1), q.y(-1.05), f"{frac(FACE_T)}", "t")
    q.text(q.x((c0[0] + c1[0]) / 2 + .3), q.y(-1.75), f"notch square to the frame, tipped {LEAN:g}°", "n")
    q.leader(q.x(sf[0] - .03), q.y(-sf[1] + .15), q.x(1.55), q.y(-1.55), f"{frac(SH_F)} shoulder", "end")
    q.leader(q.x(sb[0]), q.y(-sb[1] + .1), q.x(4.6), q.y(-1.47), f"{frac(SH_B)} shoulder")

    # back panel, seen from the back
    q = sub(770, 700, 34)
    d.text(770, 665, "Back panel, ¼″ plywood, from the back", "t", "start")
    U = lambda u: P_U + PW - u
    T = lambda v: P_V + PH - v
    q.poly([(U(u), T(v)) for u, v in panel_pts()], "ply")
    r, e = BORE_D / 2, P_U
    h = math.sqrt(r * r - (e - BORE_U) ** 2)
    q.add(f'<path class="void" d="M{q.x(U(e)):.1f},{q.y(T(BORE_V + h)):.1f} A{r * q.s:.1f},{r * q.s:.1f} 0 0 0 {q.x(U(e)):.1f},{q.y(T(BORE_V - h)):.1f}"/>')
    q.add(f'<line x1="{q.x(U(e)):.1f}" y1="{q.y(T(BORE_V + h)) + 1:.1f}" x2="{q.x(U(e)):.1f}" y2="{q.y(T(BORE_V - h)) - 1:.1f}" stroke="#fff" stroke-width="3"/>')
    for u in VENT_U:
        for v in VENT_V:
            circ(q, U(u), T(v), VENT_D, "void")
    yb = q.y(PH)
    q.dim_h(0, PW, yb + 50, frac(PW), yb + 3, below=True)
    q.leader(q.x(EAR_W / 2), q.y(PH - EAR_H / 2), q.x(.6), yb + 20, f"{frac(EAR_W)} × {frac(EAR_H)} notch, 2")
    q.leader(q.x(EAR_W + BEVEL / 2), q.y(PH - BEVEL / 2), q.x(1.2), q.y(PH - 1.05), f"{frac(BEVEL)} bevel, 2")
    q.dim_v(0, PH, 770 - 16, frac(PH), 767)
    q.dim_h_small(U(PORT_U + NOTCH_W / 2), U(PORT_U - NOTCH_W / 2), yb + 20, f"{frac(NOTCH_W)} × {frac(NOTCH_H)} cord notch", yb + 2)
    q.dim_h(U(VENT_U[1]), U(VENT_U[0]), q.y(T(VENT_V[1])) + 36, "1″", q.y(T(VENT_V[1])) + 10, below=True)
    q.text(q.x(PW / 2), q.y(PH / 2), f"{len(VENT_U) * 2} vents, {frac(VENT_D)}", "n")
    q.leader(q.x(U(BORE_U + BORE_D / 2 - .1)), q.y(T(BORE_V + .1)), q.x(7.9), q.y(T(2.1)), "bored with the stile", "end")

    # small parts, full size
    d.text(120, 965, "Small parts, full size at 96 px per inch", "t", "start")
    q = sub(120, 1010, 96)
    q.poly([(0, 0), (2 * SPL_DIAG, 0), (SPL_DIAG, SPL_DIAG)], "spl")
    q.dim_h(0, 2 * SPL_DIAG, 1003, frac(2 * SPL_DIAG), None)
    q.text(q.x(SPL_DIAG), 1146, f"spline: {frac(SPL_T)} thick, {frac(2 * SPL_DIAG)} × {frac(SPL_DIAG)}", "n")
    q.text(q.x(SPL_DIAG), 1162, "before trimming flush, make 8", "n")
    q = sub(440, 1040, 96)
    q.add(f'<rect class="pull" x="{q.x(0)}" y="{q.y(0)}" width="{TB_L * 96}" height="{TB_W * 96}" rx="18"/>')
    circ(q, TB_IN, TB_W / 2, .2, "brass")
    q.dim_h(0, TB_L, 1026, frac(TB_L), 1037)
    q.dim_h(0, TB_IN, 1096, "", 1079)
    q.text(q.x(TB_IN) + 8, 1100, f"{frac(TB_IN)} to the screw", "n", "start")
    q.dim_v_text(0, TB_W, q.x(TB_L) + 18, frac(TB_W), q.x(TB_L) + 3)
    q.text(q.x(TB_L / 2), 1146, f"turn button: {frac(TB_T)} thick,", "n")
    q.text(q.x(TB_L / 2), 1162, "#6 × ¾″ brass round head, make 4", "n")
    save(d, "parts", "Parts of the tablet frame with dimensions")


if __name__ == "__main__":
    check()
    os.makedirs(OUT, exist_ok=True)
    front(); section(); back(); parts()
