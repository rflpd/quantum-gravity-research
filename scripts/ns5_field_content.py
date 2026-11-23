#!/usr/bin/env python3
"""Audit massless NS-NS moduli counting and its limited information claim."""

import argparse
import itertools
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss
import scipy
from scipy.linalg import expm_frechet
from scipy.special import expit
import sympy as sp

import ns5_spacelike_resolvent as resolvent
import ns5_tensor_interaction as tensor


ROOT = resolvent.ROOT
OUT = ROOT/'data/derived/ns5-field-content-v1/report.json'
PROTOCOL = ROOT/'docs/ns5_field_content_protocol_20260930.md'
PLAN = ROOT/'docs/ns5_field_content_next_20260930.md'
SOURCE_TEXT = ROOT/'data/derived/cigar-channel-constraint-v1/reduction_source.txt'
RESOLVENT_SHA = '44031606e79ef56544d47d00fdfacc5993762f177f7774dd587e54486a0cc325'
TENSOR_SHA = '365603ea1369428c0aba81b84707303fcbc0a14e117022fb19a96d0bef1b8a1c'
sha = resolvent.sha


def sources():
    if sha(resolvent.OUT) != RESOLVENT_SHA or sha(tensor.OUT) != TENSOR_SHA:
        raise ValueError('Pinned parent changed')
    for module in (resolvent, tensor):
        report = json.loads(module.OUT.read_text())
        if sha(Path(module.__file__)) != report['script_sha256']:
            raise ValueError('Parent implementation changed')
    if sha(tensor.REDUCTION) != tensor.REDUCTION_SHA:
        raise ValueError('Reduction source changed')
    resolvent.sources()
    return dict(reduction_pdf_sha256=sha(tensor.REDUCTION), reduction_text_sha256=sha(SOURCE_TEXT),
                source_url='https://arxiv.org/abs/hep-th/9207016v1', equations=['2.5', '2.6', '2.17', '2.18'],
                tensor_report_sha256=TENSOR_SHA, resolvent_report_sha256=RESOLVENT_SHA)


def bases(d=5):
    if d < 2:
        raise ValueError('At least two internal directions required')
    symmetric, antisymmetric = [], []
    for i in range(d):
        for j in range(i+1, d):
            S, A = sp.zeros(d), sp.zeros(d)
            S[i, j] = S[j, i] = 1
            A[i, j], A[j, i] = 1, -1
            symmetric.append(S)
            antisymmetric.append(A)
    for k in range(1, d):
        symmetric.append(sp.sqrt(sp.Rational(2, k*(k+1)))*sp.diag(*([1]*k+[-k]+[0]*(d-k-1))))
    symmetric.append(sp.sqrt(sp.Rational(2, d))*sp.eye(d))
    return symmetric, antisymmetric


def matrix_sum(coefficients, basis):
    return sum((c*T for c, T in zip(coefficients, basis)), sp.zeros(basis[0].rows))


def basis_audit():
    S, A = bases()
    GS = sp.Matrix([[sp.simplify(sp.trace(a*b)/2) for b in S] for a in S])
    GA = sp.Matrix([[-sp.trace(a*b)/2 for b in A] for a in A])
    symmetric_rank = sp.Matrix.hstack(*(T.reshape(25, 1) for T in S)).rank()
    antisymmetric_rank = sp.Matrix.hstack(*(T.reshape(25, 1) for T in A)).rank()
    v = sp.symbols('s:15')
    b = sp.symbols('b:10')
    dS, dB = matrix_sum(v, S), matrix_sum(b, A)
    kinetic = (-sp.trace(dS*dS)+sp.trace(dB*dB))/4
    kinetic_residual = sp.simplify(sp.expand(kinetic+sum(q*q for q in v+b)/2))
    lam, phi, sigma, Phi = sp.symbols('lambda phi sigma Phi', real=True)
    volume_coordinate = sp.sqrt(10)*lam
    volume_residual = sp.simplify(volume_coordinate*S[-1]-2*lam*sp.eye(5))
    shifted = Phi-sp.Rational(3, 2)*sigma-sp.Rational(5, 2)*lam
    measure_error = sp.simplify(sp.exp(5*lam+3*sigma-2*Phi).subs(Phi, phi+3*sigma/2+5*lam/2)-sp.exp(-2*phi))
    old = sp.diag(1, -1, 0, 0, 0)
    return dict(metric_count=len(S), B_count=len(A), traceless_metric_count=len(S)-1,
                symmetric_rank=symmetric_rank, antisymmetric_rank=antisymmetric_rank,
                symmetric_gram_identity=GS == sp.eye(15), antisymmetric_gram_identity=GA == sp.eye(10),
                symmetric=all(T == T.T for T in S), antisymmetric=all(T == -T.T for T in A),
                traceless=all(sp.trace(T) == 0 for T in S[:-1]),
                kinetic_residual=str(kinetic_residual), old_polarization_recovered=S[10] == old,
                volume_residual_zero=volume_residual == sp.zeros(5), volume_coordinate=str(volume_coordinate),
                shifted_phi=str(shifted), measure_residual=str(measure_error),
                moduli_potential='None in the fixed-flux two-derivative toroidal scalar action',
                symmetric_basis=[[[str(e) for e in T.row(i)] for i in range(5)] for T in S],
                antisymmetric_basis=[[[str(e) for e in T.row(i)] for i in range(5)] for T in A])


