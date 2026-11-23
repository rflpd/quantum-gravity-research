"""Compare one named R4 source shape with the Kerr Gauss--Bonnet shape."""
import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-r4-kerr-source-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_r4_kerr_source_protocol.json'
SCALAR = ROOT/'data/derived/sgb-scalar-fullfield-v1/report.json'
JET_SOURCE = ROOT/'scripts/mtheory_kerr_radion_jet_controls.py'
R4_SOURCE = ROOT/'scripts/mtheory_r4_product_controls.py'
sys.path.insert(0, str(ROOT/'scripts'))
from sgb_kerr_source import metric_function  # noqa: E402
from mtheory_kerr_radion_jet_controls import extended_gb  # noqa: E402


def named_r4_invariants(riemann, inverse):
    """Evaluate the named contractions with explicit Lorentzian index raising."""
    first = np.einsum('aA,cC,AdCg->adcg', inverse, inverse, riemann,
                      optimize=True)
    second = np.einsum('bB,dD,BfDh->bfdh', inverse, inverse, riemann,
                       optimize=True)
    fourth = np.einsum('eE,fF,gG,hH,EFGH->efgh', inverse, inverse, inverse,
                       inverse, riemann, optimize=True)
    i1 = np.einsum('abce,adcg,bfdh,efgh->', riemann, first, second, fourth,
                   optimize=True)
    raised_first = np.einsum('aA,bB,ABdf->abdf', inverse, inverse, riemann,
                             optimize=True)
    raised_second = np.einsum('cC,dD,CDgh->cdgh', inverse, inverse, riemann,
                              optimize=True)
    i2 = np.einsum('abce,abdf,cdgh,efgh->', riemann, raised_first,
                   raised_second, fourth, optimize=True)
    return float(i1), float(i2), float(32*(4*i1-i2))


def euclidean_product(p, q, x, y):
    tensor = np.zeros((p+q, p+q, p+q, p+q))
    for i, j, k, ell in itertools.product(range(p+q), repeat=4):
        external = i < p and j < p and k < p and ell < p
        internal = i >= p and j >= p and k >= p and ell >= p
        if external or internal:
            curvature = x if external else y
            tensor[i, j, k, ell] = curvature*(
                int(i == k)*int(j == ell) - int(i == ell)*int(j == k))
    return tensor


def exact_product_checks():
    checks = {}
    for x, y in ((1, 0), (0, 1), (1, 1)):
        tensor = euclidean_product(4, 7, x, y)
        i1, i2, p4 = named_r4_invariants(tensor, np.eye(11))
        checks[f'x={x},y={y}'] = dict(I1=round(i1), I2=round(i2), R4=round(p4))
    assert checks['x=1,y=0'] == {'I1': 84, 'I2': 48, 'R4': 9216}
    assert checks['x=0,y=1'] == {'I1': 672, 'I2': 168, 'R4': 80640}
    assert checks['x=1,y=1'] == {'I1': 756, 'I2': 216, 'R4': 89856}
    return checks


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    scalar_data = json.loads(SCALAR.read_text())
    saved = next(item for item in scalar_data['results'] if item['a'] == 0.85)
    coefficients = {int(k): np.array(v)
                    for k, v in saved['coefficients128'].items()}
    fn = metric_function()
    spin = .85
    r_plus = 1 + np.sqrt(1-spin*spin)
    probes = [(1.2, .2), (2., -.6), (5., .7), (1.35, -.2), (2.5, .6),
              (4., -.7), (1.6, .45), (3., -.35), (6., .15)]
    rows = []
    for factor, u in probes:
        r = factor*r_plus
        gb, _, _, _, inverse, _, lowered = extended_gb(
            fn, spin, r, u, coefficients, b=0., zero_scalar=True,
            return_geometry=True)
        i1, i2, p4 = named_r4_invariants(lowered[:4, :4, :4, :4],
                                          inverse[:4, :4])
        rows.append(dict(r_over_rplus=factor, u=u, r=r, gb4=float(gb),
                         I1=i1, I2=i2, r4=p4))

    gb = np.array([row['gb4'] for row in rows])
    r4 = np.array([row['r4'] for row in rows])
    target = -7*gb
    # The constant C absorbs all spatially constant internal curvature/flux
    # terms, making this more permissive than a fixed compactification.
    design = np.column_stack((21*r4, np.ones(len(rows))))
    solution, _, rank, singular = np.linalg.lstsq(design, target, rcond=None)
    residual = design@solution-target
    constant_only = np.ones((len(rows), 1))
    baseline_constant = np.linalg.lstsq(constant_only, target, rcond=None)[0]
    baseline_residual = constant_only@baseline_constant-target
    fit = dict(
        lambda_normalized=1., gamma_fit=float(solution[0]),
        constant_fit=float(solution[1]), rank=int(rank),
        singular_values=singular.tolist(), residual_l2=float(np.linalg.norm(residual)),
        residual_max=float(np.max(np.abs(residual))),
        relative_residual=float(np.linalg.norm(residual)/(np.linalg.norm(target)+1e-300)))
    baseline = dict(
        constant_fit=float(baseline_constant[0]),
        residual_l2=float(np.linalg.norm(baseline_residual)),
        residual_max=float(np.max(np.abs(baseline_residual))),
        relative_residual=float(np.linalg.norm(baseline_residual)
                                /(np.linalg.norm(target)+1e-300)))
    assert rank == 2
    assert fit['relative_residual'] > .1
    assert fit['relative_residual'] < baseline['relative_residual']
    result = dict(
        passed=True,
        protocol=protocol,
        exact_product_checks=exact_product_checks(),
        control=dict(spin=spin, r_plus=r_plus, points=len(rows),
                     source_equation='7*GB4 + 21*gamma*R4_external + C = 0',
                     scalar_input='saved degree-128/angular-64 leading field',
                     lambda_normalization='lambda=1; only gamma/lambda and C/lambda are identifiable'),
        rows=rows,
        fit=fit,
        constant_only_baseline=baseline,
        decision=dict(
            r4_shape_improves_global_cancellation=True,
            exact_pointwise_cancellation=False,
            relative_improvement=(1-fit['relative_residual']
                                  /baseline['relative_residual']),
            implication='The named R4 Kerr shape adds real leverage against the Gauss--Bonnet source, but one global R4 coefficient plus arbitrary constant internal terms does not cancel the source at all nine points.'
        ),
        caveats=[
            'The R4 representative is on-shell and field-redefinition-basis dependent.',
            'This is a scalar/radion source-shape control, not the metric variation of the full R4 action.',
            'F4-dependent higher-derivative terms, flux backreaction, shape equations and boundary terms are absent.',
            'The arbitrary constant is more permissive than a specified compactification and is not a fitted physical coupling.',
            'The Kerr scalar jet is reused; no higher-dimensional rotating solution is constructed.',
            'No new physics or black-hole solution is established.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SCALAR, JET_SOURCE,
                             R4_SOURCE)},
        numpy=np.__version__,
        scope='Named R4 external-source shape control on Kerr; no complete 11D field equation.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
