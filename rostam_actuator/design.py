"""Parameters for the Rostam actuator v0 (single-stage printed planetary QDD). See SPEC_v0.md."""
from dataclasses import dataclass, replace
import math


@dataclass(frozen=True)
class Design:
    module: float = 1.5
    z_sun: int = 15
    z_planet: int = 30
    z_ring: int = 75
    n_planets: int = 3
    pressure_angle: float = 20.0
    face_width: float = 16.0
    flank_clearance: float = 0.075   # per flank, placeholder until the coupon's sliding gap is measured
    motor_peak_torque: float = 2.5   # Nm, 8108-class, [BK] unverified
    motor_cont_torque: float = 0.8   # Nm, [BK] unverified
    efficiency: float = 0.90
    load_share: float = 1.3          # uneven planet load sharing, printed parts
    line_width: float = 0.42         # H3C 0.4 mm nozzle
    phase_planets: bool = True       # False = broken version for the checker
    # bought parts
    pin_d: float = 5.0
    planet_brg_od: float = 11.0
    planet_brg_w: float = 5.0
    main_brg_id: float = 70.0
    main_brg_od: float = 90.0
    main_brg_w: float = 10.0
    motor_od: float = 87.0           # [BK] placeholder, measure
    motor_h: float = 26.0            # [BK] placeholder, measure

    # derived ---------------------------------------------------------------
    @property
    def ratio(self):
        return 1 + self.z_ring / self.z_sun

    @property
    def center_distance(self):
        return self.module * (self.z_sun + self.z_planet) / 2

    def r_pitch(self, z):
        return self.module * z / 2

    @property
    def planet_tip_r(self):
        return self.module * (self.z_planet + 2) / 2

    @property
    def ring_tip_r(self):       # internal: tips point inward, addendum 1 m
        return self.r_pitch(self.z_ring) - self.module

    @property
    def ring_root_r(self):
        return self.r_pitch(self.z_ring) + 1.25 * self.module

    @property
    def output_peak_torque(self):
        return self.motor_peak_torque * self.ratio * self.efficiency


# Lewis form factor, 20 deg full depth (standard table, interpolated)
_LEWIS = [(12, .245), (13, .261), (14, .277), (15, .290), (16, .296), (17, .303), (18, .309), (19, .314),
          (20, .322), (22, .331), (24, .337), (26, .346), (28, .353), (30, .359), (34, .371), (38, .384),
          (43, .397), (50, .409), (60, .422), (75, .435), (100, .447), (150, .460), (300, .472)]


def lewis_y(z):
    for (z0, y0), (z1, y1) in zip(_LEWIS, _LEWIS[1:]):
        if z0 <= z <= z1:
            return y0 + (y1 - y0) * (z - z0) / (z1 - z0)
    return _LEWIS[0][1] if z < 12 else _LEWIS[-1][1]


def lewis_stresses(d: Design, sun_torque: float):
    """Bending stress (MPa) at sun, planet, ring teeth for a given sun torque (Nm)."""
    r_sun_m = d.r_pitch(d.z_sun) / 1000
    ft = sun_torque * d.load_share / (d.n_planets * r_sun_m)          # N per mesh
    s = lambda z: ft / (d.face_width * d.module * lewis_y(z))
    # internal ring teeth are stronger than an external gear of equal count; using the external Y is conservative
    return {"sun": s(d.z_sun), "planet": s(d.z_planet), "ring": s(d.z_ring), "Ft_N": ft}


BASE = Design()
BROKEN = {
    "planet31": replace(BASE, z_planet=31),
    "four_planets": replace(BASE, n_planets=4),
    "module1": replace(BASE, module=1.0),
    "unphased": replace(BASE, phase_planets=False),
    "zero_clearance": replace(BASE, flank_clearance=0.0),
}
