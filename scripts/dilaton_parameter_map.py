#!/usr/bin/env python3
"""Linear massless-dilaton parameter map, Bernus et al. Eq. 27f-g.

Source: https://arxiv.org/html/2301.01186v1
This is parameter algebra only, not a complete orbit/light-time model.
"""

import json
import math
from pathlib import Path


def linear_dilaton_parameters(alpha0, alpha_terrestrial, alpha_gaseous):
    values = (alpha0, alpha_terrestrial, alpha_gaseous)
    if not all(math.isfinite(x) and abs(x) <= 1 for x in values):
        raise ValueError("This exploratory map restricts finite couplings to [-1, 1]")
    denominator = 1 + alpha0**2
    return {
        "gamma_minus_one": -2 * alpha0**2 / denominator,
        "beta_minus_one": 0.0,
        "delta_T": alpha0 * alpha_terrestrial / denominator,
        "delta_G": alpha0 * alpha_gaseous / denominator,
        "delta_TT": alpha_terrestrial**2 / denominator,
        "delta_TG": alpha_terrestrial * alpha_gaseous / denominator,
        "delta_GG": alpha_gaseous**2 / denominator,
    }


def main():
    root = Path(__file__).resolve().parents[1]
    samples = [
        {"couplings": [a0, at, ag], "derived": linear_dilaton_parameters(a0, at, ag)}
        for a0, at, ag in [(0., 0., 0.), (1e-4, 0., 0.), (-1e-4, 0., 0.),
                           (0., 1e-4, 0.), (1e-4, 2e-4, -3e-4)]]
    report = {"source": "https://arxiv.org/html/2301.01186v1", "equations": "27f-g, linear coupling only",
              "samples": samples, "data_fit_performed": False,
              "notes": ["All first derivatives of this map vanish at the all-zero GR point.",
                        "A first-order Fisher analysis in these signed couplings at GR would miss quadratic sensitivity.",
                        "Simultaneously reversing all coupling signs preserves this map.",
                        "These algebraic checks are not a discovery or experimental constraint.",
                        "Full dynamics also require mass rescaling, self-gravity terms and consistent light propagation."]}
    (root / "data/index/dilaton_parameter_map_checks.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
