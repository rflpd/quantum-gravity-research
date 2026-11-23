#!/usr/bin/env python3
"""Reproduce a single-interval AdS3/CFT2 benchmark, not an observational fit."""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import sys
import time
from urllib.request import Request, urlopen

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
import scipy
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config/geometry_bridge_benchmark_v1.json"
PROTOCOL = ROOT / "config/physics_bridge_protocol_v1.json"
RAW = ROOT / "data/raw/physics-bridge-references/geometry-bridge-v1"
SCHEMES = ("boundary_anchored", "cutoff_endpoints")


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def positive(value, name):
    if isinstance(value, bool):
        raise ValueError(f"{name} must be finite and positive")
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and positive")
    return value


def path_parameters(ell, epsilon, radius, scheme):
    ell = positive(ell, "interval length")
    epsilon = positive(epsilon, "cutoff")
    radius = positive(radius, "AdS radius")
    if scheme == "boundary_anchored":
        circle = ell / 2
        if epsilon >= circle:
            raise ValueError("Boundary-anchored cutoff must lie below the turning point")
        angle = math.asin(epsilon / circle)
        width = 2 * math.sqrt((circle - epsilon) * (circle + epsilon))
    elif scheme == "cutoff_endpoints":
        circle = math.hypot(ell / 2, epsilon)
        angle = math.atan2(epsilon, ell / 2)
        width = ell
    else:
        raise ValueError("Unknown cutoff convention")
    return circle, angle, width, radius


def exact_length(ell, epsilon, radius, scheme):
    path_parameters(ell, epsilon, radius, scheme)
    ratio = ell / (2 * epsilon)
    function = math.acosh if scheme == "boundary_anchored" else math.asinh
    return 2 * radius * function(ratio)


def numerical_length(ell, epsilon, radius, scheme, numerics):
    circle, lower, _, radius = path_parameters(ell, epsilon, radius, scheme)

    def line_element(angle):
        z = circle * math.sin(angle)
        dx = -circle * math.sin(angle)
        dz = circle * math.cos(angle)
        return radius * math.hypot(dx, dz) / z

    result = quad(line_element, lower, math.pi / 2,
                  epsabs=numerics["quad_epsabs_per_radius"] * radius / 2,
                  epsrel=numerics["quad_epsrel"], limit=numerics["quad_limit"],
                  full_output=1)
    if len(result) != 3:
        raise RuntimeError(f"Quadrature did not converge: {result[3]}")
    value, error, info = result
    if not math.isfinite(value) or not math.isfinite(error):
        raise RuntimeError("Nonfinite quadrature result")
    return 2 * value, 2 * error, info["neval"]


def leading_length(ell, epsilon, radius):
    return 2 * positive(radius, "AdS radius") * math.log(
        positive(ell, "interval length") / positive(epsilon, "cutoff"))


def cutoff_correction(ell, epsilon, radius, scheme):
    path_parameters(ell, epsilon, radius, scheme)
    ratio = epsilon / ell
    sign = -1 if scheme == "boundary_anchored" else 1
    # Rationalization preserves the small O((epsilon/ell)^2) difference.
    increment = sign * 2 * ratio**2 / (1 + math.sqrt(1 + sign * 4 * ratio**2))
    return 2 * radius * math.log1p(increment)


def cft_universal_entropy(ell, epsilon, central_charge):
    return positive(central_charge, "central charge") / 3 * math.log(
        positive(ell, "interval length") / positive(epsilon, "cutoff"))


def replica_log_moment(n, ell, epsilon, central_charge):
    n = complex(n)
    if not math.isfinite(n.real) or not math.isfinite(n.imag) or n.real <= 0:
        raise ValueError("Replica index must have positive real part and be finite")
    central_charge = positive(central_charge, "central charge")
    logarithm = math.log(positive(ell, "interval length") / positive(epsilon, "cutoff"))
    # Universal single-interval contribution only; the nonuniversal C_n is omitted.
    return -central_charge / 6 * (n - 1 / n) * logarithm


