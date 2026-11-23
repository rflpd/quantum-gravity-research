#!/usr/bin/env python3
"""Fixed-vector EH gauge identity and actual-source second surface charge."""

import argparse
import json
from functools import lru_cache

import numpy as np
import mpmath as mp
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_surface as surface

OUT = ROOT / 'data/derived/holographic-bulk-gauge-source-v1/report.json'


@lru_cache(maxsize=1)
def symbolic_controls():
    t, z, x = coords = sp.symbols('t z x', real=True)
    g = sp.diag(-1, 1, 1) / z**2
    inv = g.inv()
    volume = z**-3
    simp = sp.cancel
    gamma = [[[simp(sum(inv[a, d] * (sp.diff(g[d, c], coords[b])
              + sp.diff(g[d, b], coords[c]) - sp.diff(g[b, c], coords[d]))
              for d in range(3)) / 2) for c in range(3)]
              for b in range(3)] for a in range(3)]

    def derivative(h):
        return [sp.Matrix(3, 3, lambda a, b: simp(sp.diff(h[a, b], coords[c])
            - sum(gamma[d][c][a]*h[d, b] + gamma[d][c][b]*h[a, d]
                  for d in range(3)))) for c in range(3)]

    def p_current(a, b):
        da, db = derivative(a), derivative(b)

        def p(h, dh, c):
            return sum(inv[c, c]*inv[i, i]*inv[j, j]*(
                h[i, j]*dh[j][c, i] - h[i, j]*dh[c][i, j]/2
                - h[c, i]*dh[i][j, j]/2 - h[i, i]*dh[j][c, j]/2
                + h[i, i]*dh[c][j, j]/2) for i in range(3) for j in range(3))

        return sp.Matrix([simp(p(a, db, c)-p(b, da, c)) for c in range(3)])

    zeta = sp.Matrix([t+z*x, z*z+x, t*z+x*x])
    dzeta = sp.Matrix(3, 3, lambda a, b: simp(sp.diff(zeta[b], coords[a])
        + sum(gamma[b][a][c]*zeta[c] for c in range(3))))
    lie = sp.Matrix(3, 3, lambda a, b: simp(sum(zeta[c]*sp.diff(g[a, b], coords[c])
        + g[c, b]*sp.diff(zeta[c], coords[a])
        + g[a, c]*sp.diff(zeta[c], coords[b]) for c in range(3))))
    f = z**3*(1+t+x+t*x+(t*t+x*x)/2)
    hessian = sp.Matrix(3, 3, lambda a, b: simp(sp.diff(f, coords[a], coords[b])
        - sum(gamma[c][a][b]*sp.diff(f, coords[c]) for c in range(3))))
    fields = {'descendant': hessian-g*f, 'conformal': g*z*z*(1+t*x)}
    rows = {}
    for name, h in fields.items():
        dh = derivative(h)
        trace = simp(sp.trace(inv*h))
        theta = sp.Matrix([simp(sum(inv[a, a]*inv[b, b]*dh[b][a, b]
            for b in range(3))-inv[a, a]*sp.diff(trace, coords[a])) for a in range(3)])
        dg = [[[simp(sum(inv[a, d]*(dh[b][d, c]+dh[c][d, b]-dh[d][b, c])
                for d in range(3))/2) for c in range(3)] for b in range(3)] for a in range(3)]

        def cov_dg(c, a, b, d):
            return simp(sp.diff(dg[a][b][d], coords[c]) + sum(
                gamma[a][c][e]*dg[e][b][d] - gamma[e][c][b]*dg[a][e][d]
                - gamma[e][c][d]*dg[a][b][e] for e in range(3)))

        ricci = sp.Matrix(3, 3, lambda a, b: simp(sum(
            cov_dg(c, c, a, b)-cov_dg(b, c, a, c) for c in range(3))))
        scalar = simp(sp.trace(inv*ricci)+2*trace)
        einstein = (ricci+2*h-g*scalar/2).applyfunc(simp)
        hu = inv*h*inv
        chi = []
        for c in range(3):
            delta_q = -sum(sp.LeviCivita(a, b, c)*volume*(
                trace*inv[a, a]*dzeta[a, b]/2
                - sum(hu[a, d]*dzeta[d, b] for d in range(3))
                + inv[a, a]*sum(dg[b][a][d]*zeta[d] for d in range(3)))
                for a in range(3) for b in range(3))
            contraction = sum(zeta[d]*sp.LeviCivita(a, d, c)*volume*theta[a]
                              for a in range(3) for d in range(3))
            chi.append(simp(delta_q-contraction))
        dchi = sp.Matrix([simp(sum(sp.LeviCivita(a, i, j)*sp.diff(chi[j], coords[i])
            for i in range(3) for j in range(3))/volume) for a in range(3)])
        current = p_current(h, lie)
        stress = (2*inv*einstein*zeta).applyfunc(simp)
        residual = (current+dchi+stress).applyfunc(simp)
        point = {t: sp.Rational(1, 5), z: sp.Rational(7, 5), x: sp.Rational(-2, 5)}
        rows[name] = dict(identity_residual=[str(v) for v in residual],
            source_at_point=[float(v.subs(point)) for v in stress],
            current_at_point=[float(v.subs(point)) for v in current],
            omitted_source_nonzero=any(v != 0 for v in stress),
            reversed_charge_nonzero=any(simp(v) != 0 for v in current-dchi+stress),
            theta_nonzero=any(v != 0 for v in theta),
            trace=str(trace),
            descendant_einstein_residual=([str(v) for v in (einstein-h/2).applyfunc(simp)]
                if name == 'descendant' else None))

    # At the bifurcation surface the regular-chart connection vanishes.
    fp, fm, fy, k = sp.symbols('Fp Fm Fy k', real=True)
    g0 = sp.Matrix([[0, sp.Rational(1, 2), 0], [sp.Rational(1, 2), 0, 0], [0, 0, 1]])
    gi = g0.inv()
    vector = -k*gi*sp.Matrix([fp, fm, fy])/2
    ds = -k*sp.Matrix([2*sp.pi*fp, -2*sp.pi*fm, 0])
    theta = -2*gi*ds
    delta_gamma = [[[sum(gi[a, d]*(g0[d, c]*ds[b]+g0[d, b]*ds[c]-g0[b, c]*ds[d])
                    for d in range(3))/2 for c in range(3)] for b in range(3)] for a in range(3)]
    delta_q_y = -sum(sp.LeviCivita(a, b, 2)*sp.Rational(1, 2)*gi[a, d]
        * delta_gamma[b][d][e]*vector[e] for a in range(3) for b in range(3)
        for d in range(3) for e in range(3))
    contraction_y = sum(vector[d]*sp.LeviCivita(a, d, 2)*sp.Rational(1, 2)*theta[a]
                        for a in range(3) for d in range(3))
    charge = sp.simplify(delta_q_y-contraction_y)
    rows['bifurcation'] = dict(scaled_charge=str(charge),
        expected_scaled_charge=str(-4*sp.pi*k*k*fp*fm),
        residual=str(sp.simplify(charge+4*sp.pi*k*k*fp*fm)),
        delta_Q=str(sp.simplify(delta_q_y)),
        contraction_theta=str(sp.simplify(contraction_y)),
        scale='16piG times chi; epsilon_pmY=+1/2; B=-kgq vanishes at X')
    return rows


