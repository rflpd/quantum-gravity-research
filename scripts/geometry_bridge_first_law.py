#!/usr/bin/env python3
"""Audit a first-law implication in a restricted metric family, not full gravity."""

import argparse
import csv
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import shutil
import sys
import time

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import beta

from geometry_bridge_benchmark import digest, positive, source_records

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config/geometry_bridge_first_law_v1.json"
RAW = ROOT / "data/raw/physics-bridge-references/geometry-first-law-v1"
POWERS = np.array([2, 4, 6])


def verify_dependencies(config):
    for relative, expected in config["dependencies"].items():
        if digest((ROOT / relative).read_bytes()) != expected:
            raise ValueError(f"Frozen dependency changed: {relative}")
    if config["geometry"]["q_powers"] != POWERS.tolist():
        raise ValueError("This audit supports only the declared z^2,z^4,z^6 family")


def density_matrix(value):
    rho = np.asarray(value, dtype=complex)
    if (rho.ndim != 2 or rho.shape[0] != rho.shape[1] or rho.shape[0] == 0
            or not np.all(np.isfinite(rho))
            or not np.allclose(rho, rho.conj().T, rtol=0, atol=1e-13)
            or not np.isclose(np.trace(rho), 1, rtol=0, atol=1e-13)):
        raise ValueError("Expected a finite Hermitian trace-one density matrix")
    values, vectors = np.linalg.eigh(rho)
    if np.any(values <= 0):
        raise ValueError("This differentiable benchmark requires full-rank positive states")
    return rho, values, vectors


def entropy(value):
    _, values, _ = density_matrix(value)
    return float(-np.dot(values, np.log(values)))


def log_density(value):
    _, values, vectors = density_matrix(value)
    return (vectors * np.log(values)) @ vectors.conj().T


def quantum_first_law(reference, direction):
    rho, _, _ = density_matrix(reference)
    direction = np.asarray(direction, dtype=complex)
    if (direction.shape != rho.shape or not np.all(np.isfinite(direction))
            or not np.allclose(direction, direction.conj().T, rtol=0, atol=1e-13)
            or abs(np.trace(direction)) > 1e-13):
        raise ValueError("Expected a finite Hermitian traceless state variation")
    return float(-np.trace(direction @ log_density(rho)).real)


def coefficients(value):
    result = np.asarray(value, dtype=float)
    if result.shape != (3,) or not np.all(np.isfinite(result)):
        raise ValueError("Expected three finite coefficients of z^2,z^4,z^6")
    return result


def profile(z, coeff, order=0):
    coeff = coefficients(coeff)
    if order not in (0, 1, 2):
        raise ValueError("Unsupported derivative order")
    factors = np.ones(3) if order == 0 else POWERS if order == 1 else POWERS * (POWERS - 1)
    return np.sum(coeff * factors * z ** (POWERS - order))


def integrate(function, lower, upper, numerics):
    result = quad(function, lower, upper, epsabs=numerics["quad_epsabs"],
                  epsrel=numerics["quad_epsrel"], limit=numerics["quad_limit"], full_output=1)
    if len(result) != 3 or not np.all(np.isfinite(result[:2])):
        raise RuntimeError("Quadrature did not converge to finite output")
    return result[0], result[1], result[2]["neval"]


def bulk_variation_numeric(interval_radius, ads_radius, central_charge, coeff, numerics):
    radius = positive(interval_radius, "interval radius")
    ads = positive(ads_radius, "AdS radius")
    charge = positive(central_charge, "central charge")
    coeff = coefficients(coeff)
    newton = 3 * ads / (2 * charge)

    def integrand(theta):
        sine = math.sin(theta)
        if sine == 0:
            return 0.
        # First metric variation on the stationary vacuum geodesic; both halves.
        return -ads * profile(radius * sine, coeff) * math.cos(theta)**2 / sine

    length, error, evaluations = integrate(integrand, 0., math.pi / 2, numerics)
    return length / (4 * newton), error / (4 * newton), evaluations


def bulk_variation_exact(interval_radius, central_charge, coeff):
    radius = positive(interval_radius, "interval radius")
    charge = positive(central_charge, "central charge")
    return float(-charge / 12 * np.sum(coefficients(coeff) * radius**POWERS * beta(POWERS / 2, 1.5)))


def modular_variation(interval_radius, central_charge, coeff, numerics):
    radius = positive(interval_radius, "interval radius")
    charge = positive(central_charge, "central charge")
    density = -charge * coefficients(coeff)[0] / (24 * math.pi)
    value, _, _ = integrate(lambda x: 2 * math.pi * (radius**2 - x*x) / (2*radius) * density,
                            -radius, radius, numerics)
    return value


