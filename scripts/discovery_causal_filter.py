#!/usr/bin/env python3
"""Bounded synthetic causal-filter audit; no observations or metric fits."""

import argparse
import csv
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import resource
import shutil
import signal
import sys
import time

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
import scipy
from scipy.integrate import quad, quad_vec

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config/discovery_causal_filter_execution_v1.json"
OUTPUT = ROOT / "data/derived/discovery-filter-v1"
PROPOSAL_HASH = "b9da7c69c9a54bcff010ddb3ffbf854dd3b15f0d174139e697dfc7de749b566c"
TAILS = ("zero", "oracle_truth_tail")


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def write_json(path, value):
    with Path(path).open("w") as stream:
        json.dump(value, stream, indent=2, allow_nan=False)
        stream.write("\n")


def load_configuration(path=CONFIG):
    execution = json.loads(Path(path).read_text())
    payload = (ROOT / execution["proposal"]).read_bytes()
    if execution["proposal_sha256"] != PROPOSAL_HASH or digest(payload) != PROPOSAL_HASH:
        raise ValueError("Frozen proposal changed")
    proposal = json.loads(payload)
    for name, expected in proposal["dependencies"].items():
        if digest((ROOT / name).read_bytes()) != expected:
            raise ValueError(f"Frozen dependency changed: {name}")
    protocol = ROOT / "config/physics_bridge_protocol_v1.json"
    if digest(protocol.read_bytes()) != proposal["protocol_sha256"]:
        raise ValueError("Parent protocol changed")
    return execution, proposal


def cell_grid(width, count):
    if (isinstance(width, bool) or not np.isfinite(width) or width <= 0
            or type(count) is not int or count < 3 or count % 2 == 0):
        raise ValueError("Expected positive window and odd grid count >=3")
    return (2 * float(width) / count) * (np.arange(count) - (count - 1) / 2)


def rational_response(x, omega=1., gamma=.2):
    if not np.isfinite([omega, gamma]).all() or omega <= 0 or gamma <= 0:
        raise ValueError("Stable response requires positive frequency and damping")
    x = np.asarray(x)
    if not np.isfinite(x).all():
        raise ValueError("Nonfinite frequency")
    return 1 / (omega**2 - (x + 1j * gamma)**2)


def log_primitive(v):
    v = np.asarray(v, dtype=float)
    out = np.zeros_like(v)
    nonzero = v != 0
    out[nonzero] = v[nonzero] * (np.log(np.abs(v[nonzero])) - 1)
    return out


def finite_hilbert_matrix(width, count):
    x = cell_grid(width, count)
    distances = x[None, :] - x[:, None]
    primitive = log_primitive(distances)
    averages = np.diff(primitive, axis=1) / np.diff(x)[None, :]
    matrix = np.zeros((count, count))
    # Integration by parts cancels the two PV logarithms at every interior knot.
    matrix[:, :-1] += averages
    matrix[:, 1:] -= averages
    matrix[:, 0] -= np.log(x + width)
    matrix[:, -1] += np.log(width - x)
    return matrix / np.pi


def apply_filter(matrix, values, tail=0.):
    values = np.asarray(values, dtype=complex)
    if (values.ndim not in (1, 2) or matrix.shape != (values.shape[0], values.shape[0])
            or not np.isfinite(matrix).all() or not np.isfinite(values).all()
            or not np.isfinite(tail).all()):
        raise ValueError("Invalid filter dimensions or nonfinite input")
    transformed = matrix @ values.real + 1j * (matrix @ values.imag)
    return .5 * (values - 1j * (transformed + tail))


def periodic_hilbert(values):
    values = np.asarray(values)
    if values.ndim != 1 or values.size % 2 == 0 or not np.isfinite(values).all():
        raise ValueError("Periodic control requires a finite odd-length vector")
    multiplier = 1j * np.sign(np.fft.fftfreq(values.size))
    return np.fft.ifft(multiplier * np.fft.fft(values))


def periodic_projection(values):
    return .5 * (values - 1j * periodic_hilbert(values))


