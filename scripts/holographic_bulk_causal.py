#!/usr/bin/env python3
"""Canonical fold controls and the actual interior Rindler modular pole."""

import argparse
import json

import mpmath as mp
import numpy as np
from scipy.linalg import eigh

from entropy_remainder_bounds import ROOT, sha
from holographic_moving_fourpoint import verify_report
import holographic_model_sources as archive

OUT = ROOT/'data/derived/holographic-bulk-causal-v1/report.json'
CASES = (('1.2', '.4', '0', '.7'), ('2', '-.3', '.2', '1.2'),
         ('3', '1', '-.4', '2.2'))
REALTIME_RECEIPTS = {
    'data/raw/holographic-bulk-causal-v1/0805.0150v2.pdf':
        'dffbb41c3d0d0b861a94a298bda6f72a77dfdc9429712c18ff1c58036aa25298',
    'data/derived/holographic-bulk-causal-v1/0805.0150v2.txt':
        '511bfd67d1ab093385730413a489158e38e0ea4e4888606151866bce23b43eb4',
}


def realtime_source():
    for path, expected in REALTIME_RECEIPTS.items():
        if sha(ROOT/path) != expected:
            raise ValueError(f'Real-time source checksum mismatch: {path}')
    return dict(url='https://arxiv.org/pdf/0805.0150v2', version_date='2008-07-23',
                retrieved='2026-10-04', receipts=dict(REALTIME_RECEIPTS),
                scope='General action-stationary joins, not a graviton-cut proof')


def geometry(rho, y):
    rho, y = mp.mpf(rho), mp.mpf(y)
    if not mp.isfinite(rho) or rho <= 1 or not mp.isfinite(y):
        raise ValueError('Require a finite interior Rindler point rho>1')
    return 2*rho*mp.cosh(y), 2*mp.sqrt(rho*rho-1)


def tau_check(tau):
    tau = mp.mpf(tau)
    if not mp.isfinite(tau) or not 0 < tau < 2*mp.pi:
        raise ValueError('Require source angle in (0,2pi)')
    return tau


def modular_weight(s, tau):
    return 1/(4*mp.sinh((s+1j*tau)/2)**2)


def root_integral(t, rho, y, tau):
    a, b = geometry(rho, y)
    tau = tau_check(tau)

    def pullback(d):
        root = mp.acosh((a-d)/b)
        jacobian = mp.sqrt((a-d)**2-b*b)
        return (modular_weight(t+root, tau)-modular_weight(t-root, tau))/jacobian

    return -mp.pi*mp.diff(pullback, mp.mpf(0), 2)


def pole(t, rho, y, tau):
    a, b = geometry(rho, y)
    tau = tau_check(tau)
    angle = tau-1j*t
    return 6*mp.pi*1j*b*mp.sin(angle)/(a-b*mp.cos(angle))**4


def euclidean_scalar(t, rho, y, tau):
    a, b = geometry(rho, y)
    return (a-b*mp.cos(tau_check(tau)-1j*t))**(-3)


def derivative(function, coords, *indices):
    if not indices:
        return function(*coords)
    axis, *rest = indices

    def varying(value):
        args = list(coords)
        args[axis] = value
        return derivative(function, args, *rest)

    return mp.diff(varying, coords[axis])


def covariant_hessian_minus_metric(function, coords):
    t, rho, y = coords
    r2 = rho*rho-1
    metric = (-r2, 1/r2, rho*rho)
    gamma = {(0, 0, 1): rho/r2, (0, 1, 0): rho/r2,
             (1, 0, 0): rho*r2, (1, 1, 1): -rho/r2,
             (1, 2, 2): -rho*r2, (2, 1, 2): 1/rho, (2, 2, 1): 1/rho}
    df = [derivative(function, coords, i) for i in range(3)]
    value = function(t, rho, y)
    return mp.matrix([[derivative(function, coords, a, b)
                       -sum(gamma.get((c, a, b), 0)*df[c] for c in range(3))
                       -(metric[a]*value if a == b else 0)
                       for b in range(3)] for a in range(3)])