def replica_entropy(ell, epsilon, central_charge, step):
    step = positive(step, "complex derivative step")
    return -replica_log_moment(1 + 1j * step, ell, epsilon, central_charge).imag / step


def check_budget(config, free_bytes):
    protocol = json.loads(PROTOCOL.read_text())
    if digest(PROTOCOL.read_bytes()) != config["protocol_sha256"]:
        raise ValueError("Frozen parent protocol hash mismatch")
    resources = config["resources"]
    maximum = resources["new_stored_source_bytes_max"]
    cumulative = (resources["previous_counted_acquisition_bytes"]
                  + resources["additional_metadata_reserve_bytes"] + maximum)
    if cumulative > protocol["resources"]["additional_data_bytes_max"]:
        raise ValueError("Cumulative source acquisition allowance exceeded")
    if free_bytes - maximum < protocol["resources"]["free_disk_bytes_min"]:
        raise ValueError("Source acquisition would breach disk reserve")


def validate_pdf(payload, maximum):
    if len(payload) > maximum or not payload.startswith(b"%PDF-"):
        raise ValueError("Expected a PDF within the declared size ceiling")


def source_records(config, fetch=False, raw=RAW):
    check_budget(config, shutil.disk_usage(ROOT).free)
    raw = Path(raw)
    records = []
    total = 0
    for item in config["sources"]:
        path = raw / item["name"]
        receipt_path = path.with_suffix(path.suffix + ".receipt.json")
        if not path.exists():
            if not fetch:
                raise FileNotFoundError(f"Missing pinned source: {path}; use --fetch-sources")
            if receipt_path.exists():
                raise ValueError("Orphaned receipt: restore its matching payload explicitly")
            allowance = min(item["maximum_bytes"],
                            config["resources"]["new_stored_source_bytes_max"] - total)
            with urlopen(Request(item["url"], headers={"User-Agent": "local-geometry-audit"}),
                         timeout=30) as response:
                payload = response.read(allowance + 1)
                final_url = response.geturl()
            validate_pdf(payload, allowance)
            receipt = {"url": item["url"], "resolved_url": final_url,
                       "arxiv_version": item["arxiv_version"], "bytes": len(payload),
                       "sha256": digest(payload),
                       "retrieved_utc": datetime.now(timezone.utc).isoformat(),
                       "integrity": "Local first-retrieval content hash, not publisher attestation"}
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(payload)
            with receipt_path.open("x") as stream:
                json.dump(receipt, stream, indent=2)
                stream.write("\n")
        payload = path.read_bytes()
        validate_pdf(payload, item["maximum_bytes"])
        receipt = json.loads(receipt_path.read_text())
        if (receipt["url"] != item["url"] or receipt["arxiv_version"] != item["arxiv_version"]
                or receipt["bytes"] != len(payload) or receipt["sha256"] != digest(payload)):
            raise ValueError("Pinned source receipt mismatch")
        total += len(payload)
        if total > config["resources"]["new_stored_source_bytes_max"]:
            raise ValueError("Source subset exceeds total allowance")
        records.append({"path": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT)
                        else str(path), **receipt})
    return records