def cell_weights(x, width, interval=None):
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or not np.array_equal(x, cell_grid(width, x.size)):
        raise ValueError("Weights require the declared cell-centred grid")
    lo, hi = (-width, width) if interval is None else interval
    if not -width <= lo < hi <= width:
        raise ValueError("Scoring interval is outside the measured window")
    half_cell = width / x.size
    return np.maximum(0., np.minimum(x + half_cell, hi) - np.maximum(x - half_cell, lo))


def norm(values, weights):
    return float(np.sqrt(np.sum(weights * np.abs(values)**2)))


def noise_vector(count, seed, sigma):
    if type(seed) is not int or not np.isfinite(sigma) or sigma < 0:
        raise ValueError("Invalid noise seed or scale")
    cell_grid(1., count)
    rng = np.random.Generator(np.random.PCG64(seed))
    half = count // 2
    real = rng.normal(0., sigma, half + 1)
    imag = rng.normal(0., sigma, half + 1)
    imag[0] = 0.
    positive = real + 1j * imag
    return np.concatenate((positive[:0:-1].conj(), positive))


def checked_quad(function, left, right, **kwargs):
    result = quad(function, left, right, full_output=1, **kwargs)
    if len(result) != 3 or not np.isfinite(result[:2]).all():
        raise ArithmeticError(f"Quadrature failed: {result[3:]}")
    return result[0], result[1], result[2]["neval"]


def full_line_hilbert(function, x, split, atol, rtol, limit):
    if not abs(x) < split:
        raise ValueError("PV point must lie inside the finite integration split")
    value = error = 0.
    evaluations = 0
    for left, right, kwargs in (
        (-split, split, {"weight": "cauchy", "wvar": x}),
        (-np.inf, -split, {}), (split, np.inf, {})
    ):
        integrand = function if kwargs else lambda u: function(u) / (u - x)
        part, err, calls = checked_quad(integrand, left, right, epsabs=atol * np.pi / 3,
                                        epsrel=rtol, limit=limit, **kwargs)
        value += part
        error += err
        evaluations += calls
    return value / np.pi, error / np.pi, evaluations


def direct_piecewise_pv(x, values, width, index, atol, rtol, limit):
    point, at_point = x[index], values[index]

    def subtracted(u):
        if u == point:
            return 0.
        return (np.interp(u, x, values) - at_point) / (u - point)

    value, error, _ = checked_quad(subtracted, -width, width, points=x,
                                   epsabs=atol * np.pi, epsrel=rtol, limit=limit)
    value += at_point * np.log((width - point) / (width + point))
    return value / np.pi, error / np.pi


def oracle_tail(x, width, proposal, execution):
    domain, gates = proposal["physical_domain"], proposal["gates"]
    controls = execution["control_parameters"]
    value = np.zeros(x.size, dtype=complex)
    error = 0.
    evaluations = 0
    for left, right in ((-np.inf, -width), (width, np.inf)):
        part, err, info = quad_vec(
            lambda u: rational_response(u, domain["omega0"], domain["gamma"]) / (u - x),
            left, right, epsabs=gates["full_line_quadrature_atol"] * np.pi / 2,
            epsrel=gates["full_line_quadrature_rtol"], norm="max", workers=1,
            cache_size=controls["quad_vec_cache_bytes"], limit=controls["quad_limit"],
            full_output=True)
        if not info.success or not np.isfinite(part).all():
            raise ArithmeticError(f"Oracle tail integration failed: {info.message}")
        value += part
        error += err
        evaluations += info.neval
    return value / np.pi, error / np.pi, evaluations


