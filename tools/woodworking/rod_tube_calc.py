#!/usr/bin/env python3
"""Coopered fly-rod tube: geometry, cut list, magnets, SVG numbers.

Usage: python3 rod_tube_calc.py   -> prints tables (add --json to also write rod_tube_params.json)
Inches and degrees throughout. Edit the constants and re-run.
"""
import json
import math
import os
import sys

from rod_tube_magnets import pull_mm

HERE = os.path.dirname(os.path.abspath(__file__))
t = math.tan
r = math.radians

# ---------------- design inputs ----------------
ID = 2.000          # inscribed (flat-to-flat) inside diameter: the smallest clear round (design)
N = 8               # staves (design)
T = 5 / 16          # finished wall (design); staves are ripped from ~0.35 leaves, outside planed after glue-up
T_CUT = 0.350       # leaf thickness as resawn from 3/4 stock (est.: (0.75 - 0.05 kerf) / 2)
CLEAR = 31.0        # clear inside length, felt to felt (design: takes a 30" section in its sock)
FELT = 1 / 16       # adhesive felt on the base plug and the lid spigot faces
PLUG = 0.75         # base plug depth (glued, axial grain)
SPIGOT = 0.75       # lid spigot depth
SPIGOT_CLR = 0.030  # lid spigot is ID - this across flats (1/64 per side, covers seasonal swelling)
TRIM = 0.75         # trimmed off each end after glue-up
WELT_T = 5 / 16     # welt (band) wall
WELT_L = 0.75       # welt length along the tube
LID_T = 0.75        # lid disc thickness
BLANK_EXTRA = 1 / 16  # square-edged blank is this much wider than the as-cut outer face
KERF = 0.125        # table-saw kerf
BAND_KERF = 0.05    # band-saw kerf (est.)
MAG_D, MAG_T = 0.375, 0.125   # N42 disc
MAG_PAIRS = 2
MAG_GAP = 0.020     # face-to-face gap: tube magnets recessed ~0.010, finish/wax, wrap (design)
DERATE = 0.75       # real magnets vs ideal model (est.)
DENSITY = {"cherry": 35, "hard maple": 44, "white oak": 47}   # lb/ft^3 at ~12% MC (est., typical published)

# rough rod-bundle model for the minimum clear round (est.; measure your own rod)
GRIP_D = 1.20       # full-wells grip at the swell / reel seat hood, est.
SECTION_D = 0.45    # other sections incl. ferrule/guides as they lie, est.
SOCK = 0.06         # added per item for the sock sleeves (two cloth layers), est.
N_SMALL = 3         # other sections lying beside the grip (4-piece)


def geom(n, idia, wall):
    th = math.pi / n
    a_in, a_out = idia / 2, idia / 2 + wall
    return {
        "N": n,
        "tilt_deg": 180 / n,
        "stave_angle_deg": 360 / n,
        "w_in": 2 * a_in * t(th),
        "w_out": 2 * a_out * t(th),
        "bevel_face": wall / math.cos(th),
        "ID_flats": idia,
        "ID_corners": idia / math.cos(th),
        "corner_gain_per_side": (idia / math.cos(th) - idia) / 2,
        "OD_flats": 2 * a_out,
        "OD_corners": 2 * a_out / math.cos(th),
        "area_ratio_vs_inscribed_circle": n * t(th) / math.pi,
        "wall_at_joint_if_outside_rounded": a_out - a_in / math.cos(th),
        "section_area": n * t(th) * (a_out ** 2 - a_in ** 2),
        "test_ring_gap_per_0p1deg": 2 * n * r(0.1) * wall,
    }


def bundle_min_round(big, small, k):
    """Smallest circle holding one circle of dia `big` and k circles of dia `small` in the crescent."""
    rb, rs = big / 2, small / 2
    R = rb + rs
    while True:
        R += 0.001
        # small centres on the circle of radius R-rs; big centre at (-(R-rb), 0)
        ro = R - rs
        cb = R - rb
        # angle phi (from +x) where a small touches the big: |ro e^{i phi} - (-cb)| = rb + rs
        c = ((rb + rs) ** 2 - ro ** 2 - cb ** 2) / (2 * ro * cb)
        if c <= -1:
            continue
        phimax = math.pi - math.acos(max(-1, min(1, c)))  # allowed |phi| <= phimax
        dphi = 2 * math.asin(min(1, rs / ro))
        if (k - 1) * dphi / 2 <= phimax:
            return 2 * R


def frac16(v):
    n = round(v * 16)
    w, f = divmod(n, 16)
    if f == 0:
        return f'{w}"'
    g = math.gcd(f, 16)
    return (f"{w} " if w else "") + f'{f // g}/{16 // g}"'


