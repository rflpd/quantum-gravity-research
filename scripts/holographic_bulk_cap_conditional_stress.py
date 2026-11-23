"""Conditional quadratic insertion and sewn source response at finite regulator."""
import argparse
import json
import numpy as np
from numpy.polynomial.hermite import hermgauss

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_cap_open_functional as cap

OUT = ROOT/'data/derived/holographic-bulk-cap-conditional-stress-v1/report.json'


def moments(H, S, phi, lam=0.):
    ni = len(S)
    shifted = H.copy()
    shifted[:ni, :ni] += np.sqrt(2)*lam*S
    np.linalg.cholesky(shifted[:ni, :ni])
    D, K, _, _, _ = cap.conditional(shifted, S, ni)
    mean = np.concatenate([K@phi, phi])
    covariance = np.zeros_like(H)
    covariance[:ni, :ni] = D
    return covariance+np.outer(mean, mean)


def insertion(H, S, phi):
    D, K, _, _, _ = cap.conditional(H, S, len(S))
    mean = np.concatenate([K@phi, phi])
    covariance, source = np.zeros_like(H), np.zeros_like(H)
    covariance[:len(S), :len(S)] = D
    source[:len(S), :len(S)] = S
    mean_square = np.outer(mean, mean)
    fluctuation = -np.sqrt(2)*covariance@source@covariance
    mean_response = -np.sqrt(2)*(covariance@source@mean_square+
                                mean_square@source@covariance)
    return fluctuation, mean_response


def audit(seed):
    rng = np.random.default_rng(seed)
    ni, nj = 3, 2
    matrix = rng.normal(size=(ni+nj, ni+nj))
    H = matrix.T@matrix+2*np.eye(ni+nj)
    matrix = rng.normal(size=(ni, ni))
    S = matrix.T@matrix/3
    matrix = rng.normal(size=H.shape)
    dH = (matrix+matrix.T)/3
    phi = rng.normal(size=nj)
    fluctuation, mean_response = insertion(H, S, phi)
    step = 1e-5
    direct = (moments(H, S, phi, step)-moments(H, S, phi, -step))/(2*step)
    predicted = -.5*np.sum(dH*(fluctuation+mean_response))
    measured = cap.mixed_difference(lambda e, l: cap.log_cap(H+e*dH, S, 0., phi, l))

    # Four-node Gaussian quadrature integrates the quartic sewing integrand.
    D, K, N, c, Q = cap.conditional(H, S, ni)
    C = np.linalg.inv(N)
    transform = np.linalg.cholesky(C)*np.sqrt(2)
    nodes, weights = hermgauss(4)
    avg_M, avg_dM, avg_MF = (np.zeros_like(H) for _ in range(3))
    avg_F = 0.
    for a in range(4):
        for b in range(4):
            field = transform@np.array([nodes[a], nodes[b]])
            weight = weights[a]*weights[b]/np.pi
            M = moments(H, S, field)
            f, m = insertion(H, S, field)
            F = -(c+field@Q@field)/np.sqrt(2)
            avg_M += weight*M
            avg_dM += weight*(f+m)
            avg_MF += weight*M*F
            avg_F += weight*F
    connected = avg_MF-avg_M*avg_F
    full_source = np.zeros_like(H)
    full_source[:ni, :ni] = S
    G = np.linalg.inv(H)
    exact = -np.sqrt(2)*G@full_source@G
    scale = max(float(np.linalg.norm(exact)), 1e-15)
    return dict(seed=seed,
                conditional_error=float(np.linalg.norm(direct-fluctuation-mean_response)),
                omitted_mean_error=float(np.linalg.norm(direct-fluctuation)),
                metric_pairing_error=cap.scaled_error(predicted, measured),
                unsourced_sewing_error=float(np.linalg.norm(avg_M-G)),
                sewn_relative_error=float(np.linalg.norm(avg_dM+connected-exact)/scale),
                omitted_join_relative_error=float(np.linalg.norm(avg_dM-exact)/scale),
                doubled_join_relative_error=float(np.linalg.norm(avg_dM+2*connected-exact)/scale))


def make_report():
    runs = [audit(seed) for seed in (71, 83, 97)]
    gates = dict(conditional=max(r['conditional_error'] for r in runs)<1e-7,
                 metric=max(r['metric_pairing_error'] for r in runs)<1e-5,
                 sewing=max(r['sewn_relative_error'] for r in runs)<1e-12,
                 unsourced=max(r['unsourced_sewing_error'] for r in runs)<1e-12,
                 mean_negative=min(r['omitted_mean_error'] for r in runs)>1e-3,
                 join_negative=min(r['omitted_join_relative_error'] for r in runs)>1e-3,
                 factor_negative=min(r['doubled_join_relative_error'] for r in runs)>1e-3)
    paths = ['scripts/holographic_bulk_cap_conditional_stress.py',
             'scripts/holographic_bulk_cap_open_functional.py',
             'tests/test_holographic_bulk_cap_conditional_stress.py',
             'docs/holographic_bulk_cap_conditional_stress_protocol_20261014.md']
    return dict(runs=runs, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Finite Gaussian conditional insertion, not renormalized gravity or entropy.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report, indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Conditional insertion failed; report retained')
