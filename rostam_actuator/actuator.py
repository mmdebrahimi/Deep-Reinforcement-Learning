"""Rostam actuator v0: parametric build123d model of a printed single-stage planetary QDD (6:1).

    python actuator.py      -> builds BASE, exports STEP/STL per printed part + renders into out/
Axial datum z=0 is the motor rotor face (sun side). Motor/bearing/pin solids are bought-part envelopes.
"""
import math
from functools import lru_cache
from pathlib import Path

from build123d import (Axis, Circle, Rectangle, Cylinder, Face, Location, Pos, Rot, Solid, Compound, extrude,
                       export_step, export_stl, offset)
from bd_warehouse.gear import SpurGearPlan

from design import BASE, Design

OUT = Path(__file__).parent / "out"

# axial stack (mm)
Z_SUN_FLANGE = (0.5, 3.5)
Z_REAR_PLATE = (4.5, 8.5)
Z_GEAR = (9.5, 25.5)          # planet face width 16
Z_SUN_TEETH = (3.5, 26.0)
Z_RING_TEETH = (8.5, 26.5)
Z_FRONT_PLATE = (26.5, 31.5)
Z_RIB = (31.5, 33.0)
Z_MAIN_BRG = (33.0, 43.0)
Z_HOUSING_END = 43.0
Z_HUB_END = 47.0
HOUSING_R = 63.0
FLANGE_R = 69.0
PLATE_R = 50.0
STANDOFF_R = 5.0


def overlap(a, b):
    """Area (faces) or volume (solids) of a & b; 0 when they do not touch."""
    r = a & b
    if r is None:
        return 0.0
    return r.volume if r.volume > 0 else r.area


def _slab(face, z0, z1):
    return extrude(Pos(0, 0, z0) * face, amount=z1 - z0)


def cyl(r, z0, z1, x=0.0, y=0.0):
    from build123d import Align
    return Pos(x, y, z0) * Cylinder(r, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN))


def _gear_face(d: Design, z, grow=0.0, addendum=None, dedendum=None):
    g = SpurGearPlan(module=d.module, tooth_count=z, pressure_angle=d.pressure_angle,
                     addendum=addendum, dedendum=dedendum)
    f = g.faces()[0]
    if grow:
        f = offset(f, amount=grow).faces()[0]
    return f


def _mid_free(is_free, pitch, n=48):
    """Midpoint (deg) of the longest circular run of interference-free samples over one pitch, or None."""
    free = [is_free(pitch * k / n) for k in range(n)]
    if not any(free):
        return None
    best, start, run = (0, 0), 0, 0
    for k, f in enumerate(free + free):
        if f:
            start = k if run == 0 else start
            run += 1
            if best[0] < run <= n:
                best = (run, start)
        else:
            run = 0
    return pitch * (best[1] + (best[0] - 1) / 2) / n


@lru_cache(maxsize=None)
def _profiles(d: Design):
    """Sun, planet and ring faces at sun angle 0. The ring is clocked so planet 0 meshes with sun and ring at once."""
    c = d.flank_clearance
    sun = _gear_face(d, d.z_sun, -c)
    planet = _gear_face(d, d.z_planet, -c)
    cutter = _gear_face(d, d.z_ring, +c, addendum=1.25 * d.module, dedendum=1.0 * d.module)
    blank = Circle(d.ring_root_r + 3.0).faces()[0] - Circle(d.ring_tip_r).faces()[0]
    x, y = _planet_center(d, 0, 0.0)
    phi0 = _mid_free(lambda a: overlap(sun, _place(planet, x, y, a)) < 1e-6, 360.0 / d.z_planet) or 0.0
    p0 = _place(planet, x, y, phi0)
    near = Pos(x, y) * Rectangle(70, 70).faces()[0]
    blank_l, cutter_l = blank & near, cutter & (Pos(x, y) * Rectangle(80, 90).faces()[0])
    rot = _mid_free(lambda a: overlap(p0, blank_l - Rot(0, 0, a) * cutter_l) < 1e-6, 360.0 / d.z_ring, n=32) or 0.0
    ring = blank - Rot(0, 0, rot) * cutter
    return sun, planet, ring.faces()[0] if len(ring.faces()) == 1 else ring


def _planet_center(d, i, carrier_deg):
    a = math.radians(carrier_deg + 360.0 * i / d.n_planets)
    return d.center_distance * math.cos(a), d.center_distance * math.sin(a)


def _place(face, x, y, deg):
    return Pos(x, y) * Rot(0, 0, deg) * face


