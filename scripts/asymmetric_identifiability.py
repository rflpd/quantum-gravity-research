"""A hold-time sweep cannot separate phase scaling from two free nuisances."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scripts.asymmetric_phase_audit import phase, rates, H

BASE = np.array([.02, .04, .0593, .0593*np.sqrt(2)])
HOLDS = np.array([0., 2., 4., 8.])


def components(z):
    p = BASE.astype(np.result_type(z, float))
    p[2] += z
    p[3] -= z
    if np.real(p[2]) <= .05 or np.real(p[3]) <= .05:
        raise ValueError('Source center inside arm interval')
    q = rates(p)[1]
    return np.array([q, phase(p)-H*q])


def finite_match(alpha, holds=HOLDS):
    q, r = components(0.)
    z = brentq(lambda z: components(z)[0]-(1+alpha)*q,
               -.001, .001, xtol=1e-15)
    qz, rz = components(z)
    b = (1+alpha)*r-rz
    target = (1+alpha)*(np.asarray(holds)*q+r)
    ordinary = np.asarray(holds)*qz+rz+b
    return dict(alpha=alpha, midpoint_offset_m=float(z), readout_offset_rad=float(b),
                max_phase_error=float(max(abs(target-ordinary))),
                target=target.tolist(), ordinary=ordinary.tolist())


def diagnose():
    q, r = components(0.)
    dq, dr = components(1e-20j).imag/1e-20
    fd = (components(1e-7)-components(-1e-7))/2e-7
    j = np.column_stack([HOLDS*q+r, (HOLDS*dq+dr)*.001, np.ones(len(HOLDS))])
    nuisance = j[:, 1:]
    coefficients = np.linalg.lstsq(nuisance, j[:, 0], rcond=None)[0]
    remainder = j[:, 0]-nuisance@coefficients
    singular = np.linalg.svd(j, compute_uv=False)
    known_b = np.linalg.svd(j[:, :2], compute_uv=False)
    rows = [finite_match(a) for a in (-.01, .01)]
    derivative_error = float(max(abs((fd-[dq, dr])/[dq, dr])))
    return dict(Q=float(q), R=float(r), Qprime=float(dq), Rprime=float(dr),
                known_readout_determinant=float(q*dr-r*dq),
                jacobian=j.tolist(), singular_values=singular.tolist(),
                known_readout_singular_values=known_b.tolist(),
                rank=int(sum(singular > singular[0]*1e-10)),
                known_readout_rank=int(sum(known_b > known_b[0]*1e-10)),
                projected_signal_norm=float(np.linalg.norm(remainder)),
                derivative_relative_error=derivative_error, rows=rows,
                passed=bool(derivative_error<1e-7 and np.linalg.norm(remainder)<1e-12
                            and sum(singular > singular[0]*1e-10)==2
                            and sum(known_b > known_b[0]*1e-10)==2
                            and all(row['max_phase_error']<1e-10 for row in rows)))


def main():
    root = Path(__file__).resolve().parents[1]
    prior = root/'data/derived/asymmetric-phase-audit-v1/design.json'
    for path, expected in json.loads(prior.read_text())['hashes'].items():
        assert hashlib.sha256((root/path).read_bytes()).hexdigest() == expected
    paths = [prior, Path(__file__), root/'scripts/asymmetric_phase_audit.py',
             root/'docs/asymmetric_identifiability_protocol_20260925.md',
             root/'tests/test_asymmetric_identifiability.py']
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/asymmetric-identifiability-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, holds=HOLDS.tolist(),
        geometry=BASE.tolist(), nuisance_position_unit_m=.001), indent=2)+'\n')
    result = diagnose()
    assert all(hashlib.sha256((root/path).read_bytes()).hexdigest() == h for path, h in hashes.items())
    (out/'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