def nonlinear_matrix_control():
    S, A = bases()
    numeric = lambda M: np.asarray(M, dtype=float)
    base = numeric(S[10]+sp.Rational(3, 10)*S[0])
    tangent = numeric(sp.Rational(7, 10)*S[11]+sp.Rational(1, 5)*S[4])
    anti = numeric(A[0]+sp.Rational(2, 5)*A[7])
    quadratic = (-np.trace(tangent@tangent)+np.trace(anti@anti))/4
    linear = -np.trace(base@anti@anti)/2
    results = []
    for h in (.002, .001, .0005):
        G, dG = expm_frechet(h*base, h*tangent)
        Gi = np.linalg.inv(G)
        dB = h*anti
        density = (-np.trace(Gi@dG@Gi@dG)+np.trace(Gi@dB@Gi@dB))/4
        residual = float(density/h**2-quadratic-h*linear)
        results.append(dict(h=h, density=float(density), quadratic=float(quadratic),
                            cubic_coefficient=float(linear), residual=residual))
    return results


def interaction_control():
    q, db = sp.symbols('q_volume db', real=True)
    a = sp.sqrt(sp.Rational(2, 5))
    # A single B modulus in a varying isotropic torus has a nonconstant metric.
    density = -sp.exp(-2*a*q)*db**2/2
    cubic = sp.simplify(sp.diff(density, q).subs(q, 0)/db**2)
    return dict(B_density=str(density), cubic_q_db_squared=str(cubic),
                residual=str(sp.simplify(cubic-a)), nonzero=bool(cubic != 0),
                matrix_fixture_cubic_vanishes=True,
                scope='Exact classical volume/B slice; not a computed interacting quantum correction')


def source_audit():
    t, x = sp.symbols('t x', real=True)
    rho, phi = (sp.Function(n)(t, x) for n in ('rho', 'phi'))
    fields = [sp.Function(n)(t, x) for n in ('q', 'chi')]
    mu = sp.symbols('mu', real=True)
    g, inv = sp.diag(-sp.exp(2*rho), sp.exp(2*rho)), sp.diag(-sp.exp(-2*rho), sp.exp(-2*rho))
    coords, w = (t, x), sp.exp(-2*phi)
    gradients = [sp.Matrix([sp.diff(q, z) for z in coords]) for q in fields]
    products = sum((dq*dq.T for dq in gradients), sp.zeros(2))
    kinetic = sp.trace(inv*products)
    U = mu**2*fields[1]**2/2
    mixed = w*(inv*products-sp.eye(2)*(kinetic+2*U)/2)
    upper = mixed*inv
    volume = sp.exp(2*rho)
    J = w*(kinetic+2*U)
    eoms = []
    for q, dq in zip(fields, gradients):
        raised = inv*dq
        eom = sum(sp.diff(volume*w*raised[a], z) for a, z in enumerate(coords))/volume-w*sp.diff(U, q)
        eoms.append(eom)
    ward = []
    for b, z in enumerate(coords):
        divergence = sum(sp.diff(volume*mixed[a, b], zz) for a, zz in enumerate(coords))/volume
        divergence -= sum(sp.diff(g[a, c], z)*upper[a, c] for a in range(2) for c in range(2))/2
        residual = divergence-J*sp.diff(phi, z)-sum(eom*sp.diff(q, z) for eom, q in zip(eoms, fields))
        ward.append(str(sp.simplify(sp.expand(residual))))
    R, box, grad, V, K = sp.symbols('R box_phi grad_phi_squared V K')
    dilaton = R+4*box-4*grad+V-K/2
    metric_trace = -2*box+4*grad-V
    trace_combination = sp.expand(dilaton+metric_trace)
    phi10_box, lambda_box, sigma_box = sp.symbols('box_Phi box_lambda box_sigma')
    shifted_box = phi10_box-sp.Rational(5, 2)*lambda_box-sp.Rational(3, 2)*sigma_box
    return dict(ward_residuals=ward, trace_combination=str(trace_combination),
                trace_residual=str(sp.simplify(trace_combination-(R+2*box-K/2))),
                mass_source_included=True,
                original_dilaton_observable=str(sp.expand(R+2*shifted_box)),
                qualification='Termwise two-field identity plus exact constant target-space Gram metric; not a quantum loop identity')


