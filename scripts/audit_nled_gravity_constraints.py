#!/usr/bin/env python3
"""Exact rational bulk Euler oracle and off-shell Lie-derivative audit."""

from decimal import Decimal, localcontext
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = {
    'data/derived/nled-gravity-constraints-v1/constraints_20260920T152153865909Z.json':
        'deb7d3ec3bed7ca27dc988c99ad20e2fbd293f1de2a2374fd0b01013eeb9acf2',
    'data/derived/nled-gravity-constraints-v1/constraints_20260920T152245208562Z.json':
        'c10759e0e56f039b351aaf04681c381535ca5ea26b6e68049089561e8a59de54'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rational_euler(task, restored):
    r, eta, chi = (F(task[k]) for k in ('radius', 'eta', 'chi'))
    kappa2 = 2*eta/chi**2
    f, fp = 1-(1+eta)/r+eta/r**2, (1+eta)/r**2-2*eta/r**3
    a, family = F(3, 2)/kappa2, task['family']
    def d(field, nt=0, nr=0):
        i = ('h0', 'h1', 'p0', 'p1', 'G', 's').index(field)
        if not restored and field in ('G', 's'):
            return F(0)
        return F((-1)**(i+nr+family*nt)*(i+1)*(1+nt+2*nr+family), 37)
    w = d('h0', nr=1)-d('h1', nt=1)-2*d('h0')/r
    wr = d('h0', nr=2)-d('h1', 1, 1)-2*d('h0', nr=1)/r+2*d('h0')/r**2
    wt = d('h0', 1, 1)-d('h1', nt=2)-2*d('h0', nt=1)/r
    q = d('p0', nr=1)-d('p1', nt=1)
    qr, qt = d('p0', nr=2)-d('p1', 1, 1), d('p0', 1, 1)-d('p1', nt=2)
    k0, k1 = d('h0')+d('G', nt=1), d('h1')+d('G', nr=1)-2*d('G')/r
    k0t = d('h0', nt=1)+d('G', nt=2)
    k1r = d('h1', nr=1)+d('G', nr=2)-2*d('G', nr=1)/r+2*d('G')/r**2
    v0, v1 = d('p0')+d('s', nt=1)+chi*d('h0')/r**2, d('p1')+d('s', nr=1)+chi*d('h1')/r**2
    v0t = d('p0', nt=1)+d('s', nt=2)+chi*d('h0', nt=1)/r**2
    v1r = d('p1', nr=1)+d('s', nr=2)+chi*d('h1', nr=1)/r**2-2*chi*d('h1')/r**3
    return [-4*a*w/r+8*a*k0/(r**2*f)+6*chi*v0/(f*r**2)-2*a*wr,
            -8*a*f*k1/r**2-6*chi*f*v1/r**2+2*a*wt,
            6*v0/f-2*r*q-r**2*qr, -6*f*v1+r**2*qt,
            8*a/r**2*(fp*k1+f*k1r-k0t/f), 6*(fp*v1+f*v1r-v0t/f)]


def lie_audit(tasks):
    import mpmath as mp
    import nled_gravity_constraints as gravity
    results = []
    with mp.workdps(70):
        for task in tasks:
            r, eta, chi, theta = (gravity.N(task[k]) for k in ('radius', 'eta', 'chi', 'theta'))
            family = task['family']
            wrong = 2*eta/chi**2*mp.mpf('1.01')
            xi, xi_t, xi_r = (mp.mpf(v)/23 for v in (1+family, 3+family, -(2+family)))
            C = mp.sqrt(5/(16*mp.pi))
            S, T = -6*C*mp.sin(theta)**2*mp.cos(theta), -6*C*mp.sin(theta)**3
            coefficient = (2*eta-wrong*chi**2)/(2*r**4)
            expected = mp.matrix(20, 1)
            for i, j, component in ((0, 3, -xi_t*S), (1, 3, (-xi_r+2*xi/r)*S), (2, 3, xi*T)):
                expected[4*i+j] = expected[4*j+i] = coefficient*component
            actual = gravity.linearized(r, eta, chi, theta, gravity.gauge_profiles(r, chi, family), wrong)
            error = max(abs(a-b) for a, b in zip(actual, expected))
            if error >= mp.mpf('1e-45'):
                raise ValueError('Off-shell Lie derivative mismatch')
            results.append({'case': {k: v for k, v in task.items() if k != 'dps'},
                            'max_absolute_error': mp.nstr(error, 45)})
    return results


def main():
    config_path = ROOT/'config/discovery_nled_gravity_constraints_v1.json'
    config = json.loads(config_path.read_text())
    for name, expected in config['dependencies'].items():
        if sha(ROOT/name) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    accepted = []
    maximum = Decimal(0)
    checked = 0
    for name, expected in RUNS.items():
        if sha(ROOT/name) != expected:
            raise ValueError('Accepted ledger changed')
        data = json.loads((ROOT/name).read_text())
        if data['config_sha256'] != sha(config_path) or data['dependencies'] != config['dependencies']:
            raise ValueError('Config/ledger mismatch')
        if not data['all_checks_pass'] or data['novelty_claim']:
            raise ValueError('Invalid acceptance or novelty claim')
        if len(data['rows']) != 32 or len({w['pid'] for w in data['worker_timings']}) != 32:
            raise ValueError('Missing tasks/workers')
        if any(w['native_threads'] != 1 for w in data['worker_timings']):
            raise ValueError('Unexpected native threads')
        if any(data[k] is not None for k in ('raw_Einstein_Hilbert_boundary_matching',
                                           'complete_NLED_curvature_action', 'quantum_scattering_correction')):
            raise ValueError('Scope expanded beyond calibration')
        with localcontext() as context:
            context.prec = 70
            for row in data['rows']:
                for mode in ('fixed', 'restored'):
                    reference = rational_euler(row['task'], mode == 'restored')
                    for value, target in zip(row['responses'][mode]['action_euler'], reference, strict=True):
                        exact = Decimal(target.numerator)/Decimal(target.denominator)
                        error = abs(Decimal(value)-exact)/max(Decimal(1), abs(exact))
                        if error >= Decimal('1e-35'):
                            raise ValueError('Rational Euler oracle mismatch')
                        maximum = max(maximum, error)
                        checked += 1
        accepted.append(data)
    scientific = [{k: v for k, v in d.items() if k not in ('created_utc', 'elapsed_seconds', 'worker_timings')} for d in accepted]
    if scientific[0] != scientific[1]:
        raise ValueError('Scientific replay mismatch')
    lie = lie_audit([row['task'] for row in accepted[0]['rows'] if row['task']['dps'] == 50])
    print(json.dumps({'schema': 'nled-gravity-independent-audit-v1', 'all_checks_pass': True,
                      'exact_scientific_replay': True, 'rational_euler_entries_checked': checked,
                      'maximum_normalized_rational_error_at_45_digit_storage': str(maximum),
                      'rational_independence': 'Explicit canonical momenta with Fraction/Decimal; no production evaluator',
                      'off_shell_lie_checks': lie, 'novelty_claim': False}, indent=2))


if __name__ == '__main__':
    main()