def run_cases(config):
    start = time.monotonic()
    geometry, numerics = config["geometry"], config["numerics"]
    ell = geometry["interval_length"]
    rows = []
    for radius in geometry["ads_radii"]:
        for central_charge in geometry["central_charges"]:
            newton = 3 * radius / (2 * central_charge)
            for ratio in geometry["cutoff_ratios"]:
                epsilon = ratio * ell
                for scheme in geometry["regulators"]:
                    if time.monotonic() - start > config["resources"]["numerical_wall_seconds_max"]:
                        raise TimeoutError("Numerical batch budget exceeded")
                    exact = exact_length(ell, epsilon, radius, scheme)
                    numeric, error, evaluations = numerical_length(ell, epsilon, radius, scheme, numerics)
                    leading = leading_length(ell, epsilon, radius)
                    correction = cutoff_correction(ell, epsilon, radius, scheme)
                    cft = cft_universal_entropy(ell, epsilon, central_charge)
                    replica = replica_entropy(ell, epsilon, central_charge, numerics["replica_complex_step"])
                    tolerance = numerics["length_atol_per_radius"] * radius + numerics["length_rtol"] * abs(exact)
                    _, _, width, _ = path_parameters(ell, epsilon, radius, scheme)
                    endpoint_distance = 2 * radius * math.asinh(width / (2 * epsilon))
                    rows.append({"regulator": scheme, "ads_radius": radius,
                        "central_charge": central_charge, "G3_from_assumed_dictionary": newton,
                        "interval_length": ell, "epsilon": epsilon, "epsilon_over_ell": ratio,
                        "actual_cutoff_endpoint_separation": width,
                        "length_exact": exact, "length_quadrature": numeric,
                        "quadrature_error_estimate_not_bound": error, "quadrature_evaluations": evaluations,
                        "length_residual": numeric - exact, "length_leading_log": leading,
                        "length_cutoff_correction": correction,
                        "entropy_bulk_regulated": numeric / (4 * newton),
                        "entropy_cft_universal_log_only": cft, "entropy_replica_derivative": replica,
                        "relative_regulated_entropy_minus_cft": (numeric / (4 * newton) - cft) / cft,
                        "gate_quadrature": abs(numeric - exact) <= tolerance,
                        "gate_endpoint_identity": abs(endpoint_distance - exact) <= tolerance,
                        "gate_cutoff_formula": abs(exact - leading - correction) <= tolerance,
                        "gate_replica_derivative": abs(replica - cft) <= numerics["replica_rtol"] * abs(cft),
                        "gate_dictionary_coefficient": abs(leading / (4 * newton) - cft) <= 1e-12 * abs(cft)})
    controls = {}
    for scheme, sign in zip(SCHEMES, (-1, 1)):
        first = cutoff_correction(1., .001, 1., scheme)
        doubled = cutoff_correction(1., .002, 1., scheme)
        controls[f"{scheme}_leading_correction_over_expected"] = first / (sign * 2e-6)
        controls[f"{scheme}_epsilon_doubling_ratio"] = doubled / first
        controls[f"{scheme}_scaling_pass"] = bool(
            abs(first / (sign * 2e-6) - 1) <= numerics["cutoff_scaling_rtol"]
            and abs(doubled / first / 4 - 1) <= numerics["cutoff_scaling_rtol"])
    tiny = next(row for row in rows if row["epsilon_over_ell"] == min(geometry["cutoff_ratios"]))
    wrong_entropy = tiny["length_quadrature"] / tiny["G3_from_assumed_dictionary"]
    controls["missing_factor_four_relative_error"] = abs(wrong_entropy / tiny["entropy_cft_universal_log_only"] - 1)
    controls["missing_factor_four_rejected"] = controls["missing_factor_four_relative_error"] > .5
    a = exact_length(1., .2, 1., "boundary_anchored")
    b = exact_length(1., .2, 1., "cutoff_endpoints")
    controls["mismatched_regulators_relative_error"] = abs(b / a - 1)
    controls["mismatched_regulators_rejected"] = abs(b - a) > (numerics["length_atol_per_radius"] + numerics["length_rtol"] * abs(a))
    return rows, controls, time.monotonic() - start


