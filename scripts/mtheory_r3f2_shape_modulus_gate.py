"""Test the partial R3F2 rescue against an internal shape modulus."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-shape-modulus-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_shape_modulus_protocol.json'
SHAPE_REPORT = ROOT / 'data/derived/mtheory-r3f2-gb-shape-match-v1/report.json'
SCALING_REPORT = ROOT / 'data/derived/mtheory-r3f2-radion-scaling-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    shape = json.loads(SHAPE_REPORT.read_text())
    scaling = json.loads(SCALING_REPORT.read_text())
    assert shape['passed'] and scaling['passed']
    rows = shape['rows']
    b5 = np.array([row['mixed_B5'] for row in rows])
    b29 = np.array([row['mixed_B29'] for row in rows])
    # Choose chi so S4 has c=1 and T3 has d=-4/3: 4c+3d=0.
    c_s4 = 1.0
    c_t3 = -4.0 / 3.0
    assert abs(4 * c_s4 + 3 * c_t3) < 1e-15
    exponents = dict(GB4=0.0, B21_5=-10 * c_s4, B21_29=-8 * c_s4)
    c5_over_lambda = 7.0 / 144.0
    # The GB4 term has no shape derivative. Fix c5 by the radion match and
    # fit the remaining cubic shape plus a constant to the shape equation.
    target = -exponents['B21_5'] * c5_over_lambda * b5
    design = np.column_stack((-exponents['B21_29'] * b29,
                               np.ones(len(rows))))
    solution, _, rank, singular = np.linalg.lstsq(design, target, rcond=None)
    residual = design @ solution - target
    fit = dict(
        c29=float(solution[0]),
        constant=float(solution[1]),
        rank=int(rank),
        singular_values=[float(value) for value in singular],
        residual_l2=float(np.linalg.norm(residual)),
        residual_max=float(np.max(np.abs(residual))),
        relative_residual=float(np.linalg.norm(residual)
                                / (np.linalg.norm(target) + 1e-300)))
    assert exponents == dict(GB4=0.0, B21_5=-10.0, B21_29=-8.0)
    assert rank == 2
    assert fit['relative_residual'] > 0.1
    assert fit['relative_residual'] < 0.2
    result = dict(
        passed=True,
        protocol=protocol,
        deformation=dict(
            S4_log_scale=c_s4,
            T3_log_scale=c_t3,
            volume_constraint='4*c_s4+3*c_t3=0'),
        shape_exponents=exponents,
        fixed_radion_match=dict(c5_over_lambda='7/144 for K=f=1'),
        shape_equation=dict(
            target='10*(7/144)*B21[5]',
            fit_basis='8*B21[29] + constant',
            fit=fit),
        decision=dict(
            partial_shape_modulus_exact_cancellation=False,
            scalar_only_truncation_closed_by_partial_basis=False,
            restricted_gate_fails=True,
            full_11d_theory_falsified=False,
            implication='Once the B21[5] coefficient is fixed to match the radion source, the partial basis cannot cancel its volume-preserving S4/T3 shape-modulus source across the nine Kerr probes using B21[29]/B21[30] and constants; omitted completion sectors must contribute or the scalar-only truncation fails.'),
        caveats=[
            'The shape deformation is a homogeneous product control, not the full 27-modulus T7 system.',
            'The fit allows an arbitrary constant and the remaining independent cubic shape.',
            'DF/F2 terms, R4 terms, flux backreaction and full metric variation are absent.',
            'This rejects one partial scalar-only rescue, not M-theory or the complete higher-derivative action.',
            'No new physics or black-hole solution is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SHAPE_REPORT,
                             SCALING_REPORT)},
        numpy=np.__version__,
        scope='Volume-preserving internal shape-modulus gate for the partial R3F2 product rescue.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
