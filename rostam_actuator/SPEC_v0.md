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
