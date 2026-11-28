"""Independent checker for the Rostam actuator v0. Thresholds were fixed before any geometry existed (SPEC_v0.md).

Usage:  python check.py            -> checks the base design, then confirms every broken version fails
"""
import math
import sys
from itertools import combinations

from actuator import overlap
from design import BASE, BROKEN, Design, lewis_stresses

# ---- pre-registered thresholds ---------------------------------------------------------------
RATIO_RANGE = (5.5, 7.0)
TIP_GAP_MIN = 2.0          # mm between adjacent planet tips
LEWIS_MAX = 25.0           # MPa, peak, printed PA-CF screening allowable (assumption)
OUT_TORQUE_MIN = 10.0      # Nm
TOOTH_LINES_MIN = 5        # extrusion lines across the tooth at the pitch circle
OVERLAP_MAX = 0.01         # mm^2, 2D mesh overlap
GAP_BAND = (0.02, 0.40)    # mm, min flank gap per mesh
SWEEP_DEG = [0.0, 7.0, 23.0, 60.0, 151.0]   # sun angles for the kinematic sweep
VOL_MAX = 1e-3             # mm^3, 3D interference
STANDOFF_CLEAR_MIN = 1.5   # mm
OD_MAX, AXIAL_MAX = 140.0, 60.0


def arithmetic(d: Design):
    r = {}
    r["A1 ratio"] = (RATIO_RANGE[0] <= d.ratio <= RATIO_RANGE[1], f"{d.ratio:.3f}:1")
    r["A2 coaxial"] = (d.z_ring == d.z_sun + 2 * d.z_planet, f"Zr={d.z_ring} Zs+2Zp={d.z_sun + 2 * d.z_planet}")
    r["A3 assembly"] = ((d.z_sun + d.z_ring) % d.n_planets == 0, f"(Zs+Zr)/N={(d.z_sun + d.z_ring) / d.n_planets:.2f}")
    gap = 2 * d.center_distance * math.sin(math.pi / d.n_planets) - 2 * d.planet_tip_r
    r["A4 planet tip gap"] = (gap >= TIP_GAP_MIN, f"{gap:.2f} mm")
    s = lewis_stresses(d, d.motor_peak_torque)
    worst = max(s["sun"], s["planet"], s["ring"])
    r["A5 Lewis peak"] = (worst <= LEWIS_MAX,
                          f"sun {s['sun']:.1f} / planet {s['planet']:.1f} / ring {s['ring']:.1f} MPa (Ft {s['Ft_N']:.0f} N)")
    r["A6 output torque"] = (d.output_peak_torque >= OUT_TORQUE_MIN, f"{d.output_peak_torque:.1f} Nm peak")
    lines = (math.pi * d.module / 2 - 2 * d.flank_clearance) / d.line_width
    r["A7 tooth lines"] = (lines >= TOOTH_LINES_MIN, f"{lines:.1f} lines")
    return r


def geometry(d: Design, g):
    """g is the dict returned by actuator.build(d)."""
    r = {}
    worst_overlap, gaps = 0.0, []
    for k, ang in enumerate(SWEEP_DEG):
        sun, planets, ring = g["plan"](ang)
        for p in planets:
            worst_overlap = max(worst_overlap, overlap(sun, p), overlap(p, ring))
            if k == 0:
                gaps += [sun.distance_to(p), p.distance_to(ring)]
        if k == 0:
            r["G1 mesh overlap @0"] = (worst_overlap < OVERLAP_MAX, f"{worst_overlap:.4f} mm^2")
    r["G2 backlash gap"] = (GAP_BAND[0] <= min(gaps) <= GAP_BAND[1], f"min {min(gaps):.3f} mm")
    r["G3 kinematic sweep"] = (worst_overlap < OVERLAP_MAX, f"worst {worst_overlap:.4f} mm^2 over {len(SWEEP_DEG)} angles")

    solids = g["solids"]
    worst, pair = 0.0, ""
    for (a, sa), (b, sb) in combinations(solids.items(), 2):
        if (a, b) in g.get("intended_contacts", set()) or (b, a) in g.get("intended_contacts", set()):
            continue
        bba, bbb = sa.bounding_box(), sb.bounding_box()
        if (bba.max.X < bbb.min.X or bbb.max.X < bba.min.X or bba.max.Y < bbb.min.Y or bbb.max.Y < bba.min.Y
                or bba.max.Z < bbb.min.Z or bbb.max.Z < bba.min.Z):
            continue
        v = overlap(sa, sb)
        if v > worst:
            worst, pair = v, f"{a} x {b}"
    r["G4 3D interference"] = (worst <= VOL_MAX, f"worst {worst:.4f} mm^3 {pair}")

    clear = min(so.distance_to(o) for so in g["standoffs"] for o in g["standoff_neighbours"])
    r["G5 standoff clearance"] = (clear >= STANDOFF_CLEAR_MIN, f"{clear:.2f} mm")

    bb = None
    for n in g["printed"]:
        b = solids[n].bounding_box()
        bb = b if bb is None else bb.add(b)
    od = max(bb.size.X, bb.size.Y)
    r["G6 envelope"] = (od <= OD_MAX and bb.size.Z <= AXIAL_MAX, f"OD {od:.1f} mm, axial {bb.size.Z:.1f} mm")
    bad = [n for n in g["printed"] if not solids[n].is_valid or len(solids[n].solids()) != 1]
    r["G7 valid single solids"] = (not bad, "ok" if not bad else f"bad: {bad}")
    return r


def report(name, res):
    ok = all(v[0] for v in res.values())
    print(f"\n== {name}: {'PASS' if ok else 'FAIL'} ({sum(v[0] for v in res.values())}/{len(res)})")
    for k, (p, msg) in res.items():
        print(f"  [{'ok' if p else 'FAIL'}] {k}: {msg}")
    return ok


def main(geom=True):
    import actuator
    res = arithmetic(BASE)
    if geom:
        res.update(geometry(BASE, actuator.build(BASE)))
    base_ok = report("BASE design", res)

    caught = {}
    for name, d in BROKEN.items():
        r = arithmetic(d)
        if all(v[0] for v in r.values()) and geom:   # only build geometry when arithmetic can't see the defect
            try:
                r.update(geometry(d, actuator.build(d)))
            except Exception as e:                    # a build that cannot assemble also counts as caught
                r["build"] = (False, f"{type(e).__name__}: {e}")
        caught[name] = not all(v[0] for v in r.values())
        failed = [k for k, v in r.items() if not v[0]]
        print(f"  broken '{name}': {'caught by ' + ', '.join(failed) if caught[name] else 'NOT CAUGHT'}")
    all_caught = all(caught.values())
    print(f"\nbroken versions caught: {sum(caught.values())}/{len(caught)}")
    return base_ok and all_caught


if __name__ == "__main__":
    sys.exit(0 if main(geom="--arith-only" not in sys.argv) else 1)
