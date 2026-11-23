#!/usr/bin/env python3
"""Dimensional reach screen; no likelihood, experimental limit or QNM correction."""

from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path

from astropy.constants import G, M_sun, c, hbar

ROOT = Path(__file__).resolve().parents[1]


def length_for_fraction(radius_m, fraction, power):
    if not all(math.isfinite(x) and x > 0 for x in (radius_m, fraction, power)):
        raise ValueError("Positive finite scale, fraction and power required")
    return radius_m * fraction ** (1 / power)


def main():
    planck = float(((hbar * G / c**3)**.5).to_value("m"))
    radius = float((G * (70 * M_sun) / c**2).to_value("m"))
    report = {"created_utc": datetime.now(timezone.utc).isoformat(),
        "evidence_class": "local_model_prediction", "calculation_type": "dimensional_screen_not_observed_effect",
        "source_frame_fiducial_mass_solar": 70.,
        "planck_length_m": planck, "gravitational_radius_GM_over_c2_m": radius,
        "planck_length_squared_over_radius_squared": (planck / radius)**2,
        "fractional_benchmarks_not_detection_thresholds": [.01, .03, .1],
        "higher_curvature_scalings": [{"operator_power_of_curvature": power // 2 + 1,
            "length_ratio_power": power, "assumed_unit_dimensionless_response": True,
            "fractional_benchmark": fraction, "illustrative_length_m": length_for_fraction(radius, fraction, power)}
            for power in (4, 6) for fraction in (.01, .03, .1)],
        "dimensional_derivation": "An R^k operator relative to R has coefficient L^(2k-2); near a BH the dimensional expansion is (L/rg)^(2k-2). Actual mode-dependent response may vanish or differ greatly from unity.",
        "limitations": ["The Planck ratio is power counting, not a computed ringdown shift or bound on every quantum-gravity theory",
            "70 solar masses is an illustrative SOURCE-frame mass, not a conversion of the detector-frame posterior",
            "Percent benchmarks are not independently measured deviation sensitivity",
            "One complex mode cannot test an extra correction while mass and spin remain unconstrained",
            "Environmental effects, extra light fields and nonperturbative enhancements require their own predictions",
            "No inference on Mercury or GW250114 performed"],
        "constants": {key: {"value": float(value.value), "unit": str(value.unit), "reference": value.reference}
                      for key, value in (("G", G), ("M_sun", M_sun), ("c", c), ("hbar", hbar))},
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "sources": ["https://arxiv.org/abs/gr-qc/9405057", "https://arxiv.org/html/1808.08962v3",
                    "https://arxiv.org/abs/2307.07431v2"]}
    out = ROOT / "data/index/physics_bridge_reach_screen.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
