"""Known confined-path gravity benchmark, not a quantum-gravity discovery."""

import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm

from quantum_channel_checks import density, negativity

ROOT = Path(__file__).resolve().parents[1]
G = 6.67430e-11
HBAR = 6.62607015e-34 / (2 * np.pi)
I = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
PAULI = {"X": X, "Y": Y, "Z": Z}


def energies(mass_a, mass_b, centers_a, centers_b):
    masses = np.asarray([mass_a, mass_b], dtype=float)
    a, b = np.asarray(centers_a, dtype=float), np.asarray(centers_b, dtype=float)
    if (a.shape != (2, 3) or b.shape != (2, 3)
            or not np.isfinite(a).all() or not np.isfinite(b).all()
            or not np.isfinite(masses).all() or np.any(masses <= 0)):
        raise ValueError("Positive masses and two finite 3D centers per body required")
    distances = np.linalg.norm(a[:, None, :] - b[None, :, :], axis=2)
    if np.any(distances == 0):
        raise ValueError("Inter-body centers must not coincide")
    return -G * mass_a * mass_b / distances, distances


def solve(energy, time):
    energy = np.asarray(energy, dtype=float)
    if energy.shape != (2, 2) or not np.isfinite(energy).all() or not np.isfinite(time) or time < 0:
        raise ValueError("Finite 2x2 energies and nonnegative time required")
    # Equal branch populations stay constant in these diagonal hold dynamics.
    classical = energy.mean(axis=1)[:, None] + energy.mean(axis=0)[None, :] - energy.mean()
    local_inverse = np.diag(np.exp(1j * classical.ravel() * time / HBAR))
    initial = np.full(4, .5, dtype=complex)
    q = local_inverse @ expm(-1j * np.diag(energy.ravel()) * time / HBAR) @ initial
    c = local_inverse @ expm(-1j * np.diag(classical.ravel()) * time / HBAR) @ initial
    theta = (energy[0, 0] - energy[0, 1] - energy[1, 0] + energy[1, 1]) * time / (4 * HBAR)
    analytic = np.exp(-1j * theta * np.array([1, -1, -1, 1])) / 2
    return q, c, analytic, float(theta)


def probabilities(rho, first, second):
    return np.array([np.trace(rho @ np.kron((I + a * PAULI[first])/2,
                                           (I + b * PAULI[second])/2)).real
                     for a, b in [(1, 1), (1, -1), (-1, 1), (-1, -1)]])


def trace_distance(first, second):
    return float(np.sum(np.abs(np.linalg.eigvalsh(first - second))) / 2)


def support_bound(mass_a, mass_b, distances, radius, time):
    distances = np.asarray(distances, dtype=float)
    values = np.asarray([mass_a, mass_b, radius, time], dtype=float)
    if (not np.isfinite(values).all() or mass_a <= 0 or mass_b <= 0
            or radius < 0 or time < 0 or not np.isfinite(distances).all()
            or np.any(distances <= 2 * radius)):
        raise ValueError("Finite, separated supports and valid physical inputs required")
    epsilon = G * mass_a * mass_b * time / HBAR * np.max(
        2 * radius / (distances * (distances - 2 * radius)))
    return {"quantum_trace_distance_upper": float(min(1, epsilon)),
            "classical_trace_distance_upper": float(min(1, 2 * epsilon)),
            "comparison_total_variation_error_upper": float(min(1, 3 * epsilon))}


def run():
    import hashlib
    import platform
    import shutil
    import scipy

    if shutil.disk_usage(ROOT).free < 100 * 1024**3 + 10 * 1024**2:
        raise RuntimeError("Disk reserve would be breached")
    config = {"mass_a_kg": 1e-14, "mass_b_kg": 1e-14, "center_separation_m": 200e-6,
              "branch_separation_m": 50e-6, "support_radius_m": 1e-9, "hold_time_s": 1.}
    d, s = config["center_separation_m"], config["branch_separation_m"]
    a = np.array([[-s/2, 0, 0], [s/2, 0, 0]])
    b = a + np.array([d, 0, 0])
    e, distances = energies(config["mass_a_kg"], config["mass_b_kg"], a, b)
    q, c, analytic, theta = solve(e, config["hold_time_s"])
    rq, rc = density(q), density(c)
    readouts = {}
    for first in PAULI:
        for second in PAULI:
            pq, pc = probabilities(rq, first, second), probabilities(rc, first, second)
            readouts[first+second] = {"quantum": pq.tolist(), "classical": pc.tolist(),
                                     "total_variation": float(np.sum(np.abs(pq-pc))/2)}
    sign = 1 if np.sin(2*theta) >= 0 else -1
    observable = np.kron(X, X) + sign*(np.kron(Y, Z)+np.kron(Z, Y))
    report = {"classification": "KNOWN_MODEL_SPECIFIC_BENCHMARK_NOT_OBSERVATION",
              "config": config, "constants": {"G_SI": G, "hbar_SI": HBAR},
              "distances_m": distances.tolist(), "energy_joule": e.tolist(),
              "theta_rad": theta, "nonlocal_phase_rad": 4*theta,
              "quantum_negativity": negativity(rq), "classical_negativity": negativity(rc),
              "analytic_negativity": float(abs(np.sin(2*theta))/2),
              "matrix_vs_analytic_max_error": float(np.max(np.abs(q-analytic))),
              "trace_distance": trace_distance(rq, rc),
              "separability_observable": {"separable_upper": 1.,
                 "quantum": float(np.trace(rq@observable).real),
                 "classical": float(np.trace(rc@observable).real), "sign": sign},
              "outcome_order": ["++", "+-", "-+", "--"], "readouts": readouts,
              "rejected_probability_both_models": 0.,
              "rejection_note": "Exactly excluded by hard confinement and ideal detection, not measured",
              "support_error_bound": support_bound(config["mass_a_kg"], config["mass_b_kg"],
                  distances, config["support_radius_m"], config["hold_time_s"]),
              "error_scope": "Position spread only; not a bound on all omitted physics or apparatus error",
              "versions": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    out = ROOT / "data/derived/matched-gravity-v1"
    out.mkdir(parents=True, exist_ok=True)
    target = out / "result.json"
    payload = json.dumps(report, indent=2, allow_nan=False) + "\n"
    if target.exists() and target.read_text() != payload:
        raise RuntimeError("Existing result differs; do not overwrite a previous result")
    if not target.exists():
        target.write_text(payload)
    print(payload)


if __name__ == "__main__":
    run()
