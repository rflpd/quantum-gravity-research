"""Unchanged native residual audits on the preconditioned fit and its replay."""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch
import sgb_factored_fit_probes as exterior
import sgb_factored_horizon_residual as horizon
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
FIT = ROOT/'data/derived/sgb-factored-precondition-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode',choices=('exterior','horizon'),required=True)
    parser.add_argument('--digits',type=int,choices=(90,110),default=90)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    module = exterior if args.mode=='exterior' else horizon
    target = FIT/'report.json' if args.mode=='exterior' else FIT
    with patch.object(module,'FIT',target):
        report = module.compute(args.digits)
    report['hashes'][str(Path(__file__).relative_to(ROOT))] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report['input_variant'] = 'coefficient-norm preconditioned factored degree26'
    out = FIT/f'{args.mode}-{args.digits}.json'
    if args.verify:
        compare(json.loads(out.read_text()),report)
        print('Preconditioned diagnostic replay passed')
    else:
        with out.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