@lru_cache(maxsize=None)
def planet_phases(d: Design):
    """Rotation of each planet at sun angle 0, centred in its zero-overlap window against BOTH sun and ring."""
    sun, planet, ring = _profiles(d)
    pitch = 360.0 / d.z_planet
    phases = []
    for i in range(d.n_planets):
        if not d.phase_planets:
            phases.append(0.0)
            continue
        x, y = _planet_center(d, i, 0.0)
        ring_l = ring & (Pos(x, y) * Rectangle(70, 70).faces()[0])
        ph = _mid_free(lambda a: overlap(sun, _place(planet, x, y, a)) + overlap(_place(planet, x, y, a), ring_l) < 1e-6,
                       360.0 / d.z_planet, n=64)
        if ph is None:
            raise RuntimeError(f"planet {i}: no interference-free phase (assembly condition violated?)")
        phases.append(ph)
    return tuple(phases)


def plan_at(d: Design, sun_deg: float):
    """2D faces (sun, [planets], ring) with the train kinematically advanced by sun_deg (ring fixed)."""
    sun, planet, ring = _profiles(d)
    carrier = sun_deg / d.ratio
    rel = sun_deg - carrier
    phases = planet_phases(d)
    planets = []
    for i in range(d.n_planets):
        x, y = _planet_center(d, i, carrier)
        planets.append(_place(planet, x, y, phases[i] + carrier - rel * d.z_sun / d.z_planet))
    return Rot(0, 0, sun_deg) * sun, planets, ring


def build(d: Design = BASE):
    sun2d, planets2d, ring2d = plan_at(d, 0.0)
    a = d.center_distance
    s = {}

    # sun: teeth + flange to the rotor (placeholder 4x M3 on PCD 18, 6 mm centre bore)
    sun = _slab(sun2d, *Z_SUN_TEETH) + cyl(14, *Z_SUN_FLANGE)
    sun -= cyl(3.0, Z_SUN_FLANGE[0], Z_SUN_TEETH[1])
    for k in range(4):
        t = math.radians(45 + 90 * k)
        sun -= cyl(1.6, Z_SUN_FLANGE[0], Z_SUN_FLANGE[1] + 6, 9 * math.cos(t), 9 * math.sin(t))
    s["sun"] = sun

    for i, p2 in enumerate(planets2d):
        x, y = _planet_center(d, i, 0.0)
        s[f"planet{i}"] = _slab(p2, *Z_GEAR) - cyl(d.planet_brg_od / 2, *Z_GEAR, x, y)
        s[f"planet_brg{i}"] = (cyl(d.planet_brg_od / 2, Z_GEAR[0] + 1, Z_GEAR[1] - 1, x, y)
                               - cyl(d.pin_d / 2, Z_GEAR[0], Z_GEAR[1], x, y))
        s[f"pin{i}"] = cyl(d.pin_d / 2, Z_REAR_PLATE[0], Z_FRONT_PLATE[1], x, y)

    # housing with integral ring gear
    h = cyl(HOUSING_R, 0, Z_HOUSING_END) + cyl(FLANGE_R, 0, 4)
    h -= cyl(d.ring_root_r + 0.4, 0, Z_RING_TEETH[0])
    teeth_cavity = Circle(HOUSING_R + 5).faces()[0] - ring2d
    h -= _slab(teeth_cavity, *Z_RING_TEETH)
    h -= cyl(PLATE_R + 2, Z_RING_TEETH[1], Z_RIB[0])
    h -= cyl(41, *Z_RIB)
    h -= cyl(d.main_brg_od / 2, Z_MAIN_BRG[0], Z_HOUSING_END)
    for k in range(6):
        t = math.radians(60 * k)
        h -= cyl(2.2, 0, 4, 66 * math.cos(t), 66 * math.sin(t))
    s["housing"] = h

    # carrier: rear plate, front plate + hub + standoffs
    standoff_xy = [(a * math.cos(math.radians(60 + 120 * k)), a * math.sin(math.radians(60 + 120 * k)))
                   for k in range(d.n_planets)]
    rear = cyl(PLATE_R, *Z_REAR_PLATE) - cyl(16, *Z_REAR_PLATE)
    front = (cyl(PLATE_R, *Z_FRONT_PLATE) + cyl(38, *Z_RIB) + cyl(d.main_brg_id / 2, Z_MAIN_BRG[0], Z_HUB_END))
    standoffs = [cyl(STANDOFF_R, Z_REAR_PLATE[1], Z_FRONT_PLATE[0], x, y) for x, y in standoff_xy]
    for so in standoffs:
        front += so
    for i in range(d.n_planets):
        x, y = _planet_center(d, i, 0.0)
        rear -= cyl(d.pin_d / 2, *Z_REAR_PLATE, x, y)
        front -= cyl(d.pin_d / 2, *Z_FRONT_PLATE, x, y)
    for x, y in standoff_xy:
        rear -= cyl(1.6, *Z_REAR_PLATE, x, y)
        front -= cyl(1.25, Z_REAR_PLATE[1], Z_REAR_PLATE[1] + 10, x, y)     # M3 tap/insert pilot
    for k in range(6):
        t = math.radians(30 + 60 * k)
        front -= cyl(1.65, Z_HUB_END - 10, Z_HUB_END, 25 * math.cos(t), 25 * math.sin(t))
    s["carrier_rear"], s["carrier_front"] = rear, front

    s["main_brg"] = cyl(d.main_brg_od / 2, *Z_MAIN_BRG) - cyl(d.main_brg_id / 2, *Z_MAIN_BRG)
    s["motor_env"] = cyl(d.motor_od / 2, -d.motor_h, 0)

    contacts = {("main_brg", "housing"), ("main_brg", "carrier_front"), ("carrier_rear", "carrier_front"),
                ("motor_env", "housing")}
    for i in range(d.n_planets):
        contacts |= {(f"planet_brg{i}", f"planet{i}"), (f"planet_brg{i}", f"pin{i}"),
                     (f"pin{i}", "carrier_rear"), (f"pin{i}", "carrier_front")}
    printed = ["sun", "housing", "carrier_rear", "carrier_front"] + [f"planet{i}" for i in range(d.n_planets)]
    neighbours = [s["sun"], s["housing"]] + [s[f"planet{i}"] for i in range(d.n_planets)]
    return {"plan": lambda ang: plan_at(d, ang), "solids": s, "printed": printed, "intended_contacts": contacts,
            "standoffs": standoffs, "standoff_neighbours": neighbours}


