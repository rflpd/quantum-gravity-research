"""Exact three-qubit marginal-closure counterexample; known physics only."""

import hashlib
import json
import os
from pathlib import Path
import platform
import shutil

import numpy as np
import scipy
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
PAIRS = ((0, 1), (0, 2), (1, 2))
ETAS = (-1., 0., 1.)
TIMES = (0., np.pi / 8, np.pi / 4, np.pi / 2)
OUTCOMES = ((1, 1), (1, -1), (-1, 1), (-1, -1))
TOL = 1e-12


def tensor(a, b, c):
    return np.kron(np.kron(a, b), c)


A = tensor(X, Z, I)
O = tensor(I, Y, X)
B = tensor(X, X, X)
PROJECTORS = [tensor(I, (I + a * Y) / 2, (I + b * X) / 2)
              for a, b in OUTCOMES]


def state(eta):
    if not np.isfinite(eta) or abs(eta) > 1:
        raise ValueError("Real finite coherence in [-1, 1] required")
    rho = np.zeros((8, 8), dtype=complex)
    rho[0, 0] = rho[7, 7] = .5
    rho[0, 7] = rho[7, 0] = eta / 2
    return rho


def marginal(rho, keep):
    keep = tuple(keep)
    if (np.shape(rho) != (8, 8) or not keep or len(set(keep)) != len(keep)
            or any(k not in range(3) for k in keep)):
        raise ValueError("8x8 matrix and unique factor indices required")
    rest = tuple(k for k in range(3) if k not in keep)
    axes = keep + rest + tuple(k + 3 for k in keep + rest)
    block = rho.reshape((2,) * 6).transpose(axes)
    d, e = 2 ** len(keep), 2 ** len(rest)
    return np.trace(block.reshape(d, e, d, e), axis1=1, axis2=3)


def completion(pair_data):
    """Analytic solution for the frozen marginal family, not a general solver."""
    target = np.diag([.5, 0., 0., .5])
    if set(pair_data) != set(PAIRS):
        raise ValueError("All three pair marginals required")
    for matrix in pair_data.values():
        if np.shape(matrix) != (4, 4) or not np.allclose(matrix, target, atol=TOL, rtol=0):
            raise ValueError("Outside the analytically solved marginal family")
    return state(0.)


def evolve(rho, tau):
    u = expm(-1j * tau * A)
    return u @ rho @ u.conj().T


def probabilities(rho):
    return np.array([np.trace(rho @ p).real for p in PROJECTORS])


def analytic(eta, tau):
    return np.array([(1 + a * b * eta * np.sin(2 * tau)) / 4
                     for a, b in OUTCOMES])


def entropy(rho):
    eigenvalues = np.linalg.eigvalsh(rho)
    positive = eigenvalues[eigenvalues > 0]
    return float(-np.sum(positive * np.log(positive)))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    if shutil.disk_usage(ROOT).free < 100 * 1024**3 + 50 * 1024**2:
        raise RuntimeError("Disk reserve would be breached")
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
        if os.environ.get(name) != "1":
            raise RuntimeError(f"Set {name}=1 before starting Python")
    rows = []
    for eta in ETAS:
        rho = state(eta)
        pair_data = {pair: marginal(rho, pair) for pair in PAIRS}
        inferred = completion(pair_data)
        for tau in TIMES:
            evolved = evolve(rho, tau)
            p = probabilities(evolved)
            prediction = probabilities(evolve(inferred, tau))
            expected = analytic(eta, tau)
            error = float(np.max(np.abs(p - expected)))
            if error > TOL or np.min(p) < -TOL or abs(p.sum() - 1) > TOL:
                raise AssertionError("Analytic/Born probability check failed")
            rows.append({"eta": eta, "tau": float(tau), "truth": p.tolist(),
                         "pair_only_prediction": prediction.tolist(),
                         "analytic": expected.tolist(), "max_error": error,
                         "correlator": float(np.trace(evolved @ O).real),
                         "tv_prediction_error": float(np.sum(abs(p - prediction)) / 2)})
    paths = ["docs/relational_closure_contract_20260922.md",
             "scripts/relational_closure.py", "tests/test_relational_closure.py",
             "docs/relational_equations_next_steps_20260922.md"]
    report = {"classification": "KNOWN_OBSTRUCTION_UNIVERSAL_PAIR_CLOSURE_FALSE",
              "qubits": 3, "hilbert_dimension": 8, "spatial_dimension": None,
              "workers": 1, "thread_environment": {name: os.environ[name] for name in
                  ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS")},
              "case_count": len(rows), "outcome_order": ["++", "+-", "-+", "--"],
              "eta_grid": list(ETAS), "tau_grid": list(TIMES),
              "tolerance": TOL, "random_seed": None, "rows": rows,
              "max_analytic_error": max(row["max_error"] for row in rows),
              "hashes": {path: sha(ROOT / path) for path in paths},
              "versions": {"python": platform.python_version(),
                           "numpy": np.__version__, "scipy": scipy.__version__}}
    target = ROOT / "data/derived/relational-closure-v1/result.json"
    payload = json.dumps(report, indent=2, allow_nan=False) + "\n"
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if target.read_text() != payload:
            raise RuntimeError("Existing result differs; refusing overwrite")
    else:
        with target.open("x") as stream:
            stream.write(payload)
    print(json.dumps({"result": str(target), "sha256": sha(target),
                      "cases": len(rows), "max_error": report["max_analytic_error"]}))


if __name__ == "__main__":
    run()