def plot_results(rows, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    selected = [row for row in rows if row["ads_radius"] == rows[0]["ads_radius"]
                and row["central_charge"] == rows[0]["central_charge"]]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), constrained_layout=True)
    for scheme, color in zip(SCHEMES, ("#007f73", "#ad3854")):
        subset = [row for row in selected if row["regulator"] == scheme]
        x = [row["epsilon_over_ell"] for row in subset]
        axes[0].plot(x, [row["length_exact"] / row["ads_radius"] for row in subset],
                     color=color, label=scheme.replace("_", " "))
        axes[0].scatter(x, [row["length_quadrature"] / row["ads_radius"] for row in subset],
                        color=color, marker="x", s=30)
        axes[1].plot(x, [100 * row["relative_regulated_entropy_minus_cft"] for row in subset],
                     color=color, marker="o")
    for axis in axes:
        axis.set_xscale("log")
        axis.set_xlabel("Cutoff / specified interval length")
        axis.grid(alpha=.2)
    axes[0].set_ylabel("Geodesic length / AdS radius")
    axes[0].set_title("Exact curves; quadrature crosses")
    axes[0].legend(frameon=False, fontsize=8)
    axes[1].axhline(0, color="#454545", linewidth=.7)
    axes[1].set_ylabel("Regulated entropy minus leading CFT term (%)")
    axes[1].set_title("Finite-cutoff effects, not new physics")
    fig.savefig(output, dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch-sources", action="store_true", help="Acquire only the four pinned PDFs; do not run the benchmark")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    sources = source_records(config, fetch=args.fetch_sources)
    if args.fetch_sources:
        print(json.dumps({"sources": sources, "stored_pdf_bytes": sum(row["bytes"] for row in sources)}, indent=2))
        return
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output = ROOT / f"data/derived/geometry-bridge-v1/benchmark_{stamp}"
    output.mkdir(parents=True, exist_ok=False)
    initial = {"status": "RUNNING", "config_sha256": digest(CONFIG.read_bytes()),
               "script_sha256": digest(Path(__file__).read_bytes()), "sources": sources}
    (output / "summary.json").write_text(json.dumps(initial, indent=2) + "\n")
    try:
        rows, controls, elapsed = run_cases(config)
        gates = {key: all(row[key] for row in rows) for key in rows[0] if key.startswith("gate_")}
        gates.update({key: value for key, value in controls.items() if key.endswith(("_pass", "_rejected"))})
        passed = all(gates.values())
        with (output / "cases.csv").open("x", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        plot_results(rows, output / "benchmark.png")
        shutil.copy2(CONFIG, output / CONFIG.name)
        shutil.copy2(Path(__file__), output / Path(__file__).name)
        summary = {**initial, "status": "PASS_KNOWN_BENCHMARK" if passed else "FAIL_BENCHMARK",
            "created_utc": stamp, "evidence_class": "synthetic_control",
            "configuration": config, "protocol_sha256": digest(PROTOCOL.read_bytes()),
            "python": sys.version, "numpy": np.__version__, "scipy": scipy.__version__,
            "workers": 1, "numerical_wall_seconds": elapsed, "cases": len(rows),
            "stored_pdf_bytes": sum(row["bytes"] for row in sources), "gates": gates,
            "controls": controls,
            "max_absolute_length_residual": max(abs(row["length_residual"]) for row in rows),
            "max_relative_length_residual": max(abs(row["length_residual"] / row["length_exact"]) for row in rows),
            "limitations": [
                "The CFT result is a universal analytic formula, not a microscopic density-matrix calculation.",
                "Replica differentiation omits the scheme-dependent normalization C_n and entropy constant.",
                "The central-charge/Newton-constant dictionary and RT rule are inputs, not inferred results.",
                "Quadrature independently evaluates an analytically derived geodesic, not a full gravity solver.",
                "Finite-cutoff differences are regulator effects, not measured or quantum-gravity corrections.",
                "This is one vacuum interval and a static spatial slice, not full spacetime reconstruction.",
                "No observation, new particle, quantum-gravity detection, or theory-of-everything claim."]}
        (output / "summary.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n")
    except Exception as error:
        (output / "summary.json").write_text(json.dumps({**initial, "status": "ERROR",
            "error_type": type(error).__name__, "error": str(error)}, indent=2) + "\n")
        raise
    files = sorted(path for path in output.iterdir() if path.is_file())
    (output / "SHA256SUMS").write_text("".join(f"{digest(path.read_bytes())}  {path.name}\n" for path in files))
    print(json.dumps({"path": str(output), "status": summary["status"], "cases": len(rows),
                      "gates": gates, "controls": controls,
                      "max_relative_length_residual": summary["max_relative_length_residual"],
                      "numerical_wall_seconds": elapsed}, indent=2))
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