def export(g, out=OUT):
    out.mkdir(exist_ok=True)
    for n in g["printed"]:
        if n.startswith("planet") and n != "planet0":
            continue                                  # planets are identical; print 3 of planet0
        export_step(g["solids"][n], str(out / f"{n}.step"))
        export_stl(g["solids"][n], str(out / f"{n}.stl"), tolerance=0.01, angular_tolerance=0.1)
    export_step(Compound(list(g["solids"].values())), str(out / "assembly.step"))


def render(d, g, out=OUT):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon

    def draw(ax, face, color, alpha=0.8):
        for w in [face.outer_wire()] + list(face.inner_wires()):
            pts = [(v.X, v.Y) for v in w.positions([t / 400 for t in range(401)])]
            ax.add_patch(Polygon(pts, closed=True, fc=color if w is face.outer_wire() else "white",
                                 ec="k", lw=0.3, alpha=alpha if w is face.outer_wire() else 1))

    fig, axes = plt.subplots(1, 2, figsize=(13, 6.5))
    sun, planets, ring = plan_at(d, 0.0)
    for ax, zoom in ((axes[0], None), (axes[1], True)):
        for f in ring.faces():
            draw(ax, f, "#b0b0b0")
        draw(ax, sun, "#d9822b")
        for p in planets:
            draw(ax, p, "#3f7fbf")
        ax.set_aspect("equal")
        if zoom:
            x, y = _planet_center(d, 0, 0)
            ax.set_xlim(x - 30, x + 26); ax.set_ylim(y - 16, y + 16)
            ax.set_title("planet 0 meshing with sun (left) and ring (right)")
        else:
            lim = d.ring_root_r + 6
            ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
            ax.set_title(f"Rostam actuator v0 gear plane: {d.z_sun}/{d.z_planet}/{d.z_ring}T m{d.module} -> {d.ratio:.0f}:1")
    fig.tight_layout()
    fig.savefig(out / "gear_plane.png", dpi=110)

    # half cross-section (XZ) of the assembly
    fig, ax = plt.subplots(figsize=(9, 6))
    colors = {"housing": "#9e9e9e", "sun": "#d9822b", "carrier_rear": "#6aa84f", "carrier_front": "#6aa84f",
              "main_brg": "#444444", "motor_env": "#e8d4f0"}
    from build123d import Plane
    for n, sol in g["solids"].items():
        c = colors.get(n, "#3f7fbf" if n.startswith("planet") else "#333333")
        try:
            sec = sol & Pos(-100, -0.01, -40) * Solid.make_box(200, 0.02, 120)
        except Exception:
            continue
        if sec is None:
            continue
        for f in sec.faces():
            if abs(f.normal_at().Y) < 0.9:
                continue
            pts = [(v.X, v.Z) for v in f.outer_wire().positions([t / 200 for t in range(201)])]
            ax.add_patch(Polygon(pts, closed=True, fc=c, ec="k", lw=0.4, alpha=0.85))
    ax.set_aspect("equal"); ax.set_xlim(-75, 75); ax.set_ylim(-30, 52)
    ax.set_xlabel("x (mm)"); ax.set_ylabel("z (mm), 0 = rotor face")
    ax.set_title("Section y=0: motor (lilac), sun (orange), planets (blue), carrier (green), housing+ring (grey)")
    fig.tight_layout()
    fig.savefig(out / "section.png", dpi=110)


if __name__ == "__main__":
    g = build(BASE)
    export(g)
    render(BASE, g)
    for n in g["printed"]:
        print(f"{n:14s} volume {g['solids'][n].volume / 1000:7.1f} cm^3")