def frobenius(matrix):
    return mp.sqrt(sum(abs(v)**2 for v in matrix))


def regulated_integral(t, rho, y, tau, epsilon):
    a, b = geometry(rho, y)
    tau = tau_check(tau)
    epsilon = mp.mpf(epsilon)
    if not mp.isfinite(epsilon) or epsilon <= 0:
        raise ValueError('Require a finite positive regulator')
    angle = tau-1j*t
    upper = (a-b)/epsilon

    def integrand(u):
        d = epsilon*u
        smooth = -1j*b*mp.sin(angle)/(a-d-b*mp.cos(angle))**2
        return -2*(3*u*u-1)/(epsilon**2*(u*u+1)**3)*smooth

    cuts = [mp.ninf]+[mp.mpf(v) for v in (-100, -10, -1, 0, 1, 10, 100) if v < upper]+[upper]
    return mp.quad(integrand, cuts)


def pair(value):
    return [float(mp.re(value)), float(mp.im(value))]


def rindler_controls():
    rows = []
    with mp.workdps(60):
        for case in CASES:
            rho, y, t, tau = map(mp.mpf, case)
            actual, target = root_integral(t, rho, y, tau), pole(t, rho, y, tau)
            coords = [t, rho, y]
            tensor = covariant_hessian_minus_metric(lambda tt, rr, yy: root_integral(tt, rr, yy, tau), coords)
            pole_tensor = covariant_hessian_minus_metric(lambda tt, rr, yy: pole(tt, rr, yy, tau), coords)
            boost = 2*mp.pi*mp.diff(lambda tt: euclidean_scalar(tt, rho, y, tau), t)
            a, b = geometry(rho, y)
            rows.append(dict(parameters=list(case), scalar=pair(actual), pole=pair(target),
                             scalar_relative_error=float(abs(actual/target-1)),
                             boost_relative_error=float(abs(boost/target-1)),
                             tensor_relative_error=float(frobenius(tensor-pole_tensor)/frobenius(pole_tensor)),
                             tensor_norm=float(frobenius(pole_tensor)),
                             causal_gap=float(mp.acosh(a/b)),
                             reversed_order_relative_error=float(abs(-actual/target-1)),
                             regulated=[]))
            for epsilon in ('1e-3', '3e-4', '1e-4'):
                value = regulated_integral(t, rho, y, tau, epsilon)
                rows[-1]['regulated'].append(dict(epsilon=epsilon, integral=pair(value),
                                                   relative_error=float(abs(value/target-1))))
    return rows


def continued_g(r):
    x = (1+mp.cosh(r))/2
    return (3*(2*x-3)/(32*mp.pi*x**mp.mpf('2.5')*mp.sqrt(x-1))
            -3/(10*mp.pi)*mp.hyp2f1(2, 4, mp.mpf('3.5'), 1-x))


def radial_projector(r):
    return (2*mp.cosh(r)**2-3*mp.cosh(r)+1)/(mp.pi*mp.sinh(r)**5)


def applied_radial_operator(r):
    return mp.mpf(2)/3*(mp.diff(continued_g, r, 2)
                       +6*mp.coth(r)*mp.diff(continued_g, r)+8*continued_g(r))