def main():
    G = geom(N, ID, T)
    Gc = geom(N, ID, T_CUT)
    th = math.pi / N
    body = CLEAR + 2 * FELT + PLUG + SPIGOT
    stave_len = body + 2 * TRIM
    closed = body + LID_T
    welt_in_apothem = ID / 2 + T
    welt_out_apothem = welt_in_apothem + WELT_T
    welt_w_in = 2 * welt_in_apothem * t(th)
    welt_w_out = 2 * welt_out_apothem * t(th)
    mag_r = welt_in_apothem          # pocket centre on the tube/welt glue line, mid-face
    mag_edge_in = mag_r - MAG_D / 2 - ID / 2
    mag_edge_out = welt_out_apothem - (mag_r + MAG_D / 2)

    # bundle
    req = bundle_min_round(GRIP_D + SOCK, SECTION_D + SOCK, N_SMALL)
    req_2pc = bundle_min_round(GRIP_D + SOCK, SECTION_D + SOCK, 1)
    req_cane = bundle_min_round(GRIP_D + SOCK, 0.32 + SOCK, 2)   # 2-pc cane, two tips

    # magnets
    per_pair = {g: pull_mm(MAG_D, MAG_T, g) for g in (0.0, 0.01, 0.02, 0.03, 0.05, 0.1)}
    alt = {
        "2x 3/8x1/8 (D62)": 2 * pull_mm(0.375, 0.125, MAG_GAP),
        "4x 3/8x1/8 (D62)": 4 * pull_mm(0.375, 0.125, MAG_GAP),
        "4x 1/4x1/8 (D42)": 4 * pull_mm(0.25, 0.125, MAG_GAP),
        "2x 1/4x1/8 (D42)": 2 * pull_mm(0.25, 0.125, MAG_GAP),
        "2x 3/8x1/16 (D61)": 2 * pull_mm(0.375, 0.0625, MAG_GAP),
    }
    hold_model = MAG_PAIRS * per_pair[0.02]

    # weight (body + welts + lid + plug)
    vol = G["section_area"] * body
    welt_area = N * t(th) * (welt_out_apothem ** 2 - welt_in_apothem ** 2)
    vol += 2 * welt_area * WELT_L
    oct_area = lambda flats: 2 * flats ** 2 * (math.sqrt(2) - 1)
    vol += oct_area(2 * welt_out_apothem) * LID_T + oct_area(ID - SPIGOT_CLR) * SPIGOT + oct_area(ID) * PLUG
    weights = {k: vol / 1728 * d for k, d in DENSITY.items()}

    # stock
    blank_w = Gc["w_out"] + BLANK_EXTRA
    leaf_w = 5.5
    strips_per_leaf = int((leaf_w - 0.25) // (blank_w + KERF))
    staves_needed = N + 2 + 3      # 8 + 2 spares + 3 test strips
    leaves = math.ceil(staves_needed / strips_per_leaf)
    boards_36 = math.ceil(leaves / 2)
    board_len = math.ceil(stave_len + 1.5)
    welt_blank_w = 2 * (welt_out_apothem) * t(th) + BLANK_EXTRA
    welt_piece = WELT_L + 0.125
    welt_per_12 = int(12 // (welt_piece + KERF))
    bf = (boards_36 * 1 * leaf_w * board_len + 1 * leaf_w * 16) / 144

    # fence numbers
    pass2_toe = G["w_in"]                         # bevel sub-fence toe to blade at the table
    pass2_plain = G["w_in"] + T_CUT * t(th)        # plain fence, bevel's top arris on the fence

    table = [geom(n, ID, T) for n in (6, 8, 10, 12)]

    # SVG-friendly coordinates (inches; origin at tube axis; y up; one flat at the bottom)
    def octo(apothem, n=N):
        R = apothem / math.cos(math.pi / n)
        return [[round(R * math.cos(math.pi / n * (2 * k + 1) - math.pi / 2), 4),
                 round(R * math.sin(math.pi / n * (2 * k + 1) - math.pi / 2), 4)] for k in range(n)]

    svg = {
        "end_view": {
            "note": "regular octagons, one flat face at the bottom; vertices CCW from bottom-right",
            "inner_octagon": octo(ID / 2),
            "outer_octagon": octo(ID / 2 + T),
            "welt_outer_octagon": octo(welt_out_apothem),
            "lid_spigot_octagon": octo((ID - SPIGOT_CLR) / 2),
            "inscribed_circle_r": ID / 2,
            "inner_circumscribed_r": ID / 2 / math.cos(th),
            "magnet_centres": [[0, round(-mag_r, 4)], [0, round(mag_r, 4)]],
            "magnet_d": MAG_D,
            "joint_lines": "radial, through each vertex of the inner octagon to the matching outer vertex",
        },
        "stave_section_finished": {
            "note": "inside face on y=0, outside face on y=T; trapezoid",
            "pts": [[-G["w_in"] / 2, 0], [G["w_in"] / 2, 0], [G["w_out"] / 2, T], [-G["w_out"] / 2, T]],
        },
        "stave_section_as_cut": {
            "pts": [[-Gc["w_in"] / 2, 0], [Gc["w_in"] / 2, 0], [Gc["w_out"] / 2, T_CUT], [-Gc["w_out"] / 2, T_CUT]],
            "square_blank_width": blank_w,
        },
        "welt_stave_section": {
            "pts": [[-welt_w_in / 2, 0], [welt_w_in / 2, 0], [welt_w_out / 2, WELT_T], [-welt_w_out / 2, WELT_T]],
        },
        "side_elevation": {
            "note": "z from the base end (0) upward; lid closed",
            "body": [0, body], "bottom_welt": [0, WELT_L], "top_welt": [body - WELT_L, body],
            "base_plug": [0, PLUG], "felt_bottom": [PLUG, PLUG + FELT],
            "clear_space": [PLUG + FELT, PLUG + FELT + CLEAR],
            "lid_spigot": [body - SPIGOT, body], "lid_disc": [body, body + LID_T],
            "magnet_pockets_tube": [body - MAG_T - 0.010, body - 0.010],
            "magnet_pockets_lid": [body, body + MAG_T],
            "outside_widths": {"body_flats": G["OD_flats"], "welt_and_lid_flats": 2 * welt_out_apothem},
        },
        "lid_section": {
            "disc_flats": 2 * welt_out_apothem, "disc_t": LID_T,
            "spigot_flats": ID - SPIGOT_CLR, "spigot_depth": SPIGOT, "spigot_lead_chamfer": 1 / 16,
            "pocket_d": MAG_D, "pocket_depth": MAG_T + 0.005, "pocket_r": mag_r,
            "tether_hole": {"d": 0.125, "at": "a corner of the disc, 3/16 in from both faces of the corner"},
        },
    }

    out = {
        "inputs": dict(ID=ID, N=N, T=T, T_CUT=T_CUT, CLEAR=CLEAR, FELT=FELT, PLUG=PLUG, SPIGOT=SPIGOT,
                       SPIGOT_CLR=SPIGOT_CLR, TRIM=TRIM, WELT_T=WELT_T, WELT_L=WELT_L, LID_T=LID_T,
                       MAG_D=MAG_D, MAG_T=MAG_T, MAG_PAIRS=MAG_PAIRS, MAG_GAP=MAG_GAP, DERATE=DERATE),
        "geometry_finished": G,
        "geometry_as_cut": Gc,
        "lengths": dict(body=body, stave_blank=stave_len, closed=closed),
        "welt": dict(w_in=welt_w_in, w_out=welt_w_out, flats=2 * welt_out_apothem,
                     corners=2 * welt_out_apothem / math.cos(th), blank_w=welt_blank_w,
                     piece_len=welt_piece, pieces_per_12in_strip=welt_per_12),
        "fence": dict(pass2_bevel_subfence_toe_to_blade=pass2_toe, pass2_plain_fence_to_blade=pass2_plain,
                      tilt_deg=180 / N),
        "bundle": dict(req_4pc_9ft=req, req_2pc=req_2pc, req_2pc_cane_two_tips=req_cane,
                       clearance_per_side_at_flats=(ID - req) / 2),
        "magnets": dict(per_pair_model_lb={str(k): v for k, v in per_pair.items()},
                        hold_model_lb=hold_model, hold_expected_lb=hold_model * DERATE,
                        alternatives_model_lb=alt, radius=mag_r, wall_left_inside=mag_edge_in,
                        wall_left_outside=mag_edge_out),
        "weight_lb": weights,
        "stock": dict(blank_w=blank_w, strips_per_leaf=strips_per_leaf, staves_needed=staves_needed,
                      leaves=leaves, boards=boards_36, board_len=board_len, bd_ft_net=bf),
        "table_N": table,
        "variants": {
            "2pc_8ft6": dict(CLEAR=53.0, ID=ID, **{k: v for k, v in geom(8, ID, T).items()
                                                     if k in ("w_in", "w_out", "OD_flats", "OD_corners")},
                             body=53.0 + 2 * FELT + PLUG + SPIGOT,
                             stave_blank=53.0 + 2 * FELT + PLUG + SPIGOT + 2 * TRIM),
            "4pc_heavy_2p25": {k: v for k, v in geom(8, 2.25, T).items()
                               if k in ("w_in", "w_out", "OD_flats", "OD_corners", "ID_corners")},
        },
        "printed_parts": {
            "saddle_body": dict(bore_flats=round(ID + 2 * T_CUT + 0.01, 3),
                                outer_round_d=round((ID + 2 * T_CUT + 0.01) / math.cos(th) + 0.38, 2), width=0.75, qty=7),
            "saddle_welt": dict(bore_flats=round(2 * (ID / 2 + T + T_CUT) + 0.01, 3),
                                outer_round_d=round((2 * (ID / 2 + T + T_CUT) + 0.01) / math.cos(th) + 0.38, 2), width=0.75, qty=1),
            "end_gauge": dict(flats=ID, length=0.625, centre_hole=1.25, qty=2),
            "outside_gauge_ring": dict(flats=2 * (ID / 2 + T), length=0.5),
            "swab": dict(flats=1.90, length=1.5, bore=0.75),
            "drill_guide": dict(plate_flats=2 * welt_out_apothem, plate_t=1.0, male_plug_flats=1.98, male_plug_len=0.75,
                                socket_flats=2.00, socket_depth=0.80, hole_d=0.385, hole_r=mag_r,
                                stop_from_plate_top=1.0 + MAG_T + 0.010),
            "spacer_ring": dict(flats=1.95, length=0.5),
            "v_block": dict(v_angle=90, length=3, width=4),
        },
        "svg": svg,
    }
    if "--json" in sys.argv:
        with open(os.path.join(HERE, "rod_tube_params.json"), "w") as fh:
            json.dump(out, fh, indent=2, default=lambda x: round(x, 4))

    # ---- print ----
    print(f"N={N} ID={ID} T={T:.4f} (cut {T_CUT})")
    for k, v in G.items():
        print(f"  {k:36s} {v:.4f}" if isinstance(v, float) else f"  {k:36s} {v}")
    print("as cut w_in/w_out/bevel:", round(Gc['w_in'], 4), round(Gc['w_out'], 4), round(Gc['bevel_face'], 4))
    print(f"body {body:.3f} ({frac16(body)}), stave blank {stave_len:.3f} ({frac16(stave_len)}), closed {closed:.3f}")
    print(f"welt w_in {welt_w_in:.4f} w_out {welt_w_out:.4f} flats {2*welt_out_apothem:.4f} corners {2*welt_out_apothem/math.cos(th):.4f} blank {welt_blank_w:.4f}")
    print(f"fence pass2: sub-fence toe {pass2_toe:.4f}; plain fence {pass2_plain:.4f}; blank {blank_w:.4f}")
    print(f"bundle min round 4pc {req:.3f}, 2pc {req_2pc:.3f}, cane 2pc/2tips {req_cane:.3f}; clearance/side {(ID-req)/2:.3f}")
    print("magnet per pair (model):", {k: round(float(v), 2) for k, v in per_pair.items()})
    print(f"hold {MAG_PAIRS} pairs @ {MAG_GAP}: model {hold_model:.2f} lb, expect ~{hold_model*DERATE:.1f} lb")
    print("alternatives (model, lb):", {k: round(float(v), 2) for k, v in alt.items()})
    print(f"magnet radius {mag_r:.4f}, wall left in {mag_edge_in:.4f}, out {mag_edge_out:.4f}")
    print("weights lb:", {k: round(v, 2) for k, v in weights.items()})
    print(f"stock: blank {blank_w:.3f}, {strips_per_leaf}/leaf, need {staves_needed} -> {leaves} leaves -> {boards_36} boards x {board_len}\"; bd ft net {bf:.2f}")
    print(f"welt pieces per 12in strip {welt_per_12}")
    print("\nN table (ID 2.000, T 5/16):")
    print(" N  tilt  w_in   w_out  bevel  IDcorn  gain  ODflat ODcorn area%  jointwall ringgap/0.1deg")
    for g in table:
        print(f"{g['N']:2d} {g['tilt_deg']:5.2f} {g['w_in']:.3f} {g['w_out']:.3f} {g['bevel_face']:.3f} {g['ID_corners']:.3f} "
              f"{g['corner_gain_per_side']:.3f} {g['OD_flats']:.3f} {g['OD_corners']:.3f} {100*(g['area_ratio_vs_inscribed_circle']-1):5.1f} "
              f"{g['wall_at_joint_if_outside_rounded']:.3f} {g['test_ring_gap_per_0p1deg']:.4f}")
    print("w_out at T=5/16 for N=12 (fits 3/4 edge rip?):", round(geom(12, ID, T)['w_out'], 3))
    print("variants:", json.dumps(out["variants"], indent=1, default=lambda x: round(x, 3)))


if __name__ == "__main__":
    main()
