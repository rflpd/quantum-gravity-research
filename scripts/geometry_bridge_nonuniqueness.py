#!/usr/bin/env python3
"""Compare matched Einstein/GB response with independent entropy information."""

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

from geometry_bridge_benchmark import digest, positive, source_records

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config/geometry_bridge_nonuniqueness_v1.json"
RAW = ROOT / "data/raw/physics-bridge-references/geometry-nonuniqueness-v1"


def finite(value, name):
    if isinstance(value, bool) or not math.isfinite(float(value)):
        raise ValueError(f"{name} must be finite and not boolean")
    return float(value)


def verify_dependencies(config):
    for relative, expected in config["dependencies"].items():
        if digest((ROOT / relative).read_bytes()) != expected:
            raise ValueError(f"Frozen dependency changed: {relative}")
    if (config["model"]["bulk_dimension"], config["model"]["boundary_dimension"]) != (5, 4):
        raise ValueError("Central-charge formulas in this audit require AdS5/CFT4")


def einstein_branch(coupling):
    coupling = finite(coupling, "coupling")
    if coupling >= .25:
        raise ValueError("Require a real nondegenerate Einstein-connected vacuum")
    kinetic = math.sqrt(1 - 4 * coupling)
    root = 2 / (1 + kinetic)
    return root, kinetic


def charge_pair(normalization, x):
    return normalization * (1 - 2*x), normalization * (1 - 6*x)


def coupling_from_ratio(ratio):
    ratio = finite(ratio, "a/c ratio")
    if ratio >= 3:
        raise ValueError("No finite Einstein-connected branch with a/c >= 3")
    return .25 - 1/(3-ratio)**2


def flux_factors(t2):
    t2 = finite(t2, "t2")
    return np.array([1-t2/3, 1+t2/6, 1+t2/3])


def matched_model(coupling, radius, target_c):
    coupling = finite(coupling, "coupling")
    radius = positive(radius, "effective radius")
    target_c = positive(target_c, "target central charge")
    root, kinetic = einstein_branch(coupling)
    x = coupling * root
    ellp3 = math.pi**2 * radius**3 * kinetic / target_c
    normalization = math.pi**2 * radius**3 / ellp3
    charge_c, charge_a = charge_pair(normalization, x)
    t2 = 24*x/kinetic
    flux = flux_factors(t2)
    return {"coupling": coupling, "effective_radius": radius, "target_c": target_c,
            "f_inf": root, "x_lambda_f": x, "kinetic_prefactor": kinetic,
            "bare_radius": radius * math.sqrt(root), "ellP_cubed": ellp3,
            "normalization_N": normalization, "c": charge_c, "a": charge_a,
            "a_over_c": charge_a/charge_c, "C_T": 40*charge_c/math.pi**4,
            "kinetic_over_ellP_cubed": kinetic/ellp3,
            "sphere_log_coefficient": -4*charge_a, "t2": t2,
            "tensor_flux": float(flux[0]), "vector_flux": float(flux[1]),
            "scalar_flux": float(flux[2])}


def maximally_symmetric_tensors(dimension, curvature):
    if isinstance(dimension, bool) or not isinstance(dimension, int) or not 3 <= dimension <= 8:
        raise ValueError("Tensor controls support integer dimensions 3 through 8")
    curvature = finite(curvature, "sectional curvature")
    metric = np.diag([-1.] + [1.] * (dimension - 1))
    inverse = metric
    riemann = curvature * (np.einsum("ac,bd->abcd", metric, metric)
                           - np.einsum("ad,bc->abcd", metric, metric))
    ricci = np.einsum("ac,abcd->bd", inverse, riemann)
    scalar = float(np.einsum("ab,ab->", inverse, ricci))
    ricci_up = inverse @ ricci @ inverse
    ricci_squared = np.einsum("ab,ab->", ricci, ricci_up)
    riemann_squared = np.einsum("abcd,ae,bf,cg,dh,efgh->", riemann, inverse,
                                 inverse, inverse, inverse, riemann, optimize=True)
    euler = float(riemann_squared - 4*ricci_squared + scalar**2)
    # Contract the GB field tensor directly; no maximally symmetric closed form here.
    h = 2 * (scalar*ricci - 2*ricci @ inverse @ ricci
             - 2*np.einsum("cd,acbd->ab", ricci_up, riemann)
             + np.einsum("acde,cf,dg,eh,bfgh->ab", riemann, inverse, inverse,
                         inverse, riemann, optimize=True)) - .5*metric*euler
    return metric, ricci - .5*scalar*metric, h, euler


