"""Compute the 11D Gauss-Bonnet Lovelock tensor on Kerr radion jets."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-kerr-lovelock-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_kerr_lovelock_protocol.json'
SCALAR = ROOT/'data/derived/sgb-scalar-fullfield-v1/report.json'
JET_SOURCE = ROOT/'scripts/mtheory_kerr_radion_jet_controls.py'
sys.path.insert(0, str(ROOT/'scripts'))
from sgb_kerr_source import metric_function, scalar_derivatives  # noqa: E402
from mtheory_kerr_radion_jet_controls import extended_gb  # noqa: E402


def lovelock_tensor(metric, inverse, riemann, lowered, gauss_bonnet):
    ricci = np.einsum('abad->bd', riemann)
    scalar = float(np.einsum('ab,ab', inverse, ricci))
    ricci_up = inverse@ricci@inverse
    term1 = scalar*ricci
    term2 = np.einsum('ac,cd,db->ab', ricci, inverse, ricci)
    term3 = np.einsum('cd,acbd->ab', ricci_up,
                      np.transpose(lowered, (0, 2, 1, 3)), optimize=True)
    raised_last3 = np.einsum(
        'cf,dg,eh,afgh->acde', inverse, inverse, inverse, lowered,
        optimize=True)
    term4 = np.einsum('acde,bcde->ab', raised_last3, lowered, optimize=True)
    return 2*(scalar*ricci - 2*term2 - 2*term3 + term4) - .5*metric*gauss_bonnet


def norms(metric, inverse, tensor):
    ext_mixed = inverse[:4, :4]@tensor[:4, :4]
    int_mixed = tensor[4:, 4:]
    return (float(np.linalg.norm(ext_mixed)),
            float(np.trace(int_mixed)),
            float(np.linalg.norm(int_mixed)))


def kerr_gb(a, r, u):
    sigma = r*r + a*a*u*u
    return 48*(r**6 - 15*a*a*r**4*u*u + 15*a**4*r*r*u**4 - a**6*u**6) / sigma**6


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    scalar_data = json.loads(SCALAR.read_text())
    saved = next(item for item in scalar_data['results'] if item['a'] == 0.85)
    coefficients = {int(k): np.array(v) for k, v in saved['coefficients128'].items()}
    fn = metric_function()
    spin = .85
    r_plus = 1 + np.sqrt(1 - spin*spin)
    probes = [(1.2, .2), (2., -.6), (5., .7), (1.35, -.2), (2.5, .6),
              (4., -.7), (1.6, .45), (3., -.35), (6., .15)]
    b_controls = [0., .1, 1/np.sqrt(63), 1.]
    rows = []
    for factor, u in probes:
        r = factor*r_plus
        base = extended_gb(fn, spin, r, u, coefficients, b=0., zero_scalar=True,
                           return_geometry=True)
        base_gb, _, _, G0, inv0, R0, lower0 = base
        H0 = lovelock_tensor(G0, inv0, R0, lower0, base_gb)
        base_ext_norm, base_int_trace, base_int_norm = norms(G0, inv0, H0)
        assert base_ext_norm < 1e-8, (factor, u, base_ext_norm)
        controls = []
        for b_value in b_controls:
            full = extended_gb(fn, spin, r, u, coefficients, b=b_value,
                               zero_scalar=False, return_geometry=True)
            gb, grad, partial_h, G, inverse, riemann, lowered = full
            H = lovelock_tensor(G, inverse, riemann, lowered, gb)
            ext_norm, int_trace, int_norm = norms(G, inverse, H)
            controls.append(dict(
                b=b_value, gb11=gb, external_lovelock_l2=ext_norm,
                internal_lovelock_trace=int_trace,
                internal_lovelock_l2=int_norm,
                gradient_norm=float(np.linalg.norm(grad)),
                partial_hessian_norm=float(np.linalg.norm(partial_h))))
        assert controls[0]['external_lovelock_l2'] < 1e-8
        assert any(item['external_lovelock_l2'] > 1e-10
                   for item in controls[1:])
        rows.append(dict(
            r_over_rplus=factor, u=u, r=r,
            kerr_gb=kerr_gb(spin, r, u), zero_jet_external_l2=base_ext_norm,
            zero_jet_internal_trace=base_int_trace,
            zero_jet_internal_l2=base_int_norm, controls=controls))

    result = dict(
        passed=True,
        control=dict(spin=spin, r_plus=r_plus, b_controls=b_controls,
                     scalar_input='saved degree-128/angular-64 leading field',
                     points=len(rows)),
        rows=rows,
        decision=dict(
            zero_jet_external_vanishes=True,
            zero_jet_internal_source_retained=True,
            warped_external_lovelock_nonzero=True,
            implication='The saved scalar jets activate a direct external 11D GB metric source; the same pure-GB tensor also retains an internal omitted-field source.'
        ),
        caveats=[
            'This is the pure Gauss-Bonnet Lovelock tensor, not the full 11D EH+R4+F4 action.',
            'b controls and phi=0 are tangent/normalization choices, not fitted physical parameters.',
            'The scalar jets are reused; no higher-dimensional scalar equation or metric solution is solved.',
            'No observational or new-physics claim follows from local tensor norms.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SCALAR, JET_SOURCE)},
        numpy=np.__version__,
        scope='Local pure-GB Lovelock metric-variation control on Kerr radion jets; no global compactification.'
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