def run_controls(proposal, execution):
    controls, gates = execution["control_parameters"], proposal["gates"]
    rows = []

    def check(name, actual, expected, kind="ideal", **extra):
        prefix = "full_line_quadrature" if kind == "quadrature" else "ideal_control"
        residual = float(np.max(np.abs(np.asarray(actual) - expected)))
        scale = float(np.max(np.abs(expected)))
        tolerance = gates[prefix + "_atol"] + gates[prefix + "_rtol"] * scale
        rows.append({"name": name, "residual": residual, "tolerance": tolerance,
                     "pass": residual <= tolerance, **extra})

    for omega, gamma in ((1., .2), (1.7, .3)):
        for x in controls["full_line_points"]:
            exact = rational_response(x, omega, gamma)
            for component, expected in (("real", -exact.imag), ("imag", exact.real)):
                value, error, calls = full_line_hilbert(
                    lambda u: float(getattr(rational_response(u, omega, gamma), component)),
                    x, controls["full_line_integration_split"],
                    gates["full_line_quadrature_atol"], gates["full_line_quadrature_rtol"],
                    controls["quad_limit"])
                check("full_line_causal_pair", value, expected, "quadrature", omega=omega,
                      gamma=gamma, x=x, component=component, error_estimate=error, evaluations=calls)

    n, width = controls["finite_pv_grid_points"], controls["finite_pv_half_width"]
    x, matrix = cell_grid(width, n), finite_hilbert_matrix(width, n)
    check("finite_constant_exact", matrix @ np.ones(n), np.log((width - x) / (width + x)) / np.pi)
    check("finite_parity", matrix[::-1, ::-1], -matrix)
    for label, values in (("ramp", x), ("smooth", np.cos(x) + .3 * np.sin(2 * x))):
        for index in controls["finite_pv_indices"]:
            expected, error = direct_piecewise_pv(x, values, width, index,
                gates["ideal_control_atol"], gates["ideal_control_rtol"], controls["quad_limit"])
            check("piecewise_vs_independent_quad", matrix[index] @ values, expected,
                  function=label, index=index, error_estimate=error)

    n = controls["periodic_points"]
    theta = 2 * np.pi * np.arange(n) / n
    check("periodic_cos_sign", periodic_hilbert(np.cos(3 * theta)), -np.sin(3 * theta))
    rng = np.random.Generator(np.random.PCG64(controls["periodic_seed"]))
    values = rng.normal(size=n) + 1j * rng.normal(size=n)
    mean = values.mean()
    values -= mean
    projected = periodic_projection(values)
    causal = np.exp(3j * theta) + .3 * np.exp(7j * theta)
    contaminant = .05 * np.exp(11j * theta)
    check("periodic_H_squared", periodic_hilbert(periodic_hilbert(values)), -values)
    check("periodic_projection_idempotent", periodic_projection(projected), projected)
    check("periodic_causal_retained", periodic_projection(causal), causal)
    check("periodic_causal_contaminant_retained", periodic_projection(causal + contaminant), causal + contaminant)
    check("periodic_anticausal_removed", periodic_projection(causal.conj()), np.zeros(n))
    repeated = projected.copy()
    for _ in range(49):
        repeated = periodic_projection(repeated)
    check("periodic_iteration_50_equals_1", repeated, projected)
    check("periodic_DC_excluded_explicitly", values.mean(), 0.)
    return {"rows": rows, "all_pass": all(row["pass"] for row in rows),
            "periodic_removed_mean_real": float(mean.real), "periodic_removed_mean_imag": float(mean.imag),
            "limitation": "Periodic, finite-window and full-line transforms have distinct domains"}


def make_cases(x, proposal):
    domain, sampling = proposal["physical_domain"], proposal["sampling"]
    truth = rational_response(x, domain["omega0"], domain["gamma"])
    contaminant = domain["coherent_contaminant_amplitude"] * rational_response(
        x, domain["omega1"], domain["gamma1"])
    labels = [("zero", None), ("causal", None), ("anticausal", None)]
    cases = [truth, truth + contaminant, truth + contaminant.conj()]
    for seed in sampling["independent_noise_seeds"]:
        labels.append(("measurement", seed))
        cases.append(truth + noise_vector(x.size, seed, sampling["noise_sigma_absolute_per_component"]))
    return truth, labels, np.stack(cases, axis=1)


