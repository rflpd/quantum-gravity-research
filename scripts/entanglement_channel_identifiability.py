"""Known two-qubit counterexample to channel attribution from state alone."""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def state(gravity_phase, nuisance_phase):
    # H*t/hbar = (gravity_phase+nuisance_phase) Z tensor Z on |++>.
    v = np.exp(-1j*(gravity_phase+nuisance_phase)*np.array([1.,-1.,-1.,1.]))/2
    return np.outer(v, v.conj())


def negativity(rho):
    pt = rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    return float(-np.minimum(np.linalg.eigvalsh(pt), 0).sum())


def main():
    theta = .37
    gravity = state(theta, 0)
    nuisance = state(0, theta)
    mixture = state(.12, theta-.12)
    assert np.array_equal(gravity, nuisance)
    assert np.max(np.abs(gravity-mixture)) < 1e-14
    assert np.isclose(np.trace(gravity), 1)
    assert np.linalg.eigvalsh(gravity).min() > -1e-14
    n = negativity(gravity)
    analytic = abs(np.sin(2*theta))/2
    assert abs(n-analytic) < 1e-14
    assert negativity(state(0,0)) < 1e-14
    ranks = []
    for h in [1e-5, 5e-6]:
        da = (state(theta+h,0)-state(theta-h,0))/(2*h)
        db = (state(theta,h)-state(theta,-h))/(2*h)
        jac = np.stack([np.concatenate([v.real.ravel(),v.imag.ravel()]) for v in [da, db]], axis=1)
        singular = np.linalg.svd(jac, compute_uv=False)
        assert singular[1] < 1e-10*singular[0]
        ranks.append(dict(step=h, singular_values=singular.tolist(), rank_at_relative_1e_10=1))
    result = dict(model='Two quantum subsystems; direct coherent ZZ terms with identical operator form',
        assumptions=['Initial |++>, unitary evolution, no decoherence, dimensionless phases',
                     'No classical-gravity mediator is constructed or claimed'],
        total_phase=theta, negativity=n, analytic_negativity=analytic,
        states_identical=True, derivative_checks=ranks,
        conclusion='State identifies only summed phase; channel origin unidentifiable without additional assumptions or controls',
        novelty='Standard quantum mechanics and identifiability, not new physics or resolution of mediator debate')
    dest = ROOT / 'data/derived/entanglement-channel-v1'
    dest.mkdir(parents=True, exist_ok=True)
    path = dest / 'identifiability.json'
    encoded = json.dumps(result, indent=2)+'\n'
    if path.exists():
        assert path.read_text() == encoded
        print('Exact channel-check replay PASS')
    else:
        path.write_text(encoded)
    print(encoded)


if __name__ == '__main__':
    main()