def metric_and_derivative(z, ads_radius, coeff, eta):
    ads = positive(ads_radius, "AdS radius")
    if not np.isfinite(z) or z.real <= 0 or not math.isfinite(eta):
        raise ValueError("Expected finite positive radial coordinate and finite amplitude")
    f = 1 + eta * profile(z, coeff)
    if f.real <= 0:
        raise ValueError("Benchmark points must be in the static f > 0 patch")
    fp = eta * profile(z, coeff, 1)
    scale = ads**2 / z**2
    base = np.array([-f, 1, 1/f], dtype=np.result_type(z, float))
    base_prime = np.array([-fp, 0, -fp/f**2], dtype=base.dtype)
    metric = np.diag(scale * base)
    derivative = np.diag(scale * (base_prime - 2 * base / z))
    return metric, derivative


def connection(z, ads_radius, coeff, eta):
    metric, derivative = metric_and_derivative(z, ads_radius, coeff, eta)
    inverse = np.linalg.inv(metric)
    dg = np.zeros((3, 3, 3), dtype=metric.dtype)
    dg[2] = derivative
    gamma = np.zeros_like(dg)
    for a in range(3):
        for b in range(3):
            for c in range(3):
                gamma[a, b, c] = sum(inverse[a, d] * (dg[b, d, c] + dg[c, d, b] - dg[d, b, c])
                                     for d in range(3)) / 2
    return gamma


def curvature_residual_numeric(z, ads_radius, coeff, eta, step):
    z = positive(z, "radial coordinate")
    step = positive(step, "connection derivative step")
    gamma = connection(z, ads_radius, coeff, eta)
    dgamma = connection(z + 1j * step, ads_radius, coeff, eta).imag / step
    ricci = np.zeros((3, 3))
    for a in range(3):
        for b in range(3):
            value = dgamma[2, a, b]
            if b == 2:
                value -= sum(dgamma[c, a, c] for c in range(3))
            value += sum(gamma[c, a, b] * gamma[d, c, d] - gamma[d, a, c] * gamma[c, b, d]
                         for c in range(3) for d in range(3))
            ricci[a, b] = value
    metric, _ = metric_and_derivative(z, ads_radius, coeff, eta)
    return ricci + 2 * metric / ads_radius**2


def curvature_residual_exact(z, ads_radius, coeff, eta):
    metric_and_derivative(z, ads_radius, coeff, eta)
    f = 1 + eta * profile(z, coeff)
    fp, fpp = eta * profile(z, coeff, 1), eta * profile(z, coeff, 2)
    core = fpp - 3*fp/z + 4*eta*profile(z, coeff)/z**2
    return np.diag([f*core/2, fp/z - 2*eta*profile(z, coeff)/z**2, -core/(2*f)])


def defect_design(radii, central_charge):
    charge = positive(central_charge, "central charge")
    radius = np.asarray([positive(value, "interval radius") for value in radii])
    if not len(radius):
        raise ValueError("At least one interval is required")
    return np.column_stack([np.zeros_like(radius), -charge * radius**4 / 45,
                            -4 * charge * radius**6 / 315])