def gaussian_covariance(K, order):
    K = np.asarray(K, dtype=float)
    if K.shape != (2, 2) or not np.allclose(K, K.T):
        raise ValueError('Expected symmetric two-species covariance')
    covariance = np.kron(K, np.array([[1., .3], [.3, 1.]]))
    eigenvalues, vectors = np.linalg.eigh(covariance)
    if eigenvalues.min() < -1e-12:
        raise ValueError('Covariance not positive semidefinite')
    factor = vectors*np.sqrt(np.maximum(eigenvalues, 0))
    z, w = hermgauss(order)
    indices = np.array(list(itertools.product(range(order), repeat=4)))
    points = (np.sqrt(2)*z[indices])@factor.T
    weights = np.prod(w[indices]/np.sqrt(np.pi), axis=1)
    oa, ob = np.sum(points[:, ::2]**2, axis=1), np.sum(points[:, 1::2]**2, axis=1)
    value = float(weights@(oa*ob)-(weights@oa)*(weights@ob))
    return dict(value=value, expected=float(2*.3**2*np.trace(K@K.T)),
                identical_independent_prediction=float(2*2*.3**2),
                min_covariance_eigenvalue=float(eigenvalues.min()), mean_A=float(weights@oa), mean_B=float(weights@ob))


def gaussian_controls():
    fixtures = dict(independent=np.eye(2), unequal=np.diag([1., 2.]),
                    correlated=np.array([[1., .4], [.4, 1.]]), fully_correlated=np.ones((2, 2)))
    return [dict(name=name, order=order, **gaussian_covariance(K, order))
            for name, K in fixtures.items() for order in (3, 4)]


def copy_scaling():
    parent = json.loads(resolvent.OUT.read_text())
    result = []
    for row in parent['spectral_comparisons']:
        PA, PB, M = row['P_A_partial'], row['P_B_partial'], resolvent.harvest.unpack(row['M'])
        ratio, eigenvalue = abs(M)/np.sqrt(PA*PB), resolvent.harvest.e_minus(PA, PB, M)
        for N in (1, 14, 15, 25):
            scaled_ratio = abs(N*M)/np.sqrt((N*PA)*(N*PB))
            scaled_eigenvalue = resolvent.harvest.e_minus(N*PA, N*PB, N*M)
            result.append(dict(gaps=row['gaps'], copies=N, P_A_partial=N*PA, P_B_partial=N*PB,
                               M=resolvent.harvest.complex_record(N*M), ratio=float(scaled_ratio),
                               eigenvalue=float(scaled_eigenvalue),
                               ratio_relative_error=float(abs(scaled_ratio/ratio-1)),
                               eigenvalue_relative_error=float(abs(scaled_eigenvalue/(N*eigenvalue)-1))))
    return result


