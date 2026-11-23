"""Audit derivative-radion GB terms on the saved Kerr scalar jets."""
import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-kerr-radion-jet-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_kerr_radion_jet_protocol.json'
SCALAR = ROOT/'data/derived/sgb-scalar-fullfield-v1/report.json'
SOURCE = ROOT/'scripts/sgb_kerr_source.py'
sys.path.insert(0, str(ROOT/'scripts'))
from sgb_kerr_source import metric_function, scalar_derivatives  # noqa: E402


def kerr_gb(a, r, u):
    sigma = r*r + a*a*u*u
    return 48*(r**6 - 15*a*a*r**4*u*u + 15*a**4*r*r*u**4 - a**6*u**6) / sigma**6


def extended_gb(fn, spin, r, u, coefficients, b=1.0, zero_scalar=False,
                return_geometry=False):
    values = np.asarray(fn(spin, r, u), dtype=float)
    g = values[:16].reshape(4, 4)
    dg4 = np.zeros((4, 4, 4))
    ddg4 = np.zeros((4, 4, 4, 4))
    dg4[1:3] = values[16:48].reshape(2, 4, 4)
    ddg4[1:3, 1:3] = values[48:].reshape(2, 2, 4, 4)
    if zero_scalar:
        grad = np.zeros(4)
        partial_h = np.zeros((4, 4))
    else:
        grad, partial_h = scalar_derivatives(spin, r, u, coefficients)

    n = 11
    a = -3.5*b
    G = np.zeros((n, n))
    G[:4, :4] = g
    G[4:, 4:] = np.eye(7)
    dG = np.zeros((n, n, n))
    ddG = np.zeros((n, n, n, n))
    dG[:4, :4, :4] = dg4
    ddG[:4, :4, :4, :4] = ddg4
    # phi=0 at the point, retaining its first and second coordinate jets.
    for e in range(4):
        dG[e, :4, :4] += 2*a*grad[e]*g
        dG[e, 4:, 4:] = 2*b*grad[e]*np.eye(7)
        for f in range(4):
            ddG[e, f, :4, :4] += (
                2*a*grad[f]*dg4[e] + 2*a*grad[e]*dg4[f]
                + (2*a*partial_h[e, f] + 4*a*a*grad[e]*grad[f])*g)
            ddG[e, f, 4:, 4:] = (
                2*b*partial_h[e, f] + 4*b*b*grad[e]*grad[f])*np.eye(7)

    inverse = np.linalg.inv(G)
    h = dG + np.transpose(dG, (2, 1, 0)) - np.transpose(dG, (1, 0, 2))
    gamma = .5*np.einsum('ad,bdc->abc', inverse, h)
    dgamma = np.zeros((n, n, n, n))
    for e in range(4):
        dh = (ddG[e] + np.transpose(ddG[e], (2, 1, 0))
              - np.transpose(ddG[e], (1, 0, 2)))
        dinverse = -inverse@dG[e]@inverse
        dgamma[e] = .5*(np.einsum('ad,bdc->abc', dinverse, h)
                        + np.einsum('ad,bdc->abc', inverse, dh))
    riemann = np.zeros((n, n, n, n))
    for aa, bb, cc, dd in itertools.product(range(n), repeat=4):
        value = dgamma[cc, aa, dd, bb] - dgamma[dd, aa, cc, bb]
        value += np.dot(gamma[aa, cc], gamma[:, dd, bb])
        value -= np.dot(gamma[aa, dd], gamma[:, cc, bb])
        riemann[aa, bb, cc, dd] = value
    ricci = np.einsum('abad->bd', riemann)
    scalar = float(np.einsum('ab,ab', inverse, ricci))
    lowered = np.einsum('ae,ebcd->abcd', G, riemann)
    kretschmann = float(np.einsum(
        'abcd,ae,bf,cg,dh,efgh->', lowered, inverse, inverse, inverse, inverse,
        lowered, optimize=True))
    ricci_square = float(np.einsum('ab,ac,bd,cd->', ricci, inverse, inverse, ricci))
    gb = kretschmann - 4*ricci_square + scalar*scalar
    if return_geometry:
        return gb, grad, partial_h, G, inverse, riemann, lowered
    return gb, grad, partial_h


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    scalar_data = json.loads(SCALAR.read_text())
    row = next(item for item in scalar_data['results'] if item['a'] == 0.85)
    coefficients = {int(k): np.array(v) for k, v in row['coefficients128'].items()}
    fn = metric_function()
    spin = 0.85
    rp = 1 + np.sqrt(1 - spin*spin)
    probes = [(1.2, .2), (2., -.6), (5., .7)]
    # Repeat each probe at a distinct radial/angle ordering while keeping the
    # saved scalar fixed.
    probes = probes + [(1.35, -.2), (2.5, .6), (4., -.7),
                       (1.6, .45), (3., -.35), (6., .15)]
    rows = []
    for factor, u in probes:
        r = factor*rp
        base, _, _ = extended_gb(fn, spin, r, u, coefficients, zero_scalar=True)
        expected = kerr_gb(spin, r, u)
        baseline_error = abs(base - expected)
        assert baseline_error < 1e-8, (r, u, baseline_error)
        b_controls = [0.0, 0.1, 1/np.sqrt(63), 1.0]
        sweep = []
        for b_value in b_controls:
            full, grad, partial_h = extended_gb(
                fn, spin, r, u, coefficients, b=b_value)
            correction = full - base
            sweep.append(dict(
                b=b_value, warped_jet_gb=full,
                derivative_correction=correction,
                relative_correction=abs(correction)/(1+abs(expected))))
        assert abs(sweep[0]['derivative_correction']) < 1e-12
        grad, partial_h = extended_gb(
            fn, spin, r, u, coefficients, b=1.0)[1:]
        rows.append(dict(
            r_over_rplus=factor, u=u, r=r,
            kerr_gb=expected, zero_jet_gb=base,
            zero_jet_error=baseline_error, b_sweep=sweep,
            gradient_norm=float(np.linalg.norm(grad)),
            partial_hessian_norm=float(np.linalg.norm(partial_h))))

    assert all(row['zero_jet_error'] < 1e-8 for row in rows)
    assert any(abs(item['derivative_correction']) > 1e-10
               for row in rows for item in row['b_sweep'][1:])
    result = dict(
        passed=True,
        control=dict(spin=spin, r_plus=rp, b_controls=[0.0, 0.1, 1/np.sqrt(63), 1.0], phi_at_point=0.0,
                     scalar_input='saved degree-128/angular-64 leading field',
                     points=len(rows)),
        rows=rows,
        decision=dict(
            zero_jet_reproduces_kerr=True,
            derivative_correction_nonzero=True,
            implication='The saved Kerr scalar jets activate derivative-radion terms in the 11D warped-product GB density; this is a local operator effect, not a rotating 11D solution.'
        ),
        caveats=[
            'b=1 and phi=0 are normalization/tangent controls, not fitted compactification values.',
            'The current scalar is reused as a jet; its higher-dimensional equation is not solved.',
            'No shape modes, fluxes, full R4 completion, or independent metric backreaction are included.',
            'The local derivative correction is not an observational deviation or a new-physics discovery.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SCALAR, SOURCE)},
        numpy=np.__version__,
        scope='Local numerical 11D GB jet audit on Kerr; no global compactification or physical rotating solution.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
