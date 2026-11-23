#!/usr/bin/env python3
"""Separate post-hoc audit; preserves original strict-positivity failure."""
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/derived/holographic-local-state-rank-v1"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def exact_det(a):
    q = [[Fraction(float(x)) for x in row] for row in a]
    return (q[0][0]*(q[1][1]*q[2][2]-q[1][2]*q[2][1])
            -q[0][1]*(q[1][0]*q[2][2]-q[1][2]*q[2][0])
            +q[0][2]*(q[1][0]*q[2][1]-q[1][1]*q[2][0]))


def witness(k, weights):
    candidates = np.flatnonzero(weights > 0)
    residual = k[candidates].copy()
    selected = []
    for _ in range(3):
        j = int(np.argmax(np.sum(residual*residual, axis=1)))
        selected.append(int(candidates[j]))
        v = residual[j].copy()
        v /= np.linalg.norm(v)
        residual -= (residual @ v)[:, None] * v[None, :]
        residual[j] = 0
    determinant = exact_det(k[selected])
    return {"indices": selected, "det_numerator": str(determinant.numerator),
            "det_denominator": str(determinant.denominator),
            "nonzero": determinant != 0,
            "selected_weights_positive": bool(np.all(weights[selected] > 0))}


def audit_weights(ns, stored):
    mp.mp.dps = 80
    u, wu = np.polynomial.legendre.leggauss(ns)
    v, wv = np.polynomial.legendre.leggauss(2*ns)
    s_values = u+1
    phi_values = np.pi*(v+1)
    missing = []
    indices = np.flatnonzero(stored == 0)
    for index in indices:
        i, j = divmod(int(index), 2*ns)
        s, phi = mp.mpf(float(s_values[i])), mp.mpf(float(phi_values[j]))
        zeta = mp.exp(-s-mp.mpf('.5')+1j*phi)
        omega = 2*abs(zeta)/abs(1+zeta)**2
        logw = (3*mp.log(omega)-s-1/s-1/(2-s)
                +mp.log(float(wu[i]))+mp.log(float(wv[j]))-mp.log(2))
        missing.append(mp.exp(logw))
    mass = mp.fsum(missing)
    kmax2 = mp.mpf('.18')**(-3)/(2*mp.pi)
    norm_bound = 3*kmax2*mass
    return {"source_order": ns, "zero_count": len(indices),
            "negative_count": int(np.sum(stored < 0)),
            "temporal_indices": sorted(set(int(i)//(2*ns) for i in indices)),
            "max_missing_log10_weight": None if not missing else
                mp.nstr(mp.log10(max(missing)), 35),
            "missing_mass_80digits": mp.nstr(mass, 35),
            "missing_gram_norm_bound_estimate": mp.nstr(norm_bound, 35),
            "all_missing_smaller_than_min_binary64_subnormal": all(
                w < mp.mpf(float(np.nextafter(0., 1.))) for w in missing),
            "precision_note": "80-digit reevaluation, not an outward-rounded enclosure"}


def main():
    original = OUT / "report.json"
    if sha(original) != (OUT / "report.sha256").read_text().strip():
        raise ValueError("original report receipt mismatch")
    report = json.loads(original.read_text())
    for name, digest in report["inputs_before"].items():
        if sha(ROOT/name) != digest:
            raise ValueError(f"original input changed: {name}")
    sources, witnesses = [], []
    domain = []
    for row in report["rows"]:
        path = OUT / row["file"]
        if sha(path) != row["sha256"]:
            raise ValueError("saved array receipt mismatch")
        with np.load(path, allow_pickle=False) as d:
            k, w, b, tau = d["kernels"], d["weights"], d["b"], d["tau"]
            witnesses.append({"file": row["file"], "array_sha256": row["sha256"],
                              **witness(k, w)})
            if row["halfwidth"] == 0:
                ns = row["source_order"]
                sources.append(audit_weights(ns, w))
                domain.append({"source_order": ns,
                               "weights_nonnegative": bool(np.all(w >= 0)),
                               "times_negative": bool(np.all(tau < 0)),
                               "time_gap_pass": bool(np.min(abs(tau)) >= math.tanh(.25)-1e-14),
                               "compact_support_pass": bool(np.max(np.hypot(b, tau)) <=
                                                             1/math.tanh(.25)+1e-14)})
    supplementary_pass = (all(x["nonzero"] and x["selected_weights_positive"]
                              for x in witnesses)
                          and all(x["all_missing_smaller_than_min_binary64_subnormal"]
                                  and x["negative_count"] == 0 for x in sources)
                          and all(all(v for k, v in x.items() if k != "source_order")
                                  for x in domain))
    result = {"scope": "post-hoc domain diagnosis and exact rank of saved floating data",
              "original_report_sha256": sha(original),
              "original_all_gates_pass": report["all_gates_pass"],
              "original_failure_preserved": not report["gates"]["source_domain_positive_weights"],
              "supplementary_checks_pass": supplementary_pass,
              "script_sha256": sha(Path(__file__).resolve()),
              "protocol_sha256": sha(ROOT/"docs/holographic_local_state_rank_followup_20261024.md"),
              "mpmath_version": mp.__version__, "sources": sources,
              "separate_domain_checks": domain, "exact_saved_rank_witnesses": witnesses}
    path = OUT / "followup.json"
    with path.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")
    print(json.dumps({"supplementary_checks_pass": supplementary_pass,
                      "original_all_gates_pass": report["all_gates_pass"],
                      "rank_witnesses": len(witnesses), "sources": sources,
                      "followup_sha256": sha(path)}))
    raise SystemExit(0 if supplementary_pass else 2)


if __name__ == "__main__":
    main()