def sphere_integral_subtracted(cutoff, numerics):
    cutoff = positive(cutoff, "dimensionless cutoff")
    if cutoff >= 1:
        raise ValueError("Cutoff must lie below the hemisphere turning point")

    def regular(t):
        # Equals (sqrt(1-t^2)-1+t^2/2)/t^3 without cancellation at small t.
        return -t/(2*(1+math.sqrt(1-t*t))**2)

    result = quad(regular, cutoff, 1, epsabs=numerics["quad_epsabs"],
                  epsrel=numerics["quad_epsrel"], limit=numerics["quad_limit"], full_output=1)
    if len(result) != 3 or not np.all(np.isfinite(result[:2])):
        raise RuntimeError("Subtracted sphere quadrature did not converge")
    value = -.5 + .5*math.log(cutoff) + result[0]
    return value, result[1], result[2]["neval"]


def sphere_integral_subtracted_exact(cutoff):
    cutoff = positive(cutoff, "dimensionless cutoff")
    if cutoff >= 1:
        raise ValueError("Cutoff must lie below the turning point")
    return -1/(2*(1+math.sqrt(1-cutoff**2))) - .5*math.acosh(1/cutoff)


def sphere_prefactor(model):
    intrinsic_scalar = -6/model["effective_radius"]**2
    entropy_density = (2*math.pi/model["ellP_cubed"]
                       * (1 + model["coupling"]*model["bare_radius"]**2*intrinsic_scalar))
    return entropy_density * 4*math.pi*model["effective_radius"]**3