def run_checks(config):
    start = time.monotonic()
    numerics = config["numerics"]

    def time_guard():
        if time.monotonic() - start > config["resources"]["numerical_wall_seconds_max"]:
            raise TimeoutError("Numerical batch budget exceeded")

    def close(left, right):
        return bool(abs(left-right) <= numerics["comparison_atol"] + numerics["comparison_rtol"] * abs(right))

    quantum_rows, interval_rows, curvature_rows = [], [], []
    gates = {}
    reference = np.diag(config["quantum"]["reference_probabilities"])
    reference_entropy = entropy(reference)
    log_reference = log_density(reference)
    for item in config["quantum"]["directions"]:
        direction = np.array(item["real"]) + 1j * np.array(item["imag"])
        expected = quantum_first_law(reference, direction)
        for step in config["quantum"]["steps"]:
            time_guard()
            shifted = reference + step * direction
            delta_entropy = entropy(shifted) - reference_entropy
            delta_modular = step * expected
            derivative = (entropy(shifted) - entropy(reference - step * direction)) / (2 * step)
            gap = delta_modular - delta_entropy
            direct = float(np.trace(shifted @ (log_density(shifted) - log_reference)).real)
            quantum_rows.append({"direction": item["name"], "step": step,
                "commutator_norm": float(np.linalg.norm(reference @ direction - direction @ reference)),
                "entropy_derivative": derivative, "modular_derivative": expected,
                "derivative_error": derivative - expected, "delta_entropy": delta_entropy,
                "delta_modular_energy": delta_modular, "relative_entropy_gap": gap,
                "relative_entropy_direct": direct,
                "gate_first_law": bool(abs(derivative - expected) <= numerics["quantum_derivative_error_per_step_squared"] * step**2 + numerics["quantum_arithmetic_atol"]),
                "gate_relative_entropy": bool(gap > 0 and abs(gap-direct) < numerics["quantum_arithmetic_atol"])})
        selected = [row for row in quantum_rows if row["direction"] == item["name"]]
        ratio = selected[-2]["relative_entropy_gap"] / selected[-1]["relative_entropy_gap"]
        gates[item["name"] + "_quadratic_gap"] = bool(abs(ratio/4 - 1) < numerics["quadratic_scaling_rtol"])

    geometry = config["geometry"]
    for item in geometry["profiles"]:
        for charge in geometry["central_charges"]:
            for ads in geometry["ads_radii"]:
                for radius in geometry["interval_radii"]:
                    time_guard()
                    numeric, error, evaluations = bulk_variation_numeric(radius, ads, charge, item["coefficients"], numerics)
                    exact = bulk_variation_exact(radius, charge, item["coefficients"])
                    modular = modular_variation(radius, charge, item["coefficients"], numerics)
                    predicted_defect = float(defect_design([radius], charge)[0] @ item["coefficients"])
                    interval_rows.append({"profile": item["name"], "interval_radius": radius,
                        "ads_radius": ads, "central_charge": charge,
                        "bulk_entropy_variation": numeric, "bulk_entropy_exact": exact,
                        "quadrature_error_estimate_not_bound": error, "quadrature_evaluations": evaluations,
                        "modular_variation": modular, "first_law_defect": numeric - modular,
                        "predicted_defect": predicted_defect,
                        "gate_quadrature": close(numeric, exact), "gate_defect_formula": close(numeric-modular, predicted_defect),
                        "first_law_matches": close(numeric, modular)})
        for ads in geometry["ads_radii"]:
            for z in geometry["curvature_z"]:
                for eta in geometry["curvature_eta"]:
                    time_guard()
                    numeric = curvature_residual_numeric(z, ads, item["coefficients"], eta, numerics["connection_complex_step"])
                    exact = curvature_residual_exact(z, ads, item["coefficients"], eta)
                    error = float(np.max(np.abs(numeric - exact)))
                    curvature_rows.append({"profile": item["name"], "ads_radius": ads, "z": z, "eta": eta,
                        "residual_tt": float(numeric[0, 0]), "residual_xx": float(numeric[1, 1]),
                        "residual_zz": float(numeric[2, 2]), "max_tensor_error": error,
                        "residual_max_norm": float(np.max(np.abs(numeric))),
                        "gate_curvature_formula": error <= numerics["curvature_atol"]})

    for rows in (quantum_rows, interval_rows, curvature_rows):
        gates.update({key: all(row[key] for row in rows) for key in rows[0] if key.startswith("gate_")})
    mass = [row for row in interval_rows if row["profile"] == "einstein_mass"]
    cancellation = [row for row in interval_rows if row["profile"] == "one_interval_cancellation"]
    gates["einstein_family_matches_all_test_intervals"] = all(row["first_law_matches"] for row in mass)
    gates["cancellation_passes_radius_one"] = all(row["first_law_matches"] for row in cancellation if row["interval_radius"] == 1.)
    gates["cancellation_fails_other_radii"] = all(not row["first_law_matches"] for row in cancellation if row["interval_radius"] != 1.)
    gates["einstein_curvature_zero"] = all(row["residual_max_norm"] < numerics["curvature_atol"] for row in curvature_rows if row["profile"] == "einstein_mass")
    gates["cancellation_not_einstein"] = any(row["residual_max_norm"] > 1e-5 for row in curvature_rows if row["profile"] == "one_interval_cancellation")
    gates["missing_modular_2pi_rejected"] = all(not close(row["bulk_entropy_variation"], row["modular_variation"]/(2*math.pi)) for row in mass)
    designs = {"one_interval": defect_design([1.], 60.), "three_intervals": defect_design(geometry["interval_radii"], 60.)}
    ranks = {key: {"rank": int(np.linalg.matrix_rank(matrix, tol=numerics["rank_absolute_tolerance"])),
                   "singular_values": np.linalg.svd(matrix, compute_uv=False).tolist()} for key, matrix in designs.items()}
    gates["one_interval_rank_one"] = ranks["one_interval"]["rank"] == 1
    gates["three_intervals_rank_two"] = ranks["three_intervals"]["rank"] == 2
    return quantum_rows, interval_rows, curvature_rows, gates, ranks, time.monotonic() - start


