#!/usr/bin/env python3
"""Verify a pinned four-mode/polarization theory subset, not a gravity fit."""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import sys
from urllib.request import Request, urlopen

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config/beyond_kerr_subset_v1.json"
PROTOCOL = ROOT / "config/physics_bridge_protocol_v1.json"
RAW = ROOT / "data/raw/physics-bridge-references/beyond-kerr-subset-v1"


def sha256(payload):
    return hashlib.sha256(payload).hexdigest()


def verify_blob(payload, size, blob_sha):
    header = f"blob {len(payload)}\0".encode()
    if len(payload) != size or hashlib.sha1(header + payload).hexdigest() != blob_sha:
        raise ValueError("Pinned Git blob size/hash mismatch")


def numeric_table(payload, columns):
    result = np.loadtxt(io.StringIO(payload.decode("ascii")), ndmin=2)
    if result.shape[1] != columns or len(result) == 0 or not np.isfinite(result).all():
        raise ValueError("Invalid numeric table shape or nonfinite value")
    return result


def coefficients(payload):
    values = numeric_table(payload, 3)
    if not np.array_equal(values[:, 0], np.arange(len(values))):
        raise ValueError("Coefficient powers must be consecutive integers starting at zero")
    return values[:, 1] + 1j * values[:, 2]


def shifts(payload):
    values = numeric_table(payload, 5)
    if (np.any(np.diff(values[:, 0]) <= 0) or np.any(values[:, 0] < 0)
            or np.any(values[:, 0] >= 1)):
        raise ValueError("Expected increasing, nonnegative subextremal spin grid")
    return values


def compare(coeffs, table):
    spin = table[:, 0]
    predicted = np.polynomial.polynomial.polyval(spin, coeffs)
    direct = np.sum(coeffs[None, :] * spin[:, None] ** np.arange(len(coeffs)), axis=1)
    np.testing.assert_allclose(predicted, direct, rtol=1e-12, atol=1e-12)
    reference = table[:, 1] + 1j * table[:, 2]
    difference = predicted - reference
    # Signed consecutive-order differences are not standard deviations.
    spin_difference = table[:, 3] + 1j * table[:, 4]
    return predicted, difference, spin_difference, float(np.max(np.abs(predicted - direct)))


def report_bin(table, difference, spin_difference, ceiling):
    selected = table[:, 0] <= ceiling + 1e-12
    if not selected.any():
        raise ValueError("Empty reporting bin")
    reference = table[selected, 1] + 1j * table[selected, 2]
    denominator = np.abs(reference)
    if np.any(denominator == 0):
        raise ValueError("Zero complex shift makes relative diagnostic undefined")
    residual = difference[selected]
    spin_error = spin_difference[selected]
    return {
        "spin_ceiling": ceiling, "rows": int(selected.sum()),
        "max_abs_complex_fit_residual": float(np.max(np.abs(residual))),
        "max_relative_complex_fit_residual": float(np.max(np.abs(residual) / denominator)),
        "max_abs_real_fit_residual": float(np.max(np.abs(residual.real))),
        "max_abs_imag_fit_residual": float(np.max(np.abs(residual.imag))),
        "max_relative_complex_spin_order_difference": float(np.max(np.abs(spin_error) / denominator)),
        "max_abs_real_spin_order_difference": float(np.max(np.abs(spin_error.real))),
        "max_abs_imag_spin_order_difference": float(np.max(np.abs(spin_error.imag))),
    }


def fetch(config):
    protocol = json.loads(PROTOCOL.read_text())["resources"]
    resources = config["resources"]
    allowance = resources["new_stored_bytes_max"]
    reserved = (resources["previous_counted_acquisition_bytes"]
                + resources["additional_metadata_reserve_bytes"] + allowance)
    if reserved > protocol["additional_data_bytes_max"]:
        raise ValueError("Cumulative acquisition allowance exceeded")
    if shutil.disk_usage(ROOT).free - allowance < protocol["free_disk_bytes_min"]:
        raise ValueError("Disk reserve would be breached")
    api = f"https://api.github.com/repos/{config['repository']}"
    raw = f"https://raw.githubusercontent.com/{config['repository']}/{config['commit']}"
    items = [("commit.json", f"{api}/commits/{config['commit']}", 100000),
             ("tree.json", f"{api}/git/trees/{config['tree']}?recursive=1", 1000000)]
    items += [(name, f"{raw}/{name}", size) for name, size, _ in config["files"]]
    records = []
    total = 0
    for name, url, maximum in items:
        path = RAW / name
        receipt = path.with_name(path.name + ".receipt.json")
        if path.exists():
            payload = path.read_bytes()
            saved = json.loads(receipt.read_text())
            if saved["url"] != url or saved["sha256"] != sha256(payload):
                raise ValueError("Cached receipt mismatch")
        else:
            with urlopen(Request(url, headers={"User-Agent": "local-physics-audit"}), timeout=30) as response:
                payload = response.read(maximum + 1)
            if len(payload) > maximum:
                raise ValueError("Download size exceeded")
            saved = {"url": url, "bytes": len(payload), "sha256": sha256(payload),
                     "retrieved_utc": datetime.now(timezone.utc).isoformat()}
        total += len(payload)
        if len(payload) > maximum or total > allowance:
            raise ValueError("Subset size exceeded")
        if name in ("commit.json", "tree.json"):
            metadata = json.loads(payload)
            if name == "commit.json" and (metadata["sha"] != config["commit"]
                    or metadata["commit"]["tree"]["sha"] != config["tree"]):
                raise ValueError("Commit/tree mismatch")
            if name == "tree.json" and (metadata["sha"] != config["tree"] or metadata["truncated"]):
                raise ValueError("Invalid tree metadata")
        else:
            _, size, blob = next(item for item in config["files"] if item[0] == name)
            verify_blob(payload, size, blob)
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            partial = path.with_name(path.name + ".partial")
            partial.write_bytes(payload)
            partial.replace(path)
            receipt.write_text(json.dumps(saved, indent=2) + "\n")
        records.append({"path": str(path.relative_to(ROOT)), **saved})
    return records