def metric_rows(x, width, truth, labels, initial, snapshots, proposal):
    rows = []
    full = cell_weights(x, width)
    central = cell_weights(x, width, proposal["sampling"]["central_scoring_interval"])
    per_tail = len(labels)
    for tail_index, tail in enumerate(TAILS):
        for case_index, (noise, seed) in enumerate(labels):
            column = tail_index * per_tail + case_index
            input_error = initial[:, case_index] - truth
            for iteration, values in snapshots.items():
                output = values[:, column]
                residual = output - truth
                difference_from_zero = output - values[:, tail_index * per_tail]
                input_size = norm(input_error, full)
                row = {"width": width, "grid_points": x.size, "tail": tail,
                       "noise": noise, "seed": seed, "iteration": iteration,
                       "full_relative_error": norm(residual, full) / norm(truth, full),
                       "central_relative_error": norm(residual, central) / norm(truth, central),
                       "full_absolute_error": norm(residual, full),
                       "full_change_from_input": norm(output - initial[:, case_index], full),
                       "parity_max_error": float(np.max(np.abs(output[::-1] - output.conj()))),
                       "contaminant_gain": (float(np.real(np.sum(full * input_error.conj() * difference_from_zero)))
                                            / input_size**2) if input_size else None,
                       "contaminant_relative_change": norm(difference_from_zero - input_error, full) / input_size if input_size else None}
                rows.append(row)
    return rows


def directory_bytes(path):
    return sum(item.stat().st_size for item in Path(path).rglob("*") if item.is_file())


def previous_seconds(root):
    total = 0.
    for path in sorted(Path(root).glob("run_*/summary.json")):
        item = json.loads(path.read_text())
        charge = item["allocated_seconds"] if item["status"] == "RUNNING" else item["experiment_wall_seconds"]
        if not math.isfinite(charge) or charge < 0:
            raise ValueError("Invalid prior run accounting")
        total += charge
    return total


def resource_guard(proposal, root, started, remaining):
    resources = proposal["resources"]
    if time.monotonic() - started >= remaining:
        raise TimeoutError("Aggregate numerical experiment budget exhausted")
    if directory_bytes(root) > resources["output_bytes_max"]:
        raise RuntimeError("Aggregate output budget exceeded; preserve existing output")
    if shutil.disk_usage(ROOT).free < resources["free_disk_bytes_min"]:
        raise RuntimeError("Free disk reserve reached")


def selected_metrics(rows, proposal):
    selected = []
    finest = max(proposal["sampling"]["grid_points"])
    for width in proposal["sampling"]["window_half_widths"]:
        for tail in TAILS:
            group = [r for r in rows if r["grid_points"] == finest and r["width"] == width and r["tail"] == tail]
            record = {"width": width, "grid_points": finest, "tail": tail, "iterations": {}}
            for iteration in (0, 1, 50):
                point = [r for r in group if r["iteration"] == iteration]
                noise = [r for r in point if r["noise"] == "measurement"]
                zero = next(r for r in point if r["noise"] == "zero")
                causal = next(r for r in point if r["noise"] == "causal")
                errors = [r["full_relative_error"] for r in noise]
                record["iterations"][str(iteration)] = {
                    "noiseless_full_relative_error": zero["full_relative_error"],
                    "noiseless_central_relative_error": zero["central_relative_error"],
                    "noise_full_relative_error_mean": float(np.mean(errors)),
                    "noise_full_relative_error_min": min(errors),
                    "noise_full_relative_error_max": max(errors),
                    "noise_central_relative_error_mean": float(np.mean([r["central_relative_error"] for r in noise])),
                    "causal_contaminant_gain": causal["contaminant_gain"]}
            selected.append(record)
    return selected