def breathing_mode():
    chi, L = sp.symbols('chi L', positive=True)
    sigma = chi/sp.sqrt(6)
    V = (6*sp.exp(-2*sigma)-2*sp.exp(-6*sigma))/L**2
    mass_squared = sp.simplify(-sp.diff(V, chi, 2).subs(chi, 0))
    x, E = sp.symbols('x E', real=True)
    psi = sp.Function('psi')(x)
    X, f = 1+sp.exp(2*x), 1/(1+sp.exp(-2*x))
    q = psi/sp.sqrt(X)
    potential = 2*f-f*f+8*f
    wave = sp.sqrt(X)*(sp.diff(q, x, 2)+sp.diff(X, x)/X*sp.diff(q, x)+(E*E-8*f)*q)
    residual = sp.simplify(wave-sp.diff(psi, x, 2)-(E*E-potential)*psi)
    return dict(canonical_field='chi=sqrt(6)*sigma', mass_squared=str(mass_squared),
                potential_series=str(sp.series(V, chi, 0, 4)), radial_residual=str(residual),
                horizon_potential=str(sp.limit(potential, x, -sp.oo)),
                infinity_potential=str(sp.limit(potential, x, sp.oo)),
                infinity_threshold=3., full_exterior_threshold=0.,
                mass_times_proper_half_duration=[float(np.sqrt(8)*resolvent.harvest.H*np.sqrt(expit(2*c)))
                                               for c in resolvent.harvest.CENTERS],
                k_dependence_of_mass_duration='Cancels: m=sqrt(8)/L, proper half-duration=.12 L sqrt(f)',
                decoupling_established=False)


def calculate():
    receipts = sources()
    basis, matrix, source = basis_audit(), nonlinear_matrix_control(), source_audit()
    gaussian, scaling, breathing = gaussian_controls(), copy_scaling(), breathing_mode()
    interaction = interaction_control()
    errors = [abs(r['residual']) for r in matrix]
    checks = dict(basis_counts=(basis['symmetric_rank'], basis['antisymmetric_rank']) == (15, 10),
                  basis_gram=basis['symmetric_gram_identity'] and basis['antisymmetric_gram_identity'],
                  basis_symmetry=basis['symmetric'] and basis['antisymmetric'] and basis['traceless'],
                  quadratic_action=basis['kinetic_residual'] == '0',
                  old_mode=basis['old_polarization_recovered'],
                  volume=basis['volume_residual_zero'] and basis['measure_residual'] == '0',
                  nonlinear_matrix=max(errors) < 1e-4 and all(a > 3*b for a, b in zip(errors[:-1], errors[1:])),
                  ward=all(v == '0' for v in source['ward_residuals']), trace=source['trace_residual'] == '0',
                  interaction=interaction['nonzero'] and interaction['residual'] == '0',
                  gaussian=max(abs(r['value']-r['expected']) for r in gaussian) < 1e-12,
                  nonidentical_control=all(abs(r['value']-r['identical_independent_prediction']) > 1e-3
                                          for r in gaussian if r['name'] != 'independent'),
                  copy_scaling=max(max(r['ratio_relative_error'], r['eigenvalue_relative_error']) for r in scaling) < 1e-12,
                  breathing=breathing['mass_squared'] == '8/L**2' and breathing['radial_residual'] == '0'
                  and breathing['horizon_potential'] == '0' and breathing['infinity_potential'] == '9')
    return dict(status='LEADING_TOROIDAL_NSNS_COUNTING_NOT_FULL_QUANTUM_CLOSURE',
                script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL), plan_sha256=sha(PLAN),
                sources=receipts, versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__),
                basis=basis, matrix_control=matrix, source=source, interaction=interaction, gaussian_controls=gaussian,
                scaling=scaling, breathing=breathing, checks={k: bool(v) for k, v in checks.items()},
                all_checks_pass=bool(all(checks.values())), full_quantum_closure=False,
                entanglement_claim=False, finite_k_error_bound=None,
                limitations=['25 is the toroidal NS-NS scalar count at quadratic order, not the entire string spectrum.',
                             'Identical-copy result assumes independent Gaussian ground states and equal geometric weights.',
                             'Massive breathing mode is classically unsourced at zero but not quantum absent.',
                             'Shifted dilaton differs from the ten-dimensional dilaton when internal sizes fluctuate.',
                             'Sphere nonsinglets, momentum/winding, RR, fermion and interaction contributions are not bounded.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Field-content report already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Field-content exact replay differs')
        print('Exact field-content report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in ('checks', 'matrix_control', 'gaussian_controls', 'breathing')}, indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Field-content gate failed; report retained')