def second_charge_density(y, ns, nphi):
    aa, _, c, weight = surface.source_data(y, ns, nphi)
    fp = -6*surface.prepared.BALL**3*np.sum(weight*c.real/aa**4, axis=-1)
    return -9*fp*fp/8


def charge(ns, nphi, ny, limit):
    y, w = surface.quadrature(ny, (-limit, limit))
    return float(np.dot(w, second_charge_density(y, ns, nphi)))


def numerical_controls():
    grids = ((24, 48, 128, 8), (40, 80, 128, 8), (64, 128, 128, 8),
             (64, 128, 192, 8), (64, 128, 192, 10))
    values = [dict(configuration=list(c), charge_over_G=charge(*c)) for c in grids]
    refined = values[2]['charge_over_G']
    b, eta, weights = surface.prepared.source_grid(24, 48)
    jets = []
    with mp.workdps(40):
        a = mp.mpf(surface.prepared.BALL)
        nodes = [(mp.mpf(bb), mp.mpf(ee), mp.mpf(w)) for bb, ee, w in zip(b, eta, weights)]

        def unsplit(p, m, y):
            answer = 0
            for bb, ee, w in nodes:
                aa = mp.cosh(y)*(a*a+bb*bb+ee*ee)-2*a*bb*mp.sinh(y)
                c = (bb*bb+ee*ee-a*a)/2-1j*a*ee
                answer += w*a**3/(mp.sqrt(1+p*m)*aa+p*c+m*mp.conj(c))**3
            return 2*mp.re(answer)

        for y in (-.4, 0., .7):
            yy = mp.mpf(y)
            fp = mp.diff(lambda p: unsplit(p, 0, yy), mp.mpf(0))
            fm = mp.diff(lambda m: unsplit(0, m, yy), mp.mpf(0))
            expected = float(-9*fp*fm/8)
            actual = float(second_charge_density(y, 24, 48))
            jets.append(dict(y=y, fp=float(fp), fm=float(fm),
                reflection_error=float(abs(fp-fm)),
                relative_error=abs(actual/expected-1)))
    coarse = second_charge_density(.7, 24, 48)
    medium = second_charge_density(.7, 40, 80)
    return dict(charges=values, independent_source_jets=jets,
        coarse_point_relative_change=float(abs(coarse/medium-1)),
        source_relative_change=abs(values[1]['charge_over_G']/refined-1),
        transverse_relative_change=abs(values[3]['charge_over_G']/refined-1),
        tail_relative_change=abs(values[4]['charge_over_G']/values[3]['charge_over_G']-1))