def verify_result_bundle(source, proposal):
    source = Path(source).resolve()
    manifest = json.loads((source / "MANIFEST.json").read_text())
    for name, record in manifest.items():
        if Path(name).name != name:
            raise ValueError("Manifest member must be a local filename")
        payload = (source / name).read_bytes()
        if len(payload) != record["bytes"] or digest(payload) != record["sha256"]:
            raise ValueError(f"Manifest mismatch: {name}")
    actual = {p.name for p in source.iterdir() if p.is_file()}
    if actual != set(manifest) | {"MANIFEST.json"}:
        raise ValueError("Untracked or missing result file")
    summary = json.loads((source / "summary.json").read_text())
    if summary["status"] != "COMPLETE_SYNTHETIC_PILOT" or not summary["budget_pass"]:
        raise ValueError("Expected a completed, budget-compliant science pilot")
    if digest((source / "implementation.py").read_bytes()) != summary["implementation_sha256"]:
        raise ValueError("Implementation snapshot mismatch")
    if digest((source / "proposal.json").read_bytes()) != PROPOSAL_HASH:
        raise ValueError("Proposal snapshot mismatch")
    if digest((source / "execution_config.json").read_bytes()) != summary["execution_config_sha256"]:
        raise ValueError("Execution snapshot mismatch")
    with (source / "metrics.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    indexed = {}
    for row in rows:
        key = (float(row["width"]), int(row["grid_points"]), row["tail"], row["noise"], row["seed"], int(row["iteration"]))
        if key in indexed:
            raise ValueError("Duplicate metric key")
        indexed[key] = row
    maximum_residual = 0.
    checked = set()
    sampling = proposal["sampling"]
    expected_labels = [f"{tail}:{kind}:{seed}" for tail in TAILS
                       for kind, seed in [("zero", None), ("causal", None), ("anticausal", None)]
                       + [("measurement", seed) for seed in sampling["independent_noise_seeds"]]]
    for width in sampling["window_half_widths"]:
        for count in sampling["grid_points"]:
            with np.load(source / f"width{width:g}_n{count}.npz", allow_pickle=False) as arrays:
                x, truth = arrays["x"], arrays["truth"]
                snapshots, iterations = arrays["snapshots"], arrays["iterations"]
                labels = arrays["labels"].tolist()
            if labels != expected_labels or iterations.tolist() != sampling["iterations_recorded"]:
                raise ValueError("Stored case ordering changed")
            if snapshots.shape != (len(iterations), count, len(labels)) or not np.isfinite(snapshots).all():
                raise ValueError("Invalid response array")
            if not np.allclose(x, cell_grid(width, count), rtol=0, atol=1e-14):
                raise ValueError("Stored grid changed")
            edges = np.linspace(-width, width, count + 1)
            weights = np.diff(edges)
            central_weights = np.diff(np.clip(edges, *sampling["central_scoring_interval"]))
            per_tail = len(labels) // 2
            if not np.array_equal(snapshots[0, :, :per_tail], snapshots[0, :, per_tail:]):
                raise ValueError("Completion variants did not receive identical inputs")
            for iteration_index, iteration in enumerate(iterations):
                for column, label in enumerate(labels):
                    tail, kind, seed = label.split(":")
                    key = (width, count, tail, kind, "" if seed == "None" else seed, int(iteration))
                    row = indexed[key]
                    residual = snapshots[iteration_index, :, column] - truth
                    for name, w in (("full_relative_error", weights), ("central_relative_error", central_weights)):
                        computed = float(np.sqrt(np.dot(w, np.abs(residual)**2) / np.dot(w, np.abs(truth)**2)))
                        difference = abs(computed - float(row[name]))
                        maximum_residual = max(maximum_residual, difference)
                        if difference > 1e-12:
                            raise ArithmeticError(f"Independent stored-score mismatch: {key}, {name}")
                    checked.add(key)
    if checked != set(indexed) or len(checked) != 990 or summary["completed_histories"] != 198:
        raise ValueError("Incomplete or extra case coverage")
    controls = json.loads((source / "controls.json").read_text())
    if len(controls["rows"]) != 48 or not all(r["pass"] and r["residual"] <= r["tolerance"] for r in controls["rows"]):
        raise ValueError("Independent control evidence failed")
    comparisons = []
    for width in sampling["window_half_widths"]:
        for tail in TAILS:
            grid = max(sampling["grid_points"])
            gains = []
            for seed in sampling["independent_noise_seeds"]:
                first = indexed[(width, grid, tail, "measurement", str(seed), 1)]
                last = indexed[(width, grid, tail, "measurement", str(seed), 50)]
                gains.append(float(last["full_relative_error"]) - float(first["full_relative_error"]))
            comparisons.append({"width": width, "tail": tail, "grid_points": grid,
                                "seeds_iteration50_better_than_1": sum(value < 0 for value in gains),
                                "seeds_iteration50_worse_than_1": sum(value > 0 for value in gains),
                                "paired_error_difference_min": min(gains), "paired_error_difference_max": max(gains)})
    return {"verified_source_run": str(source), "verified_manifest_files": len(manifest),
            "verified_metric_rows": len(checked), "independently_recomputed_scores": len(checked) * 2,
            "max_absolute_score_residual": maximum_residual, "paired_seed_comparisons": comparisons,
            "limitation": "Artifact/score verification is not a second physical experiment or full solver replication"}


def make_plots(rows, out, proposal):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    finest = max(proposal["sampling"]["grid_points"])
    iterations = [1, 2, 10, 50]
    fig, axes = plt.subplots(2, 2, figsize=(12, 8), constrained_layout=True)
    colors = {"zero": "#b13e4b", "oracle_truth_tail": "#007c79"}
    for column, width in enumerate((4., 16.)):
        for tail in TAILS:
            group = [r for r in rows if r["grid_points"] == finest and r["width"] == width and r["tail"] == tail]
            means, lows, highs, bias = [], [], [], []
            for iteration in iterations:
                noise = [r["full_relative_error"] for r in group if r["noise"] == "measurement" and r["iteration"] == iteration]
                means.append(np.mean(noise))
                lows.append(min(noise))
                highs.append(max(noise))
                bias.append(next(r["full_relative_error"] for r in group if r["noise"] == "zero" and r["iteration"] == iteration))
            label = "Zero completion" if tail == "zero" else "Exact-tail oracle (extra information)"
            axes[0, column].plot(iterations, means, "o-", color=colors[tail], label=label)
            axes[0, column].fill_between(iterations, lows, highs, color=colors[tail], alpha=.15)
            axes[1, column].plot(iterations, bias, "o-", color=colors[tail], label=label)
        axes[0, column].set_title(f"Synthetic measurement noise, |frequency| < {width:g}")
        axes[1, column].set_title(f"Noiseless-input distortion, |frequency| < {width:g}")
        for axis in axes[:, column]:
            axis.set(xlabel="Filter iteration", ylabel="Full-window relative L2 error", xscale="log", yscale="log")
            axis.grid(alpha=.2)
        axes[0, column].legend(fontsize=8)
    fig.suptitle("Causal-filter pilot: error, not visual smoothness\n1025 cell centres; bands show min/max across eight noise seeds", fontsize=13)
    fig.savefig(out / "bias_and_noise.png", dpi=150)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), constrained_layout=True)
    for axis, tail in zip(axes, TAILS):
        for width in proposal["sampling"]["window_half_widths"]:
            for iteration, style in ((1, "--"), (50, "-")):
                group = sorted((r for r in rows if r["noise"] == "zero" and r["width"] == width
                                and r["tail"] == tail and r["iteration"] == iteration), key=lambda r: r["grid_points"])
                axis.plot([r["grid_points"] for r in group], [r["full_relative_error"] for r in group],
                          marker="o", linestyle=style, label=f"W={width:g}, iteration={iteration}")
        axis.set(xlabel="Cell centres", ylabel="Noiseless full-window relative L2 error",
                 yscale="log", xscale="log", title=tail.replace("_", " "))
        axis.grid(alpha=.2)
        axis.legend(fontsize=8)
    fig.suptitle("Grid refinement is distinct from expanding the measured window")
    fig.savefig(out / "refinement.png", dpi=150)
    plt.close(fig)


