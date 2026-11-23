#!/usr/bin/env python3
"""Local momentum counterexample and finite Schmidt purification controls."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import platform

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/derived/holographic-bilocal-state-v1"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def rel(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return float(np.linalg.norm(a-b)/max(np.linalg.norm(a), np.linalg.norm(b), 1e-300))


def inputs():
    paths = [Path(__file__).resolve(), ROOT/"docs/holographic_bilocal_state_argument_20261024.md",
             ROOT/"docs/holographic_bilocal_state_protocol_20261024.md"]
    return {str(p.relative_to(ROOT)): sha(p) for p in paths}


def bump(order):
    v, w = np.polynomial.legendre.leggauss(order)
    chi, phi = np.meshgrid(1.1+.04*v, .1+.04*v, indexing="ij")
    shape = np.exp(-1/(1-v*v))
    weight = np.outer(w*shape, w*shape)*np.sin(chi)/np.cos(chi)**2
    weight /= np.sum(weight)
    f = np.cos(chi)**1.5/math.sqrt(2*math.pi)
    return {"order": order, "A": float(np.sum(weight*f)),
            "B": float(1.5*np.sum(weight*np.cos(chi)*f))}


def local_control(n, kappa, A, B):
    ad = np.diag(np.sqrt(np.arange(1, n)), -1)
    vacuum = np.zeros(n)
    vacuum[0] = 1
    one = ad @ vacuum
    tangent = .5*kappa*(ad @ one)
    fields = [A*(ad+ad.T), 1j*B*(ad-ad.T)]
    fv, fo, ft = ([q @ state for q in fields] for state in (vacuum, one, tangent))
    affine = np.array([[np.real(np.vdot(fo[i], fo[j])-np.vdot(fv[i], fv[j]))
                        for j in range(2)] for i in range(2)])
    pair = np.array([[np.real(np.vdot(ft[i], fv[j])+np.vdot(fv[i], ft[j]))
                      for j in range(2)] for i in range(2)])
    affine_expected = np.diag([2*A*A, 2*B*B])
    pair_expected = np.array([[2*A*A*kappa.real, 2*A*B*kappa.imag],
                              [2*A*B*kappa.imag, -2*B*B*kappa.real]])
    return {"cutoff": n, "kappa": [kappa.real, kappa.imag],
            "affine": affine.tolist(), "pair": pair.tolist(),
            "affine_formula_error": rel(affine, affine_expected),
            "pair_formula_error": rel(pair, pair_expected),
            "field_difference": float(pair[0, 0]-affine[0, 0]),
            "momentum_difference": float(pair[1, 1]-affine[1, 1])}


def schmidt(q, n, alpha, beta):
    ad = np.diag(np.sqrt(np.arange(1, n)), -1)
    a = ad.T
    p = (1-q)*q**np.arange(n)
    p /= np.sum(p)
    vacuum = np.diag(np.sqrt(p)).astype(complex)
    r, den = math.sqrt(q), math.sqrt(1-q)

    def brdag(c):
        return (ad @ c-r*c @ a.T)/den

    def bldag(c):
        return (c @ ad.T-r*a @ c)/den

    one = alpha*brdag(vacuum)+beta*bldag(vacuum)
    norm = float(np.linalg.norm(one)**2)
    one /= math.sqrt(norm)
    rho = vacuum @ vacuum.conj().T
    target = one @ one.conj().T-rho
    tangent = .5*(alpha*np.conj(beta)*r*brdag(brdag(vacuum))
                   +np.conj(alpha)*beta/r*bldag(bldag(vacuum))
                   +(abs(alpha)**2/r+abs(beta)**2*r)*brdag(bldag(vacuum)))
    overlap = np.vdot(vacuum, tangent)
    tangent -= overlap.real*vacuum
    reduced = tangent @ vacuum.conj().T + vacuum @ tangent.conj().T
    centered = target/np.sqrt(p[:, None]*p[None, :])
    sandwich = .5*np.sqrt(p)[:, None]*centered
    exact = sandwich @ vacuum.conj().T+vacuum @ sandwich.conj().T
    wrong = .5*np.sqrt(p)[:, None]*centered.conj()
    wrong_reduced = wrong @ vacuum.conj().T+vacuum @ wrong.conj().T
    fields = [a+ad, 1j*(ad-a)]

    def cov(d):
        return np.array([[np.trace(d @ ((x @ y+y @ x)/2)).real
                          for y in fields] for x in fields])

    expected_norm = (.5*abs(alpha*beta)**2*(q+1/q)
                     +.25*(abs(alpha)**2/r+abs(beta)**2*r)**2)
    result = {"q": q, "cutoff": n,
              "alpha": [float(np.real(alpha)), float(np.imag(alpha))],
              "beta": [float(np.real(beta)), float(np.imag(beta))],
              "raw_one_particle_norm": norm,
              "raw_pair_vacuum_overlap": [float(overlap.real), float(overlap.imag)],
              "explicit_pair_full_tangent_error": rel(reduced, target),
              "sandwich_full_tangent_error": rel(exact, target),
              "wrong_conjugation_error": rel(wrong_reduced, target),
              "target_covariance": cov(target).tolist(),
              "pair_covariance": cov(reduced).tolist(),
              "pair_covariance_error": rel(cov(target), cov(reduced)),
              "pair_norm": float(np.linalg.norm(tangent)**2),
              "infinite_pair_norm_formula": float(expected_norm)}
    arrays = {"vacuum": vacuum, "one": one, "pair_tangent": tangent,
              "sandwich_tangent": sandwich, "target": target,
              "pair_reduced": reduced, "sandwich_reduced": exact}
    return result, arrays


def run(directory):
    directory.mkdir(parents=True, exist_ok=False)
    before = inputs()
    bumps = [bump(o) for o in (12, 20, 28, 40)]
    A, B = bumps[-1]["A"], bumps[-1]["B"]
    local = [local_control(n, k, A, B) for n in (5, 8) for k in (1+0j, -1+0j, 1+.4j)]
    rows = []
    for q in (.2, .4, .7):
        for label, alpha, beta in (("right", 1., 0.),
                                  ("complex", math.sqrt(.6), math.sqrt(.4)*(.6+.8j))):
            for n in (16, 32, 64, 96):
                result, arrays = schmidt(q, n, alpha, beta)
                name = f"q{q:.1f}-{label}-n{n:03d}.npz"
                np.savez_compressed(directory/name, **arrays)
                result.update({"case": label, "file": name, "sha256": sha(directory/name)})
                rows.append(result)
    after = inputs()
    gates = {
        "complete_bump_support_inside_interval": math.sin(1.06)*math.cos(.14) > math.cos(math.pi/4),
        "bump_final_grid_change": max(rel(bumps[-2][k], bumps[-1][k]) for k in ("A", "B")) < 1e-5,
        "direct_local_covariance_formulas": all(max(x["affine_formula_error"],x["pair_formula_error"]) < 1e-12 for x in local),
        "field_match_momentum_mismatch": all(abs(x["field_difference"]) < 1e-12
            and x["pair"][1][1] < 0 < x["affine"][1][1]
            and abs(x["pair"][1][1]+x["affine"][1][1]) < 1e-12
            for x in local if x["kappa"] == [1., 0.]),
        "exact_sandwich_full_tangent": all(x["sandwich_full_tangent_error"] < 1e-12 for x in rows),
        "explicit_pair_finest_full_tangent": all(x["explicit_pair_full_tangent_error"] < 1e-8 for x in rows if x["cutoff"] == 96),
        "wrong_conjugation_rejected": all(x["wrong_conjugation_error"] > 1e-3 for x in rows if x["cutoff"] == 96 and x["case"] == "complex"),
        "inputs_unchanged": before == after,
    }
    report = {"schema": "holographic-bilocal-state-v1",
              "scope": "local ideal-pair rejection and finite Schmidt controls, no continuum source construction",
              "python": platform.python_version(), "numpy": np.__version__,
              "inputs_before": before, "inputs_after": after, "bump_integrals": bumps,
              "local_covariance_controls": local, "schmidt_rows": rows,
              "norm_divergence_control": [{"q": q, "alpha": 1, "beta": 0,
                                            "pair_norm_squared": 1/(4*q)} for q in (1e-2,1e-4,1e-6)],
              "gates": gates, "all_gates_pass": all(gates.values())}
    path = directory/"report.json"
    with path.open("x") as f:
        json.dump(report, f, indent=2, allow_nan=False)
        f.write("\n")
    (directory/"report.sha256").write_text(sha(path)+"\n")
    print(json.dumps({"all_gates_pass": report["all_gates_pass"], "gates": gates,
                      "report_sha256": sha(path), "rows": len(rows)}))
    return report["all_gates_pass"]


def scalar_product(a, b):
    n = a.shape[0]
    out = np.empty((n, n), complex)
    for i in range(n):
        for j in range(n):
            terms = [complex(x)*complex(y).conjugate() for x, y in zip(a[i], b[j])]
            out[i, j] = complex(math.fsum(z.real for z in terms), math.fsum(z.imag for z in terms))
    return out


def replay(directory):
    path = directory/"report.json"
    if sha(path) != (directory/"report.sha256").read_text().strip():
        raise ValueError("report receipt mismatch")
    report = json.loads(path.read_text())
    for name, digest in report["inputs_before"].items():
        if sha(ROOT/name) != digest:
            raise ValueError(f"input changed: {name}")
    rows = []
    for row in report["schmidt_rows"]:
        path = directory/row["file"]
        if sha(path) != row["sha256"]:
            raise ValueError("array receipt mismatch")
        with np.load(path, allow_pickle=False) as d:
            v = d["vacuum"]
            target = scalar_product(d["one"],d["one"])-scalar_product(v,v)
            pair = scalar_product(d["pair_tangent"],v)
            pair += pair.conj().T
            exact = scalar_product(d["sandwich_tangent"],v)
            exact += exact.conj().T
            rows.append({"file": row["file"],
                         "target_replay_error": rel(target,d["target"]),
                         "pair_replay_error": rel(pair,d["pair_reduced"]),
                         "sandwich_replay_error": rel(exact,d["sandwich_reduced"])})
    worst = max(x[k] for x in rows for k in x if k.endswith("error"))
    result = {"report_sha256": sha(directory/"report.json"), "rows": rows,
              "worst_relative_error": worst, "pass": worst < 1e-12}
    path = directory/"replay.json"
    with path.open("x") as f:
        json.dump(result,f,indent=2,allow_nan=False)
        f.write("\n")
    print(json.dumps({"replay_pass": result["pass"], "rows": len(rows),
                      "worst_relative_error": worst, "replay_sha256": sha(path)}))
    return result["pass"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=OUT)
    parser.add_argument("--replay",action="store_true")
    args = parser.parse_args()
    raise SystemExit(0 if (replay(args.out) if args.replay else run(args.out)) else 2)