def plot_results(quantum_rows, interval_rows, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), constrained_layout=True)
    for name, color in (("population_and_coherence", "#007f73"), ("coherence_only", "#ad3854")):
        rows = [row for row in quantum_rows if row["direction"] == name]
        axes[0].loglog([row["step"] for row in rows], [row["relative_entropy_gap"] for row in rows],
                       marker="o", color=color, label=name.replace("_", " "))
    axes[0].set_xlabel("State perturbation amplitude")
    steps = sorted({row["step"] for row in quantum_rows})
    axes[0].set_xticks(steps, labels=[f"{step:g}" for step in steps])
    axes[0].tick_params(axis="x", which="minor", labelbottom=False)
    axes[0].set_ylabel("Delta <K0> - Delta S")
    axes[0].set_title("Finite changes are not a first-law equality")
    for name, color in (("einstein_mass", "#007f73"), ("quartic_off_shell", "#545454"),
                        ("one_interval_cancellation", "#ad3854")):
        rows = [row for row in interval_rows if row["profile"] == name
                and row["central_charge"] == 60 and row["ads_radius"] == .75]
        axes[1].plot([row["interval_radius"] for row in rows], [row["first_law_defect"] for row in rows],
                     marker="o", color=color, label=name.replace("_", " "))
    axes[1].set_xlabel("Interval radius in fixed length units")
    axes[1].set_ylabel("delta S_bulk - delta <K0>")
    axes[1].set_title("One interval can conceal an off-shell metric")
    axes[1].axhline(0, color="#444444", linewidth=.7)
    for axis in axes:
        axis.grid(alpha=.2)
        axis.legend(frameon=False, fontsize=8)
    fig.savefig(output, dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch-sources", action="store_true", help="Acquire only two versioned PDFs; do not run calculations")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    verify_dependencies(config)
    sources = source_records(config, fetch=args.fetch_sources, raw=RAW)
    if args.fetch_sources:
        print(json.dumps({"sources": sources, "stored_pdf_bytes": sum(row["bytes"] for row in sources)}, indent=2))
        return
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output = ROOT / f"data/derived/geometry-bridge-v1/first_law_{stamp}"
    output.mkdir(parents=True, exist_ok=False)
    summary = {"status": "RUNNING", "created_utc": stamp, "config_sha256": digest(CONFIG.read_bytes()),
               "script_sha256": digest(Path(__file__).read_bytes()), "configuration": config,
               "sources": sources, "evidence_class": "synthetic_control"}
    summary_path = output / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    try:
        quantum, intervals, curvature, gates, ranks, elapsed = run_checks(config)
        for name, rows in (("quantum", quantum), ("intervals", intervals), ("curvature", curvature)):
            with (output / f"{name}.csv").open("x", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
        plot_results(quantum, intervals, output / "first_law.png")
        shutil.copy2(CONFIG, output / CONFIG.name)
        shutil.copy2(Path(__file__), output / Path(__file__).name)
        snapshot = output / "dependencies"
        for relative in config["dependencies"]:
            destination = snapshot / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, destination)
        summary.update({"status": "PASS_RESTRICTED_FIRST_LAW_AUDIT" if all(gates.values()) else "FAIL_AUDIT",
            "python": sys.version, "numpy": np.__version__, "scipy": scipy.__version__,
            "workers": 1, "numerical_wall_seconds": elapsed,
            "case_counts": {"quantum": len(quantum), "interval": len(intervals), "curvature": len(curvature)},
            "gates": gates, "defect_design_ranks": ranks,
            "max_entropy_quadrature_error": max(abs(row["bulk_entropy_variation"]-row["bulk_entropy_exact"]) for row in intervals),
            "max_curvature_tensor_error": max(row["max_tensor_error"] for row in curvature),
            "stored_pdf_bytes": sum(row["bytes"] for row in sources),
            "limitations": [
                "The density-matrix examples contain no gravity; a first-law identity alone is not evidence for it.",
                "The bulk tests use a static homogeneous three-coefficient metric family and an assumed entropy/stress dictionary.",
                "Three interval tests determine only two off-shell coefficients in this chosen finite family, not an arbitrary metric.",
                "The full all-balls/all-frames theorem is source-audited, not independently proven or numerically inverted here.",
                "The cancellation profile is analyst-designed, not a blind test, viable new theory or observed anomaly.",
                "Einstein residual refers to vacuum Ricci_ab + 2*g_ab/L^2 in three dimensions, not arbitrary matter or higher-curvature equations.",
                "No nonlinear or unique microscopic gravity theory, new observational prediction, fit or holdout inspection."]})
        summary_path.write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n")
    except Exception as error:
        summary.update({"status": "ERROR", "error_type": type(error).__name__, "error": str(error)})
        summary_path.write_text(json.dumps(summary, indent=2) + "\n")
        raise
    files = sorted(path for path in output.rglob("*") if path.is_file())
    (output / "SHA256SUMS").write_text("".join(f"{digest(path.read_bytes())}  {path.relative_to(output)}\n" for path in files))
    print(json.dumps({"path": str(output), **{key: summary[key] for key in ("status", "case_counts", "gates", "defect_design_ranks", "max_entropy_quadrature_error", "max_curvature_tensor_error", "numerical_wall_seconds")}}, indent=2))
    if not all(gates.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
