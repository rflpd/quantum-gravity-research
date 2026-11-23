#!/usr/bin/env python3
"""Mechanical checks of CG7--10; not a continuum/radiation-limit proof."""
import hashlib
import json
from pathlib import Path
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/holographic-causal-fold-20261026/checks-v1.json'
mp.mp.dps = 70


def chart(t, v, u, a):
    den = mp.cosh(v)*mp.cosh(u)+mp.cosh(t)
    return [a*mp.sinh(t)/den, a*mp.cosh(v)*mp.sinh(u)/den,
            a*mp.sinh(v)/den]


def matrix(t, v, u):
    ct, st, cv, sv, cu, su = (mp.cosh(t), mp.sinh(t), mp.cosh(v),
                              mp.sinh(v), mp.cosh(u), mp.sinh(u))
    den = cv*cu+ct
    return mp.matrix([[1+ct*cu*cv, -st*sv*cu, -st*su],
                      [-st*su*cv, su*sv*ct, ct*cu+cv],
                      [-st*sv, ct*cv+cu, -su*sv]])/den


def norm(m):
    return max(abs(x) for x in m)


def main():
    a = mp.tan(mp.pi/8)
    eta = mp.diag([-1, 1, 1])
    chart_error = mp.mpf('0')
    lorentz_error = mp.mpf('0')
    bad_error = mp.mpf('0')
    for t, v, u in [('0.4', '0.7', '-0.3'), ('-2.1', '1.5', '0.8'),
                    ('3.2', '4.1', '-1.2')]:
        t, v, u = map(mp.mpf, (t, v, u))
        point = chart(t, v, u, a)
        scale = [mp.sinh(v), mp.sinh(v), mp.tanh(v)]
        exact = matrix(t, v, u)
        derived = mp.matrix(3, 3)
        for i in range(3):
            for j in range(3):
                def component(q):
                    args = [t, v, u]
                    args[j] = q
                    return chart(*args, a)[i]
                derived[i, j] = mp.diff(component, [t, v, u][j])*scale[j]/point[2]
        chart_error = max(chart_error, norm(exact-derived))
        lorentz_error = max(lorentz_error, norm(exact.T*eta*exact-eta))
        bad = exact.copy()
        bad[0, 1] = -bad[0, 1]
        bad_error = max(bad_error, norm(bad-derived))

    asymptotics = []
    for qa_s, qc_s, u_s, theta_s in [('0.7','1.4','0.3','0.9'),
                                    ('2.1','0.6','-0.7','4.4')]:
        qa, qc, u, theta = map(mp.mpf, (qa_s, qc_s, u_s, theta_s))
        # Exact fields f(exp(r-v)), g(exp(r-v)) have the assumed jets.
        f, fp = qc/(1+qc), 1/(1+qc)**2
        g, gp = mp.exp(-qc), -mp.exp(-qc)
        target = mp.exp(-1j*theta)*mp.cosh(u)**2/(mp.cosh(u)+qa)**2*fp*gp
        rows = []
        for v in [6, 12, 24]:
            v = mp.mpf(v)
            t, r = v+mp.log(qa), v+mp.log(qc)
            lam = matrix(t, v, u)
            h = lam.T*mp.diag([1, 0, 0])*lam
            null_h = h[0,0]-2*h[0,1]+h[1,1]
            lapse = 1/mp.sinh(v)
            # Minimal stress in orthonormal slots, including its mass term.
            af, ag = -mp.sinh(v)*qc*fp, -mp.sinh(v)*qc*gp
            mass = -mp.mpf(3)/4*f*g
            stress = mp.matrix([[af*ag+mass/2, af*ag, 0],
                                [af*ag, af*ag-mass/2, 0],
                                [0, 0, -mass/2]])
            raised = eta*stress*eta
            contraction = sum(h[i,j]*raised[i,j] for i in range(3) for j in range(3))
            w = 1/(4*mp.sinh((t+r+1j*theta)/2)**2)
            full = w*lapse**3*mp.cosh(v)*contraction/(qa*qc)
            relative = abs(full/target-1)
            null_target = mp.exp(2*t)*mp.cosh(u)**2/(mp.cosh(u)+qa)**2
            rows.append({'v':int(v), 'density_relative_error':float(relative),
                         'null_component_relative_error':float(abs(null_h/null_target-1))})
        asymptotics.append({'qa':qa_s,'qc':qc_s,'u':u_s,'theta':theta_s,'rows':rows})

    # The majorant obstruction has nonzero limiting strip density.
    obstruction = []
    theta, shift = mp.mpf('0.4'), mp.mpf('2.3')
    for t in [8, 16, 32]:
        t = mp.mpf(t)
        h00 = matrix(t, t, 0)[0,0]**2
        w_abs_bound = 1/(4*(mp.sinh((2*t+shift)/2)**2+mp.sin(theta/2)**2))
        target = mp.exp(-shift)/16
        obstruction.append({'t':int(t),'scaled_strip_density':float(w_abs_bound*h00),
                            'nonzero_limit':float(target),
                            'relative_error':float(abs(w_abs_bound*h00/target-1))})
    passed = (chart_error < mp.mpf('1e-60') and lorentz_error < mp.mpf('1e-60')
              and bad_error > 1
              and all(x['rows'][-1]['density_relative_error'] < 1e-18 for x in asymptotics)
              and all(x['rows'][-1]['null_component_relative_error'] < 1e-18 for x in asymptotics)
              and obstruction[-1]['relative_error'] < 1e-24)
    inputs = [Path(__file__).resolve(), ROOT/'docs/holographic_bulk_causal_fold_argument_20261026.md']
    result = {'passed': bool(passed), 'scope':'coordinate, tensor and conditional asymptotic identities only',
              'chart_max_error':float(chart_error), 'lorentz_max_error':float(lorentz_error),
              'adverse_reversed_spatial_sign_error':float(bad_error),
              'horizon_asymptotics':asymptotics, 'majorant_obstruction':obstruction,
              'input_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
