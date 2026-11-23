"""Real-frequency s=-2,l=m=2 angular source inputs; no radial solver."""
import hashlib
import json
from pathlib import Path

import numpy as np
import qnm
from qnm.angular import M_matrix
from scipy.special import eval_jacobi, roots_legendre


def basis(x, lmax):
    """Polar harmonics with integral |S|^2 dx=1 and their x derivatives."""
    x = np.asarray(x)
    values, first, second = [], [], []
    for ell in range(2, lmax+1):
        n = ell-2
        p = eval_jacobi(n, 0, 4, x)
        p1 = .5*(n+5)*eval_jacobi(n-1, 1, 5, x) if n else np.zeros_like(x)
        p2 = .25*(n+5)*(n+6)*eval_jacobi(n-2, 2, 6, x) if n > 1 else np.zeros_like(x)
        scale = np.sqrt((2*ell+1)/2)/4
        values.append(scale*(1+x)**2*p)
        first.append(scale*(2*(1+x)*p+(1+x)**2*p1))
        second.append(scale*(2*p+4*(1+x)*p1+(1+x)**2*p2))
    return np.asarray(values), np.asarray(first), np.asarray(second)


def solve(c, lmax=18):
    if not np.isreal(c) or not np.isfinite(c) or abs(c) > 1.8:
        raise ValueError('Validated scope is real |a*omega| <= 1.8')
    if lmax < 4:
        raise ValueError('Require lmax >= 4')
    matrix = M_matrix(-2, float(c), 2, lmax)
    if np.max(np.abs(matrix-matrix.conj().T)) > 1e-12:
        raise ValueError('Real-frequency matrix must be Hermitian')
    vals, vectors = np.linalg.eigh(matrix.real)
    # Lowest real Sturm-Liouville eigenstate is the l=2 branch at fixed s,m.
    angular = float(vals[0])
    vector = vectors[:, 0]
    vector *= 1 if vector[0] >= 0 else -1
    eq, eqx, _ = basis(np.array([0.]), lmax)
    return dict(A=angular, lam=angular+c*c-4*c,
                s0=float((vector@eq)[0]), s1=float(-(vector@eqx)[0]), vector=vector)


def main():
    x, weights = roots_legendre(240)
    rows = []
    for c in (-1.8, -.9, -.35, 0., .35, .9, 1.8):
        runs = []
        for lmax in (12, 18, 24):
            sol = solve(c, lmax)
            y, dy, ddy = (sol['vector']@b for b in basis(x, lmax))
            potential = c*c*x*x+4*c*x-2+sol['A']-(2-2*x)**2/(1-x*x)
            residual = (1-x*x)*ddy-2*x*dy+potential*y
            norm = float(np.sum(weights*y*y))
            error = float(np.sqrt(np.sum(weights*residual**2)))
            assert abs(norm-1) < 1e-11
            runs.append(dict(lmax=lmax, A=sol['A'], lam=sol['lam'],
                             s0=sol['s0'], s1=sol['s1'], norm=norm, ode_residual_l2=error))
        diff = max(abs(runs[-1][k]-runs[-2][k]) for k in ('A', 'lam', 's0', 's1'))
        assert diff < 1e-11 and runs[-1]['ode_residual_l2'] < 1e-10
        rows.append(dict(c=c, runs=runs, last_cutoff_max_difference=diff))
    zero = solve(0.)
    assert abs(zero['A']-4) < 1e-13
    assert abs(zero['s0']-np.sqrt(5/2)/4) < 1e-13
    assert abs(zero['s1']+np.sqrt(5/2)/2) < 1e-13
    out = Path('data/derived/direct-wave-angular-gate-v1')
    out.mkdir(exist_ok=False)
    report = dict(scope='Real-frequency angular gate only; no physical radial solution or waveform',
                  qnm_version=qnm.__version__, normalization='integral_-1^1 |S(x)|^2 dx = 1',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), rows=rows)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