def run_checks(config):
    start = time.monotonic()
    numerics, settings = config["numerics"], config["model"]
    model_rows, entropy_rows, dimension_rows = [], [], []

    def guard():
        if time.monotonic() - start > config["resources"]["numerical_wall_seconds_max"]:
            raise TimeoutError("Numerical batch budget exceeded")

    def close(left, right):
        return bool(abs(left-right) <= numerics["atol"] + numerics["rtol"]*abs(right))

    for dimension in settings["dimension_controls"]:
        for radius in settings["effective_radii"]:
            guard()
            curvature = -1/radius**2
            metric, _, h, euler = maximally_symmetric_tensors(dimension, curvature)
            expected_h = -.5*math.prod(range(dimension-4, dimension))*curvature**2*metric
            expected_euler = math.prod(range(dimension-3, dimension+1))*curvature**2
            error = float(np.max(np.abs(h-expected_h)))
            dimension_rows.append({"bulk_dimension": dimension, "radius": radius,
                "euler_density": euler, "expected_euler_density": expected_euler,
                "max_H_tensor_error": error, "max_H_component": float(np.max(np.abs(h))),
                "gate_dimension_contractions": error < numerics["curvature_atol"] and close(euler, expected_euler)})

    for coupling in settings["couplings"]:
        for radius in settings["effective_radii"]:
            for central_c in settings["central_charges_c"]:
                guard()
                model = matched_model(coupling, radius, central_c)
                root, x = model["f_inf"], model["x_lambda_f"]
                metric, einstein, h, _ = maximally_symmetric_tensors(5, -1/radius**2)
                vacuum_eom = einstein - 6/model["bare_radius"]**2*metric + coupling*model["bare_radius"]**2*h/2
                tensor_error = float(np.max(np.abs(vacuum_eom)))
                n = model["normalization_N"]
                jacobian = np.array([[1-2*x, -2*n], [1-6*x, -6*n]])
                numerical_jacobian = np.column_stack([
                    np.imag(charge_pair(n + 1j*numerics["complex_step"], x))/numerics["complex_step"],
                    np.imag(charge_pair(n, x + 1j*numerics["complex_step"]))/numerics["complex_step"]])
                row = {**model, "vacuum_polynomial_residual": 1-root+coupling*root**2,
                    "vacuum_tensor_error": tensor_error,
                    "c_only_rank": int(np.linalg.matrix_rank(jacobian[:1], tol=numerics["rank_absolute_tolerance"])),
                    "c_and_a_rank": int(np.linalg.matrix_rank(jacobian, tol=numerics["rank_absolute_tolerance"])),
                    "recovered_coupling": coupling_from_ratio(model["a_over_c"]),
                    "gate_vacuum_polynomial": close(1-root+coupling*root**2, 0),
                    "gate_vacuum_tensor": tensor_error <= numerics["curvature_atol"],
                    "gate_matched_c": close(model["c"], central_c),
                    "gate_matched_linear_coefficient": close(model["kinetic_over_ellP_cubed"], central_c/(math.pi**2*radius**3)),
                    "gate_kinetic_derivative": close(model["kinetic_prefactor"], -(2*coupling*root-1)),
                    "gate_sphere_density": close(sphere_prefactor(model), 8*model["a"]),
                    "gate_inverse_ratio": close(coupling_from_ratio(model["a_over_c"]), coupling),
                    "gate_flux_necessary": min(flux_factors(model["t2"])) >= -numerics["atol"],
                    "gate_flux_ratio_identity": close(model["t2"], 6*(1-model["a_over_c"])),
                    "gate_jacobian": bool(np.allclose(jacobian, numerical_jacobian, rtol=numerics["rtol"], atol=numerics["atol"])) and close(np.linalg.det(jacobian), -4*n)}
                model_rows.append(row)
                values = []
                for cutoff in settings["cutoff_ratios"]:
                    value, error, evaluations = sphere_integral_subtracted(cutoff, numerics)
                    values.append((cutoff, value, error, evaluations))
                for first, second in zip(values, values[1:]):
                    c1, v1, _, _ = first
                    c2, v2, error, evaluations = second
                    slope = sphere_prefactor(model) * (v2-v1)/math.log(c1/c2)
                    expected = -4*model["a"]
                    entropy_rows.append({"coupling": coupling, "radius": radius, "central_c": central_c,
                        "cutoff_first": c1, "cutoff_second": c2,
                        "subtracted_integral": v2,
                        "quad_error_estimate_not_bound": error, "quad_evaluations": evaluations,
                        "slope_numeric": slope, "log_coefficient_limit": expected,
                        "slope_relative_error": (slope-expected)/expected,
                        "gate_subtracted_integral": close(v2, sphere_integral_subtracted_exact(c2)),
                        "gate_log_coefficient_limit": abs(slope/expected-1) <= numerics["log_slope_rtol"]})

    gates = {}
    for rows in (dimension_rows, model_rows, entropy_rows):
        gates.update({key: all(row[key] for row in rows) for key in rows[0] if key.startswith("gate_")})
    gates["dimension_3_and_4_local_GB_zero"] = all(row["max_H_component"] <= numerics["curvature_atol"] for row in dimension_rows if row["bulk_dimension"] <= 4)
    gates["c_only_rank_one"] = all(row["c_only_rank"] == 1 for row in model_rows)
    gates["c_plus_a_rank_two"] = all(row["c_and_a_rank"] == 2 for row in model_rows)
    nonzero = [row for row in model_rows if row["coupling"] != 0]
    gates["entropy_separates_nonzero_GB"] = all(not close(row["a_over_c"], 1) for row in nonzero)
    gates["untuned_planck_normalization_rejected"] = all(not close(row["target_c"]*row["kinetic_prefactor"], row["target_c"]) for row in nonzero)
    controls = []
    for coupling in settings["rejected_flux_couplings"]:
        model = matched_model(coupling, 1, 100)
        controls.append({"coupling": coupling, "min_energy_flux": float(min(flux_factors(model["t2"]))),
                         "positive_kinetic_prefactor": model["kinetic_prefactor"] > 0})
    gates["positive_kinetic_alone_insufficient"] = all(row["positive_kinetic_prefactor"] and row["min_energy_flux"] < 0 for row in controls)
    wrong_root = (1+math.sqrt(1-4*.05))/(2*.05)
    gates["wrong_root_has_negative_kinetic"] = (1-2*.05*wrong_root) < 0
    return model_rows, entropy_rows, dimension_rows, gates, controls, time.monotonic()-start


