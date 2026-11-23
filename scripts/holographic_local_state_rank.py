#!/usr/bin/env python3
"""Supplemental G=0 local-covariance pilot; never runs old production."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import platform
import sys

import numpy as np

from holographic_bulk_metric import source_grid

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/derived/holographic-local-state-rank-v1"
CENTERS = np.array([[0.2, -0.12], [0.2, 0.0], [0.2, 0.12]])
ORDERS = (32, 48, 64, 96)
HALFWIDTHS = (0.01, 0.02)
BUMP_ORDERS = (12, 20, 28)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def input_paths():
    paths = {Path(__file__).resolve()}
    paths.update(ROOT / "docs" / name for name in (
        "holographic_local_state_rank_argument_20261024.md",
        "holographic_local_state_rank_protocol_20261024.md",
        "holographic_bulk_source_compact_protocol_20261001.md",
        "holographic_bulk_metric_protocol_20261004.md",
    ))
    for module in tuple(sys.modules.values()):
        raw = getattr(module, "__file__", None)
        if raw:
            path = Path(raw).resolve()
            if path.suffix == ".py" and path.is_relative_to(ROOT / "scripts"):
                paths.add(path)
    return sorted(paths)


def receipts(paths):
    return {str(p.relative_to(ROOT)): sha(p) for p in paths}


def kernel(z, x, b, tau):
    return (z / (z*z + (x-b)**2 + tau*tau))**1.5 / math.sqrt(2*math.pi)


def smear_nodes(center, halfwidth, order):
    if halfwidth == 0:
        return np.array([center[0]]), np.array([center[1]]), np.ones(1)
    v, w = np.polynomial.legendre.leggauss(order)
    w = w * np.exp(-1/(1-v*v))
    w = w / np.sum(w)
    z, x = np.meshgrid(center[0]+halfwidth*v, center[1]+halfwidth*v,
                       indexing="ij")
    return z.ravel(), x.ravel(), np.outer(w, w).ravel()


def smeared_kernels(b, tau, halfwidth, order):
    columns = []
    for center in CENTERS:
        z, x, w = smear_nodes(center, halfwidth, order)
        column = np.empty(len(b))
        for start in range(0, len(b), 512):
            stop = min(start+512, len(b))
            k = kernel(z[None, :], x[None, :], b[start:stop, None],
                       tau[start:stop, None])
            column[start:stop] = k @ w
        columns.append(column)
    return np.column_stack(columns)


def relative(a, b):
    return float(np.linalg.norm(np.asarray(a)-np.asarray(b)) /
                 max(np.linalg.norm(a), np.linalg.norm(b), 1e-300))


def numerical_rank(a, threshold=1e-12):
    eig = np.linalg.eigvalsh(a)
    return int(np.sum(np.abs(eig) > threshold * max(np.abs(eig))))


def fock_control(cutoff):
    """Direct state/operator products, independent of Gram assembly."""
    adag = np.diag(np.sqrt(np.arange(1, cutoff)), -1)
    eye = np.eye(cutoff)
    creators = []
    for j in range(3):
        factors = [adag if i == j else eye for i in range(3)]
        creators.append(np.kron(np.kron(factors[0], factors[1]), factors[2]))
    vacuum = np.zeros(cutoff**3)
    vacuum[0] = 1
    c = np.array([1+.2j, .3-.6j, -.7+.4j])
    c = c / np.linalg.norm(c)
    one = sum(c[j] * (creators[j] @ vacuum) for j in range(3))
    m = np.array([[1, .2, .4], [.3, 1, .5], [.1, -.2, .9]])
    v = np.array([[1, .2, .1], [.1, 1, -.2], [.3, .1, 1]])
    weights = np.array([.3, .5, .2])
    fields = [sum(m[i, j]*(creators[j]+creators[j].T) for j in range(3))
              for i in range(3)]
    tangent = np.zeros_like(vacuum)
    for w, row in zip(weights, v):
        creation = sum(row[j]*creators[j] for j in range(3))
        tangent -= w*(creation @ (creation @ vacuum))/math.sqrt(2)
    fv = [q @ vacuum for q in fields]
    fo = [q @ one for q in fields]
    ft = [q @ tangent for q in fields]
    affine = np.array([[np.real(np.vdot(fo[i], fo[j])-np.vdot(fv[i], fv[j]))
                        for j in range(3)] for i in range(3)])
    source = np.array([[np.real(np.vdot(ft[i], fv[j])+np.vdot(fv[i], ft[j]))
                        for j in range(3)] for i in range(3)])
    u = m @ c
    affine_formula = 2*np.real(np.outer(u, u.conj()))
    source_formula = -2*math.sqrt(2)*m @ v.T @ np.diag(weights) @ v @ m.T
    return {
        "cutoff": cutoff, "affine": affine.tolist(), "source": source.tolist(),
        "affine_formula": affine_formula.tolist(),
        "source_formula": source_formula.tolist(),
        "affine_relative_error": relative(affine, affine_formula),
        "source_relative_error": relative(source, source_formula),
        "wrong_single_ket_relative_error": relative(source, source_formula/2),
        "affine_numerical_rank": numerical_rank(affine),
        "source_numerical_rank": numerical_rank(source),
        "tangent_vacuum_overlap": float(vacuum @ tangent),
        "one_particle_norm": float(np.vdot(one, one).real),
    }


def scalar_gram(k, weights):
    return np.array([[math.fsum(float(w)*float(a)*float(b)
                              for w, a, b in zip(weights, k[:, i], k[:, j]))
                      for j in range(3)] for i in range(3)])


def replay(directory):
    report_path = directory / "report.json"
    seal = (directory / "report.sha256").read_text().strip()
    if sha(report_path) != seal:
        raise ValueError("report receipt mismatch")
    report = json.loads(report_path.read_text())
    for name, digest in report["inputs_before"].items():
        if sha(ROOT / name) != digest:
            raise ValueError(f"input receipt mismatch: {name}")
    worst = 0.0
    rows = []
    for row in report["rows"]:
        path = directory / row["file"]
        if sha(path) != row["sha256"]:
            raise ValueError(f"array receipt mismatch: {path}")
        with np.load(path, allow_pickle=False) as data:
            k, w, recorded = data["kernels"], data["weights"], data["gram"]
            gram = scalar_gram(k, w)
            residual = relative(gram, recorded)
            worst = max(worst, residual)
            if relative(recorded, row["gram"]) > 1e-15:
                raise ValueError("report/array Gram mismatch")
            eig = np.linalg.eigvalsh(gram)
            eig_residual = relative(eig, row["eigenvalues"])
            rows.append({"file": row["file"], "gram_relative_error": residual,
                         "eigenvalue_relative_error": eig_residual})
    result = {"scope": "saved-array arithmetic replay, not independent physics",
              "report_sha256": seal, "rows": rows,
              "worst_gram_relative_error": worst,
              "pass": bool(worst < 1e-12 and
                           all(r["eigenvalue_relative_error"] < 1e-12 for r in rows))}
    path = directory / "replay.json"
    with path.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")
    print(json.dumps({"replay_pass": result["pass"], "rows": len(rows),
                      "worst_gram_relative_error": worst, "sha256": sha(path)}))
    return result["pass"]


def run(directory):
    directory.mkdir(parents=True, exist_ok=False)
    paths = input_paths()
    before = receipts(paths)
    rows, lookup = [], {}
    negative = None
    source_masses = {}
    domain_pass = True
    for ns in ORDERS:
        b, tau, weights = source_grid(ns, 2*ns)
        source_masses[ns] = float(math.fsum(weights))
        domain_pass &= bool(np.all(weights > 0) and np.all(tau < 0)
                            and np.min(np.abs(tau)) >= math.tanh(.25)-1e-14
                            and np.max(np.hypot(b, tau)) <= 1/math.tanh(.25)+1e-14)
        configs = [(0.0, 0)] + [(h, order) for h in HALFWIDTHS for order in BUMP_ORDERS]
        for halfwidth, order in configs:
            k = smeared_kernels(b, tau, halfwidth, order)
            gram = k.T @ (weights[:, None]*k)
            eigenvalues = np.linalg.eigvalsh(gram)
            name = f"source{ns:03d}-width{halfwidth:.2f}-bump{order:02d}.npz"
            path = directory / name
            np.savez_compressed(path, b=b, tau=tau, weights=weights, kernels=k, gram=gram)
            row = {"source_order": ns, "angular_order": 2*ns,
                   "halfwidth": halfwidth, "bump_order": order,
                   "file": name, "sha256": sha(path), "gram": gram.tolist(),
                   "eigenvalues": eigenvalues.tolist(),
                   "min_max_ratio": float(eigenvalues[0]/eigenvalues[-1]),
                   "determinant": float(np.linalg.det(gram)),
                   "symmetry_residual": relative(gram, gram.T)}
            rows.append(row)
            lookup[ns, halfwidth, order] = row
            if ns == 96 and halfwidth == .02 and order == 28:
                repeated = np.full((3, 3), gram[0, 0])
                index = int(np.argmax(weights))
                single = weights[index]*np.outer(k[index], k[index])
                negative = {"repeated_observable_gram": repeated.tolist(),
                            "repeated_observable_rank": numerical_rank(repeated),
                            "single_source_index": index,
                            "single_source_gram": single.tolist(),
                            "single_source_rank": numerical_rank(single)}
        print(json.dumps({"completed_source_order": ns, "rows": len(rows)}), flush=True)
    comparisons = []
    for halfwidth, order in [(0.0, 0)] + [(h, 28) for h in HALFWIDTHS]:
        for coarse, fine in zip(ORDERS[:-1], ORDERS[1:]):
            a, b = lookup[coarse, halfwidth, order], lookup[fine, halfwidth, order]
            comparisons.append({"kind": "source", "coarse": coarse, "fine": fine,
                                "halfwidth": halfwidth, "bump_order": order,
                                "minimum_eigenvalue_relative_change": relative(
                                    a["eigenvalues"][0], b["eigenvalues"][0])})
    for halfwidth in HALFWIDTHS:
        for coarse, fine in zip(BUMP_ORDERS[:-1], BUMP_ORDERS[1:]):
            a, b = lookup[96, halfwidth, coarse], lookup[96, halfwidth, fine]
            comparisons.append({"kind": "bump", "coarse": coarse, "fine": fine,
                                "halfwidth": halfwidth, "source_order": 96,
                                "minimum_eigenvalue_relative_change": relative(
                                    a["eigenvalues"][0], b["eigenvalues"][0])})
    fock = [fock_control(n) for n in (4, 5)]
    mass_change = relative(source_masses[64], source_masses[96])
    cutoff_affine = relative(fock[0]["affine"], fock[1]["affine"])
    cutoff_source = relative(fock[0]["source"], fock[1]["source"])
    after = receipts(paths)
    bump_domain = all((c[0]-h > 0 and
                       (c[0]+h)**2+(abs(c[1])+h)**2 < math.tan(math.pi/8)**2)
                      for c in CENTERS for h in HALFWIDTHS)
    gates = {
        "source_domain_positive_weights": domain_pass,
        "bumps_inside_interval_bulk_region": bool(bump_domain),
        "all_grams_resolved_positive_rank_three": all(
            r["min_max_ratio"] > 1e-9 and r["eigenvalues"][0] > 0
            and r["symmetry_residual"] < 1e-12 for r in rows),
        "final_source_eigenvalue_change": all(
            c["minimum_eigenvalue_relative_change"] < 1e-5 for c in comparisons
            if c["kind"] == "source" and c["fine"] == 96),
        "final_bump_eigenvalue_change": all(
            c["minimum_eigenvalue_relative_change"] < 1e-5 for c in comparisons
            if c["kind"] == "bump" and c["fine"] == 28),
        "source_mass_change": mass_change < 1e-7,
        "rank_one_negative_controls": negative["single_source_rank"] == 1
            and negative["repeated_observable_rank"] == 1,
        "fock_affine_formula": all(x["affine_relative_error"] < 1e-12
            and x["affine_numerical_rank"] <= 2 for x in fock),
        "fock_source_formula": all(x["source_relative_error"] < 1e-12
            and x["source_numerical_rank"] == 3 for x in fock),
        "missing_bra_control_rejected": all(
            x["wrong_single_ket_relative_error"] > .1 for x in fock),
        "fock_cutoff_agreement": max(cutoff_affine, cutoff_source) < 1e-12,
        "input_receipts_unchanged": before == after,
    }
    report = {"schema": "holographic-local-state-rank-v1",
              "scope": "G=0 continuum-kernel quadrature and finite Fock controls; no entropy",
              "python": platform.python_version(), "numpy": np.__version__,
              "centers_z_x": CENTERS.tolist(), "ball_radius": math.tan(math.pi/8),
              "kernel_normalization": "1/sqrt(2*pi)",
              "source_measure": "lower half-plane only",
              "source_covariance_factor": -2*math.sqrt(2),
              "inputs_before": before, "inputs_after": after,
              "source_masses": source_masses, "source_mass_relative_change": mass_change,
              "rows": rows, "comparisons": comparisons,
              "negative_controls": negative, "fock_controls": fock,
              "fock_cutoff_affine_change": cutoff_affine,
              "fock_cutoff_source_change": cutoff_source,
              "gates": gates, "all_gates_pass": all(gates.values())}
    path = directory / "report.json"
    with path.open("x") as f:
        json.dump(report, f, indent=2, allow_nan=False)
        f.write("\n")
    (directory / "report.sha256").write_text(sha(path)+"\n")
    print(json.dumps({"all_gates_pass": report["all_gates_pass"], "gates": gates,
                      "rows": len(rows), "report_sha256": sha(path)}))
    return report["all_gates_pass"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    ok = replay(args.out) if args.replay else run(args.out)
    raise SystemExit(0 if ok else 2)


if __name__ == "__main__":
    main()