def verify_sources(config):
    commit = json.loads((RAW / "commit.json").read_text())
    tree = json.loads((RAW / "tree.json").read_text())
    if (commit["sha"] != config["commit"] or commit["commit"]["tree"]["sha"] != config["tree"]
            or tree["sha"] != config["tree"] or tree["truncated"]):
        raise ValueError("Commit/tree mismatch")
    indexed = {entry["path"]: entry for entry in tree["tree"]}
    records = []
    names = ["commit.json", "tree.json"] + [item[0] for item in config["files"]]
    for name in names:
        path = RAW / name
        payload = path.read_bytes()
        receipt = json.loads(path.with_name(path.name + ".receipt.json").read_text())
        if receipt["sha256"] != sha256(payload) or receipt["bytes"] != len(payload):
            raise ValueError("Source receipt mismatch")
        records.append({"path": str(path.relative_to(ROOT)), **receipt})
    for name, size, blob in config["files"]:
        entry = indexed[name]
        if entry["type"] != "blob" or entry["sha"] != blob or entry["size"] != size:
            raise ValueError("Allowlist differs from pinned tree")
        verify_blob((RAW / name).read_bytes(), size, blob)
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch", action="store_true", help="Acquire only the pinned allowlist")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    if args.fetch:
        fetch(config)
    records = verify_sources(config)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    out = ROOT / f"data/derived/physics-bridge-v3/theory_tables_{stamp}"
    out.mkdir(parents=True, exist_ok=False)
    results = []
    for polarization in config["polarizations"]:
        for l, m, n in config["modes"]:
            suffix = f"{polarization}_l{l}_m{m}_n{n}.txt"
            coeffs = coefficients((RAW / f"Fits/cubic_even_{suffix}").read_bytes())
            table = shifts((RAW / f"QNM_shifts/cubic_even_domega_{suffix}").read_bytes())
            predicted, difference, spin_difference, evaluation_error = compare(coeffs, table)
            with (out / f"{suffix[:-4]}.csv").open("x", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["spin", "source_real", "source_imag", "signed_spin_diff_real",
                                 "signed_spin_diff_imag", "fit_real", "fit_imag", "residual_real", "residual_imag"])
                writer.writerows([*row, fit.real, fit.imag, diff.real, diff.imag]
                                 for row, fit, diff in zip(table, predicted, difference))
            results.append({"mode": [l, m, n], "polarization": polarization,
                "polynomial_degree": len(coeffs) - 1, "source_rows": len(table),
                "source_spin_range_not_validity_bound": [float(table[0, 0]), float(table[-1, 0])],
                "horner_vs_direct_max_abs": evaluation_error,
                "bins": [report_bin(table, difference, spin_difference, ceiling)
                         for ceiling in config["report_spin_ceilings"]]})
    summary = {"created_utc": stamp, "status": "DESCRIPTIVE_THEORY_TABLE_AUDIT_NOT_OBSERVATIONAL_TEST",
        "configuration": config, "configuration_sha256": sha256(CONFIG.read_bytes()),
        "protocol_sha256": sha256(PROTOCOL.read_bytes()), "script_sha256": sha256(Path(__file__).read_bytes()),
        "python": sys.version, "numpy": np.__version__, "sources": records,
        "retained_remote_bytes_including_metadata": sum(item["bytes"] for item in records),
        "source_file_bytes": sum(item[1] for item in config["files"]), "results": results,
        "limitations": ["Fits and comparison grid share the same authors and calculation, not independent replication.",
            "No source solver executed, polynomial refit, posterior inspection or alternative-theory fit.",
            "Spin-order differences are signed error indicators, not Gaussian errors or rigorous bounds.",
            "Agreement at tabulated spins does not establish continuum, high-spin or EFT truncation accuracy.",
            "This audit leaves dimensionless complex shifts in the source convention; no Hz/damping conversion.",
            "No universal validity spin cutoff or detection threshold inferred from these diagnostics."]}
    (out / "summary.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n")
    shutil.copy2(CONFIG, out / CONFIG.name)
    shutil.copy2(Path(__file__), out / Path(__file__).name)
    print(json.dumps({"path": str(out), "retained_remote_bytes": summary["retained_remote_bytes_including_metadata"],
                      "results": results}, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
