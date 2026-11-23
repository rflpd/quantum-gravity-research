"""Retain rejected QR coordinate map and diagnose its numerical amplification."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.linalg import null_space,qr,solve_triangular,svdvals
from sgb_factored_map import constraints
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-precondition-failure-audit-v1/report.json'


def compute():
    mapping,boundary = constraints(.85,26,30)
    null = null_space(boundary,rcond=1e-11)
    Q,R = qr(mapping@null,mode='economic')
    transform = solve_triangular(R.T,null.T,lower=True).T
    mapped = mapping@transform
    def metrics(mapped,transform,boundary,null):
        return dict(map_error=float(np.max(abs(mapped-Q))),
                    gram_error=float(np.max(abs(mapped.T@mapped-np.eye(mapped.shape[1])))),
                    constraint_error=float(np.max(abs(boundary@transform))),
                    span_error=float(np.max(abs(transform-null@(null.T@transform)))))
    original = metrics(mapped,transform,boundary,null)
    # Freeze the binary64 QR and solve output; change only contraction arithmetic.
    wide = np.longdouble
    mw,tw,bw,zw = [np.asarray(v,dtype=wide) for v in (mapping,transform,boundary,null)]
    extended = metrics(mw@tw,tw,bw,zw)
    singular = svdvals(R)
    paths = [Path(__file__)]+[ROOT/'scripts'/f'{name}.py' for name in
        ('sgb_factored_precondition','sgb_factored_map','sgb_factored_infinity','sgb_kappa_coefficient_rows','sgb_rotating_boundaries','sgb_rotating_clustered')]
    return dict(gate=1e-8,passed=bool(max(original.values())<1e-8),fit_ran=False,
                binary64=original,extended_contraction=extended,longdouble_mantissa_bits=int(np.finfo(wide).nmant),
                transform_max=float(np.max(abs(transform))),mapped_null_singular_max=float(singular[0]),mapped_null_singular_min=float(singular[-1]),
                mapped_null_condition=float(singular[0]/singular[-1]),
                hashes={str(v.relative_to(ROOT)):hashlib.sha256(v.read_bytes()).hexdigest() for v in paths},
                scope='Rejected preconditioner, no fit executed and no gate relaxation. Extended contraction retains the double QR/triangular solution, not an extended precision preconditioner.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute()
    assert not report['passed']
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Failure diagnostic replay passed; preconditioner remains rejected')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=False)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