def plot_results(models, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    rows = [row for row in models if row["effective_radius"] == models[0]["effective_radius"]
            and row["target_c"] == models[0]["target_c"]]
    coupling = [row["coupling"] for row in rows]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), constrained_layout=True)
    axes[0].plot(coupling, [row["c"]/row["target_c"] for row in rows], color="#007f73", marker="o", label="c / target c (matched)")
    axes[0].plot(coupling, [row["a"]/row["target_c"] for row in rows], color="#ad3854", marker="s", label="a / target c")
    axes[0].set_title("Same linear normalization, different entropy")
    axes[0].set_ylabel("Central charge / matched c")
    for field, color, label in (("tensor_flux", "#ad3854", "tensor"), ("vector_flux", "#545454", "vector"), ("scalar_flux", "#007f73", "scalar")):
        axes[1].plot(coupling, [row[field] for row in rows], color=color, marker="o", label=label)
    axes[1].set_title("Necessary energy-flux screens only")
    axes[1].set_ylabel("Normalized flux factor")
    axes[1].axhline(0, color="#444444", linewidth=.7)
    for axis in axes:
        axis.set_xlabel("Gauss-Bonnet coupling lambda")
        axis.grid(alpha=.2)
        axis.legend(frameon=False, fontsize=8)
    fig.savefig(output, dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch-sources", action="store_true", help="Acquire only the four pinned papers; do not run numerical checks")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    verify_dependencies(config)
    sources = source_records(config, fetch=args.fetch_sources, raw=RAW)
    if args.fetch_sources:
        print(json.dumps({"sources": sources, "stored_pdf_bytes": sum(row["bytes"] for row in sources)}, indent=2))
        return
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output = ROOT / f"data/derived/geometry-bridge-v1/nonuniqueness_{stamp}"
    output.mkdir(parents=True, exist_ok=False)
    summary = {"status": "RUNNING", "created_utc": stamp, "configuration": config,
               "config_sha256": digest(CONFIG.read_bytes()), "script_sha256": digest(Path(__file__).read_bytes()),
               "evidence_class": "synthetic_control", "sources": sources}
    summary_path = output / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    try:
        models, entropy_rows, dimensions, gates, controls, elapsed = run_checks(config)
        for name, rows in (("matched_models", models), ("entropy_log", entropy_rows), ("dimensions", dimensions)):
            with (output / f"{name}.csv").open("x", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
        plot_results(models, output / "nonuniqueness.png")
        shutil.copy2(CONFIG, output / CONFIG.name)
        shutil.copy2(Path(__file__), output / Path(__file__).name)
        for relative in config["dependencies"]:
            destination = output / "dependencies" / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, destination)
        summary.update({"status": "PASS_KNOWN_NONUNIQUENESS_AUDIT" if all(gates.values()) else "FAIL_AUDIT",
            "python": sys.version, "numpy": np.__version__, "scipy": scipy.__version__, "workers": 1,
            "numerical_wall_seconds": elapsed, "case_counts": {"models": len(models), "entropy_slopes": len(entropy_rows), "dimension_controls": len(dimensions)},
            "gates": gates, "negative_controls": controls,
            "max_vacuum_tensor_error": max(row["vacuum_tensor_error"] for row in models),
            "max_log_slope_relative_error": max(abs(row["slope_relative_error"]) for row in entropy_rows),
            "stored_pdf_bytes": sum(row["bytes"] for row in sources),
            "limitations": [
                "This is AdS5/CFT4, not the previous AdS3 model or a direct model of our universe.",
                "Linear-operator equivalence and central-charge dictionary are sourced inputs; only coefficients and constant-curvature tensors are independently checked here.",
                "a/c distinguishes the specified Einstein/GB family, not arbitrary higher-curvature theories or microscopic quantum models.",
                "The sphere calculation checks a known vacuum entropy coefficient, not a microscopic density matrix or a complete finite-cutoff entropy.",
                "Energy-flux and kinetic tests are necessary screens, not proof of a unitary UV completion or general causality/stability.",
                "No second-order Lovelock theorem replication, astronomical observation, fitting, holdout inspection or final-theory discovery."]})
        summary_path.write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n")
    except Exception as error:
        summary.update({"status": "ERROR", "error_type": type(error).__name__, "error": str(error)})
        summary_path.write_text(json.dumps(summary, indent=2) + "\n")
        raise
    files = sorted(path for path in output.rglob("*") if path.is_file())
    (output / "SHA256SUMS").write_text("".join(f"{digest(path.read_bytes())}  {path.relative_to(output)}\n" for path in files))
    print(json.dumps({"path": str(output), **{key: summary[key] for key in ("status", "case_counts", "gates", "max_vacuum_tensor_error", "max_log_slope_relative_error", "numerical_wall_seconds")}}, indent=2))
    if not all(gates.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
