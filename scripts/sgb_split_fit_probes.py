"""Fresh native-parameter probes for the split-design fit."""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch
import sgb_factored_fit_probes as exterior
import sgb_mp_recovery_probes as native
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-split-design-fit-v2'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode',choices=('exterior','horizon'),required=True)
    parser.add_argument('--digits',type=int,choices=(90,110),default=90)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if args.mode=='exterior':
        with patch.object(exterior,'FIT',OUT/'report.json'):
            report = exterior.compute(args.digits)
    else:
        with patch.object(native,'OUT',OUT):
            report = native.horizon(args.digits)
        report['scope'] = 'New split-design fit, native decimal parameters, diagnostic horizon corrections and finite true-root offsets. Not an invariant convergence check or qualified metric.'
        report['hashes'][str(Path(native.__file__).relative_to(ROOT))] = hashlib.sha256(Path(native.__file__).read_bytes()).hexdigest()
    report['hashes'][str(Path(__file__).relative_to(ROOT))] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report['variant'] = 'Split-product design fit with MP unscaling/recovery; binary64 solve'
    path = OUT/f'{args.mode}-{args.digits}.json'
    if args.verify:
        compare(json.loads(path.read_text()),report)
        print('Split-fit probe replay passed')
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