def make_report():
    symbolic, numerical = symbolic_controls(), numerical_controls()
    gates = dict(exact_gauge_source_identity=all(
        row['identity_residual'] == ['0']*3 for name, row in symbolic.items() if name != 'bifurcation'),
        descendant_einstein=symbolic['descendant']['descendant_einstein_residual'] == ['0']*9,
        source_required=all(symbolic[n]['omitted_source_nonzero'] for n in ('descendant', 'conformal')),
        orientation_required=all(symbolic[n]['reversed_charge_nonzero'] for n in ('descendant', 'conformal')),
        conformal_theta_retained=symbolic['conformal']['theta_nonzero'],
        bifurcation_variation=symbolic['bifurcation']['residual'] == '0',
        independent_source_jets=all(row['relative_error'] < 1e-10
            and row['reflection_error'] < 1e-30 for row in numerical['independent_source_jets']),
        source_refinement=numerical['source_relative_change'] < 1e-6,
        transverse_refinement=numerical['transverse_relative_change'] < 1e-6,
        tail_refinement=numerical['tail_relative_change'] < 1e-6,
        actual_second_charge_nonzero=abs(numerical['charges'][-1]['charge_over_G']) > 1e-12)
    paths = ['docs/holographic_bulk_gauge_source_protocol_20261004.md',
             'scripts/holographic_bulk_gauge_source.py', 'tests/test_holographic_bulk_gauge_source.py',
             'scripts/holographic_bulk_surface.py', 'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_ward.py',
             'data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(schema='holographic-bulk-gauge-source-v1',
        provenance={p: sha(ROOT/p) for p in paths}, symbolic=symbolic, numerical=numerical,
        gates=gates, all_gates_pass=all(gates.values()),
        conventions=dict(current='omegaP=delta_B theta(A)-delta_A theta(B)',
            identity='omegaP(h,Lie_zeta g)=-dchi_zeta(h)-zeta.T_h',
            stress='T_h=delta(G_ab-g_ab)/(8piG)',
            charge='fixed-vector delta Q-i_zeta theta',
            second_charge='chi_V(Lie_xi(-kgF)); k=-3G/sqrt2; increasing Y'),
        scope=dict(bare_gauge_source_identity=True, actual_prepared_second_charge=True,
                   full_semiclassical_transformation=False, physical_selected_diagram=False,
                   complete_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    restored = json.loads(json.dumps(report))
    verify(report, restored)
    if args.verify:
        verify(json.loads(OUT.read_text()), restored)
        print('Full gauge-source report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            json.dump(report, stream, indent=2, sort_keys=True)
            stream.write('\n')
        print(OUT)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gauge-source gate failed; report preserved')


if __name__ == '__main__':
    main()
