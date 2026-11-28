# Rostam actuator v0: printed single-stage planetary quasi-direct drive

Status: **design spike, not validated on hardware.** Written 2026-11-28 in a cloud session, away from the
rostam-suite repo on the laptop. Move it there (and into its ledger) once the laptop is reachable.

## Why this architecture

From `reports/Exoskeleton actuator types survey.md`: a low-ratio (6-12:1) printed planetary or cycloid
around a bought pancake brushless outrunner is the only family with exoskeleton validation, measured printed
results, open designs and no blocking patents. The planetary is the simplest first build; the cycloid is the
upgrade if the planetary's printed teeth fail the wear test.

## Requirements (v0 targets)

| # | Requirement | Target | Source |
|---|---|---|---|
| R1 | Peak output torque | >= 10 Nm | survey: assist targets 10-30 Nm |
| R2 | Gear ratio | 5.5-7.0 : 1 | survey: QDD 6-10:1, keeps backdrivability |
| R3 | Backdrivable unpowered | yes (single stage, no worm/strain wave) | survey |
| R4 | Envelope (gearbox, excl. motor) | OD <= 140 mm, axial <= 60 mm | knee/elbow side mount |
| R5 | Printable on H3C | all structural parts PA-CF/PETG on 0.4 mm nozzle | survey material advice |
| R6 | Bought parts only where printing is unsafe | motor, bearings, steel pins, fasteners | survey |

## Design (parameters live in `design.py`)

- Sun 15T, planets 30T x3, ring 75T, module 1.5, 20 deg pressure angle, face width 16 mm -> **6:1**,
  ring fixed (in housing), sun on motor rotor, carrier is output.
- Motor: 8108-class outrunner, peak 2.5 Nm assumed **[BK, unverified: measure / use datasheet]**.
- Planet bearings: 2x 685ZZ (5x11x5) per planet on 5 mm steel dowel pins.
- Output bearing: 61814 thin-section (70x90x10).
- Printed flank clearance: 0.075 mm per flank **(placeholder until the calibration coupon's sliding gap is measured)**.

## Pre-registered checks (written before any geometry; thresholds in `check.py`)

Arithmetic:
- A1 ratio = 1 + Zr/Zs and inside R2.  A2 coaxial: Zr = Zs + 2 Zp.  A3 assembly: (Zs+Zr)/N integer.
- A4 adjacent planet tips >= 2 mm apart.  A5 Lewis bending stress at peak torque (load-share factor 1.3)
  <= 25 MPa on sun, planet, ring **(allowable is an assumption for printed PA-CF; the wear test decides)**.
- A6 output peak torque (eta 0.9) >= R1.  A7 tooth thickness at pitch >= 5 extrusion lines (0.42 mm).

Geometry (measured on the generated CAD, never on the arithmetic):
- G1 mesh, 2D: sun-planet and planet-ring overlap area < 0.01 mm^2 for every planet.
- G2 backlash band: min sun-planet and planet-ring gap in [0.02, 0.40] mm.
- G3 kinematic sweep: drive the sun through 5 angles (planets/carrier per kinematics), G1 holds at each.
- G4 3D: no pairwise interference (> 1e-3 mm^3) among all assembled solids incl. bought-part envelopes.
- G5 standoffs clear planets, sun and ring by >= 1.5 mm (measured distance).
- G6 envelope inside R4.  G7 every printed part is one valid solid.

Broken versions that must FAIL (proves the checker can see): Zp=31 (A2), 4 planets (A4), module 1.0 (A5),
planets left un-phased (G1), zero flank clearance (G2).

## Known gaps / next
- Motor bolt pattern, rotor face and stator mount are placeholders: **measure the bought motor**.
- No retention for the output bearing yet (printed retaining ring or circlip groove).
- Lewis is screening only. Printed-gear wear test (VOI #5) is the real gate: run the stage at
  assist-like duty and log the predict-then-reassess record.
- Encoder magnet pocket and driver mount not modelled.

## Results, 2026-11-28 (first full run of `check.py`)

**PASS 14/14; broken versions caught 5/5.**

| Check | Result |
|---|---|
| A1 ratio | 6.000:1 |
| A4 planet tip gap | 10.46 mm |
| A5 Lewis at 2.5 Nm motor peak | sun 13.8 / planet 11.2 / ring 9.2 MPa (Ft 96 N per mesh) |
| A6 output | 13.5 Nm peak |
| A7 tooth | 5.3 lines at the pitch circle |
| G1 mesh overlap at 0° | 0.0000 mm² |
| G2 minimum flank gap | 0.070 mm |
| G3 sweep, 5 angles | worst 0.0066 mm² |
| G4 3D interference | 0.0000 mm³ |
| G5 standoff clearance | 5.09 mm |
| G6 envelope | OD 138.0 mm (bolt flange), axial 47.0 mm |

- **G3 note:** the overlap is nonzero but under threshold. It comes from the planet phase being sampled at
  0.19° steps, not from the design. If the printed set binds anywhere, look here first.
- **Caught by build:** "zero clearance" fails because no interference-free planet phase exists, so the model
  refuses to assemble. That is a geometric catch, not an arithmetic one.

Solid volumes (cm³): housing 146.7, carrier_front 103.2, carrier_rear 27.9, planet 23.2 ×3, sun 9.3.
That is about 357 cm³ solid, or about 430 g at 100 % PA-CF. Real mass depends on walls and infill and is
expected well below that. The slicer and print log will say.

Outputs (`out/`): per-part STEP and STL (planet0 printed ×3), `gear_plane.png`, `section.png`.
`assembly.step` is generated but not committed (4 MB).

### Gaps found by looking at the section render
1. The output bearing has a lower shoulder but nothing holds it from above. Add a retaining ring or clamp.
2. Planet-bearing inner races need spacers or washers to the carrier plates. The 1 mm gaps are currently unfilled.
3. The motor stator has no mount to the housing; the rear is open. Its bolt pattern and the rotor face are
   placeholders, so **measure the bought motor first**.
4. The carrier hub is a solid 70 mm block (103 cm³). Pocket it once the output interface (thigh/shank link) is known.
5. No encoder magnet pocket or driver mount yet.