def projector_discontinuity_controls():
    rows = []
    with mp.workdps(60):
        for theta in map(mp.mpf, ('.4', '.9', '1.3')):
            target = 2*(2*mp.cos(theta)**2-3*mp.cos(theta)+1)/(mp.pi*mp.sin(theta)**5)
            checks = []
            for epsilon in map(mp.mpf, ('1e-3', '1e-4', '1e-5')):
                r = epsilon+1j*theta
                value = 1j*(radial_projector(r)-radial_projector(mp.conj(r)))
                checks.append(dict(epsilon=float(epsilon), discontinuity=pair(value),
                                   relative_error=float(abs(value/target-1))))
            r = mp.mpf('1e-5')+1j*theta
            propagated = 1j*(applied_radial_operator(r)-applied_radial_operator(mp.conj(r)))
            source = 1j*(radial_projector(r)-radial_projector(mp.conj(r)))
            rows.append(dict(theta=float(theta), analytic_limit=float(target), checks=checks,
                             full_kernel_equation_error=float(abs(propagated/source-1))))
    return rows


def oscillator(dimension, omega):
    lowering = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    q = (lowering+lowering.T)/np.sqrt(2*omega)
    energies = omega*(np.arange(dimension)+.5)
    return q.astype(complex), energies


def free_state(energies, beta):
    if beta is None:
        probabilities = np.zeros(len(energies))
        probabilities[0] = 1
    else:
        probabilities = np.exp(-beta*(energies-energies.min()))
        probabilities /= probabilities.sum()
    return probabilities


def free_operator(operator, energies, time):
    return operator*np.exp(1j*(energies[:, None]-energies[None, :])*time)


def causal_expectation(a, b, probabilities):
    return 1j*np.dot(probabilities, np.diag(a@b-b@a))


def fold(time, beta, order=80):
    qh, eh = oscillator(5, 1.3)
    qp, ep = oscillator(8, .8)
    composite = qp@qp-np.eye(8)/(2*.8)
    rh, rp = free_state(eh, beta), free_state(ep, beta)
    qs = free_operator(composite, ep, time)
    nodes, weights = np.polynomial.legendre.leggauss(order)
    answer = 0j
    for node, weight in zip(nodes, weights):
        u = time*(node+1)/2
        ch = causal_expectation(qh, free_operator(qh, eh, u), rh)
        cq = causal_expectation(free_operator(composite, ep, u), qs, rp)
        answer -= .5*time*weight/2*ch*cq
    return answer


def exact_values(coupling, time, beta, interacting_state):
    qh, eh = oscillator(5, 1.3)
    qp, ep = oscillator(8, .8)
    a = np.kron(qh, np.eye(8))
    q = np.kron(np.eye(5), qp@qp-np.eye(8)/(2*.8))
    h = np.diag((eh[:, None]+ep[None, :]).ravel())-coupling/2*(a@q)
    energy, vectors = eigh(h)
    u = (vectors*np.exp(-1j*energy*time))@vectors.conj().T
    qs = u.conj().T@q@u
    if interacting_state:
        rho = (vectors*free_state(energy, beta))@vectors.conj().T
    else:
        rho = np.diag(np.kron(free_state(eh, beta), free_state(ep, beta)))
    return 1j*np.trace(rho@(a@qs-qs@a)), np.trace(rho@a@qs)


def canonical_controls():
    rows = []
    for beta in (None, 2.):
        for time in (-1.1, -.3, .3, 1.1):
            target = fold(time, beta)
            checks = []
            for coupling in (1e-4, 5e-5):
                derivatives = []
                for preparation in (False, True):
                    plus = exact_values(coupling, time, beta, preparation)[0]
                    minus = exact_values(-coupling, time, beta, preparation)[0]
                    derivatives.append((plus-minus)/(2*coupling))
                checks.append(dict(step=coupling, fixed_state=pair(derivatives[0]),
                                   interacting_state=pair(derivatives[1]),
                                   fixed_error=float(abs(derivatives[0]-target)),
                                   interacting_error=float(abs(derivatives[1]-target)),
                                   state_difference=float(abs(derivatives[0]-derivatives[1]))))
            rows.append(dict(beta=beta, time=time, fold=pair(target), checks=checks,
                             reversed_sign_difference=float(abs(2*target)),
                             omitted_half_difference=float(abs(target))))
    coupling = 5e-5
    wightman = []
    for preparation in (False, True):
        plus = exact_values(coupling, 0., None, preparation)[1]
        minus = exact_values(-coupling, 0., None, preparation)[1]
        wightman.append((plus-minus)/(2*coupling))
    return dict(cases=rows, equal_time_wightman=dict(fixed_state=pair(wightman[0]),
                prepared_state=pair(wightman[1]), difference=float(abs(wightman[1]-wightman[0]))))