def experiment(proposal, execution, out, started, remaining):
    controls = run_controls(proposal, execution)
    write_json(out / "controls.json", controls)
    if not controls["all_pass"]:
        raise ArithmeticError("Independent controls failed; stress test not run")
    print(f"Independent controls passed: {len(controls['rows'])}", flush=True)
    rows, grid_records = [], []
    sampling = proposal["sampling"]
    iterations = sampling["iterations_recorded"]
    csv_path = out / "metrics.csv"
    with csv_path.open("x", newline="") as stream:
        writer = None
        for width in sampling["window_half_widths"]:
            for n in sampling["grid_points"]:
                resource_guard(proposal, OUTPUT, started, remaining)
                grid_start = time.monotonic()
                x, matrix = cell_grid(width, n), finite_hilbert_matrix(width, n)
                truth, labels, initial = make_cases(x, proposal)
                tail, tail_error, tail_calls = oracle_tail(x, width, proposal, execution)
                values = np.concatenate((initial, initial), axis=1)
                tails = np.column_stack((np.zeros((n, len(labels))), np.tile(tail[:, None], (1, len(labels)))))
                snapshots = {0: values.copy()}
                for iteration in range(1, sampling["maximum_iterations"] + 1):
                    resource_guard(proposal, OUTPUT, started, remaining)
                    values = apply_filter(matrix, values, tails)
                    if not np.isfinite(values).all():
                        raise ArithmeticError("Nonfinite iteration")
                    if iteration in iterations:
                        snapshots[iteration] = values.copy()
                current = metric_rows(x, width, truth, labels, initial, snapshots, proposal)
                if writer is None:
                    writer = csv.DictWriter(stream, fieldnames=list(current[0]))
                    writer.writeheader()
                writer.writerows(current)
                stream.flush()
                rows.extend(current)
                np.savez_compressed(out / f"width{width:g}_n{n}.npz", x=x, truth=truth,
                    iterations=np.array(iterations), snapshots=np.stack([snapshots[i] for i in iterations]),
                    labels=np.array([f"{tail_name}:{kind}:{seed}" for tail_name in TAILS for kind, seed in labels]))
                weights = cell_weights(x, width)
                grid_records.append({"width": width, "grid_points": n,
                    "completed_histories": len(labels) * len(TAILS),
                    "wall_seconds": time.monotonic() - grid_start,
                    "oracle_tail_error_estimate": tail_error, "oracle_tail_evaluations": tail_calls,
                    "finite_projection_defect_on_truth": norm(snapshots[2][:, 0] - snapshots[1][:, 0], weights) / norm(truth, weights),
                    "matrix_constant_residual": float(np.max(np.abs(matrix @ np.ones(n) - np.log((width-x)/(width+x))/np.pi)))})
                write_json(out / "grids.json", grid_records)
                print(f"Completed W={width:g}, N={n}; {len(rows)} metric rows", flush=True)
                del matrix, values, snapshots, tails
    make_plots(rows, out, proposal)
    resource_guard(proposal, OUTPUT, started, remaining)
    expected_histories = len(sampling["window_half_widths"]) * len(sampling["grid_points"]) * len(TAILS) * (3 + len(sampling["independent_noise_seeds"]))
    if len(rows) != expected_histories * len(iterations):
        raise ArithmeticError("Incomplete case matrix")
    return {"controls_pass": controls["all_pass"], "control_count": len(controls["rows"]),
            "completed_histories": expected_histories, "metric_rows": len(rows),
            "maximum_parity_residual": max(row["parity_max_error"] for row in rows),
            "selected_metrics": selected_metrics(rows, proposal)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--run", action="store_true", help="Execute the approved capped pilot")
    mode.add_argument("--verify-run", type=Path, help="Independently check a stored result bundle; counts against remaining budget")
    args = parser.parse_args()
    execution, proposal = load_configuration()
    if not args.run and args.verify_run is None:
        print("Configuration and source hashes verified. Use --run for the capped experiment.")
        return
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT / ".execution.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        previous = previous_seconds(OUTPUT)
        remaining = proposal["resources"]["numerical_wall_seconds_max"] - previous
        if remaining <= 0:
            raise RuntimeError("No aggregate experiment budget remains")
        if shutil.disk_usage(ROOT).free - proposal["resources"]["output_bytes_max"] < proposal["resources"]["free_disk_bytes_min"]:
            raise RuntimeError("Output reservation would breach disk reserve")
        if directory_bytes(OUTPUT) >= proposal["resources"]["output_bytes_max"]:
            raise RuntimeError("No aggregate output budget remains")
        created = datetime.now(timezone.utc)
        out = OUTPUT / f"run_{created.strftime('%Y%m%dT%H%M%S%fZ')}"
        out.mkdir()
        report = {"status": "RUNNING", "created_utc": created.isoformat(),
            "role": "artifact_verification" if args.verify_run is not None else "science_pilot",
            "allocated_seconds": remaining, "previous_experiment_seconds": previous,
            "proposal_sha256": PROPOSAL_HASH, "execution_config_sha256": digest(CONFIG.read_bytes()),
            "implementation_sha256": digest(Path(__file__).read_bytes()),
            "numpy_version": np.__version__, "scipy_version": scipy.__version__,
            "python_version": sys.version, "workers": 1, "inner_threads": 1,
            "interpretation": "Synthetic method audit; not a CFT/astronomical reconstruction or new physics"}
        for source, name in ((CONFIG, "execution_config.json"), (ROOT / execution["proposal"], "proposal.json"),
                             (Path(__file__), "implementation.py")):
            with (out / name).open("xb") as stream:
                stream.write(source.read_bytes())
        write_json(out / "summary.json", report)
        soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        cap = proposal["resources"]["working_memory_bytes_max"]
        if hard != resource.RLIM_INFINITY:
            cap = min(cap, hard)
        resource.setrlimit(resource.RLIMIT_AS, (cap, hard))

        def alarm_handler(signum, frame):
            raise TimeoutError("Aggregate numerical experiment time limit reached")

        signal.signal(signal.SIGALRM, alarm_handler)
        started = time.monotonic()
        signal.setitimer(signal.ITIMER_REAL, remaining)
        failure = None
        try:
            if args.verify_run is None:
                report.update(experiment(proposal, execution, out, started, remaining))
                report["status"] = "COMPLETE_SYNTHETIC_PILOT"
            else:
                report.update(verify_result_bundle(args.verify_run, proposal))
                resource_guard(proposal, OUTPUT, started, remaining)
                report["status"] = "COMPLETE_ARTIFACT_VERIFICATION"
        except Exception as error:
            report["status"] = "FAILED_PRESERVED"
            report["failure"] = f"{type(error).__name__}: {error}"
            failure = error
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            report["experiment_wall_seconds"] = time.monotonic() - started
            report["aggregate_experiment_seconds"] = previous + report["experiment_wall_seconds"]
            report["peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
            report["address_space_limit_bytes"] = cap
            report["free_disk_bytes_after"] = shutil.disk_usage(ROOT).free
            report["budget_pass"] = (report["aggregate_experiment_seconds"] <= 300
                and report["peak_rss_bytes"] <= cap
                and report["free_disk_bytes_after"] >= proposal["resources"]["free_disk_bytes_min"])
            write_json(out / "summary.json", report)
            manifest = {str(path.relative_to(out)): {"bytes": path.stat().st_size, "sha256": digest(path.read_bytes())}
                        for path in sorted(out.iterdir()) if path.is_file()}
            write_json(out / "MANIFEST.json", manifest)
            output_bytes = directory_bytes(OUTPUT)
            print(json.dumps({"output": str(out), "status": report["status"],
                "experiment_wall_seconds": report["experiment_wall_seconds"],
                "aggregate_experiment_seconds": report["aggregate_experiment_seconds"],
                "peak_rss_bytes": report["peak_rss_bytes"], "aggregate_output_bytes": output_bytes,
                "budget_pass": report["budget_pass"] and output_bytes <= proposal["resources"]["output_bytes_max"]}, indent=2), flush=True)
        if failure is not None:
            raise failure
        if not report["budget_pass"] or output_bytes > proposal["resources"]["output_bytes_max"]:
            raise RuntimeError("Resource accounting failed")


if __name__ == "__main__":
    main()
