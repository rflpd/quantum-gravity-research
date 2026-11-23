"""Independent rational arithmetic check of all sampled binary64 residuals."""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
import json

import numpy as np

import sgb_native_rounding_budget as budget


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    path = budget.OUT/'report.json'
    report = json.loads(path.read_text())
    for name, value in report['hashes'].items():
        assert budget.digest(budget.ROOT/name) == value
    with np.load(budget.build.OUT/'design.npz') as saved:
        matrices = {arm: saved[f'{arm}_design'] for arm in ('raw', 'corrected')}
        rhs = saved['rhs']
    solutions = {}
    for arm in matrices:
        with np.load(budget.QR/f'{arm}-0'/'solve.npz') as saved:
            solutions[arm] = [Fraction(float(v)) for v in saved['solution']]
    differences = []
    with localcontext() as context:
        context.prec = 100
        for record in report['records']:
            arm = record['arm']
            index = record['point_index']*8+record['component']
            value = sum((Fraction(float(v))*z for v, z in zip(matrices[arm][index], solutions[arm])), Fraction())
            value -= Fraction(float(rhs[index]))
            reference = Decimal(value.numerator)/Decimal(value.denominator)
            observed = Decimal(record['values']['float_design_residual'])
            relative = abs(observed-reference)/abs(reference) if reference else abs(observed)
            assert relative < Decimal('5e-49')
            differences.append(relative)
    result = dict(passed=True, rows_checked=len(differences),
                  max_relative_serialization_difference=str(max(differences)),
                  method='Exact Fraction dot product and subtraction; Decimal conversion only for comparison to 50-digit reported residuals. No mpmath evaluation.',
                  scope='Independent arithmetic control of binary64-design residuals only; does not independently validate stored native actions or physics.',
                  report_sha256=budget.digest(path),
                  script_sha256=budget.digest(budget.ROOT/'scripts/sgb_native_rounding_fraction_control.py'))
    output = budget.OUT/'fraction-control.json'
    if args.verify:
        assert json.loads(output.read_text()) == result
    else:
        with output.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