def make_report():
    rindler = rindler_controls()
    canonical = canonical_controls()
    projector = projector_discontinuity_controls()
    gates = dict(
        scalar_modular_pole=all(r['scalar_relative_error'] < 1e-30 for r in rindler),
        boost_derivative=all(r['boost_relative_error'] < 1e-30 for r in rindler),
        tensor_modular_pole=all(r['tensor_relative_error'] < 1e-25 for r in rindler),
        nonzero_tensor=all(r['tensor_norm'] > 1e-8 for r in rindler),
        regulated_discontinuity=all(r['regulated'][-1]['relative_error'] < 1e-2 for r in rindler),
        regulated_convergence=all(all(a['relative_error'] > b['relative_error']
            for a, b in zip(r['regulated'], r['regulated'][1:])) for r in rindler),
        reverse_order_rejected=all(r['reversed_order_relative_error'] > 1 for r in rindler),
        pointwise_zero_rejected=all(abs(complex(*r['pole'])) > 1e-8 for r in rindler),
        canonical_fold=all(c['fixed_error'] < 1e-7 for r in canonical['cases'] for c in r['checks']),
        commutator_preparation_cancels=all(max(c['interacting_error'], c['state_difference']) < 1e-7
            for r in canonical['cases'] for c in r['checks']),
        sign_and_half_rejected=all(min(r['reversed_sign_difference'], r['omitted_half_difference']) > 1e-6
            for r in canonical['cases']),
        wightman_preparation_required=canonical['equal_time_wightman']['difference'] > 1e-3,
        actual_projector_discontinuity=all(r['checks'][-1]['relative_error'] < 1e-6 for r in projector),
        projector_regulator_convergence=all(all(a['relative_error'] > b['relative_error']
            for a, b in zip(r['checks'], r['checks'][1:])) for r in projector),
        continued_full_kernel_equation=all(r['full_kernel_equation_error'] < 1e-40 for r in projector),
        homogeneous_only_cut_rejected=all(abs(r['analytic_limit']) > 1e-4 for r in projector),
    )
    files = [ROOT/'docs/holographic_bulk_causal_protocol_20261004.md',
             ROOT/'docs/holographic_bulk_causal_argument_20261004.md',
             ROOT/'docs/holographic_bulk_causal_review_20261004.md',
             ROOT/'scripts/holographic_bulk_causal.py', ROOT/'tests/test_holographic_bulk_causal.py',
             ROOT/'data/derived/holographic-bulk-inverse-v1/report.json']
    return dict(schema='holographic-bulk-causal-v1', primary_sources=archive.sources(),
                realtime_source=realtime_source(),
                provenance={str(p.relative_to(ROOT)): sha(p) for p in files},
                conventions=dict(causal='i<[A,B]>', positive_frequency='tau=epsilon+i t',
                                 interaction_hamiltonian='-g h T/2', fold_factor=-.5),
                rindler=rindler, canonical_control=canonical, actual_projector=projector, gates=gates,
                all_gates_pass=all(gates.values()),
                scope=dict(interior_modular_pole=True, regulated_discontinuity=True,
                           finite_canonical_fold=True, physical_AdS3_fold=False,
                           homogeneous_covariant_TT_mode_only_cut=False,
                           horizon_distribution=False, hw_charge=False,
                           selected_diagram=False, full_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), report)
        print('Causal report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
        print(OUT)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Frozen causal test failed; report retained')


if __name__ == '__main__':
    main()
