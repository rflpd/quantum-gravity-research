"""Paired native residual probes for fixed step3 recovery."""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import sgb_factored_fit_probes as exterior
import sgb_mp_recovery_probes as horizon
from sgb_refinement_recovery import OUT,ROOT


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode',choices=('exterior','horizon'),required=True)
    parser.add_argument('--digits',type=int,choices=(90,110),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((OUT/'report.json').read_text())
    for name,digest in metadata['hashes'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
    assert json.loads((OUT/'replay.json').read_text())['passed']
    path = OUT/f'{args.mode}-{args.digits}.json'
    if not args.verify:
        assert not path.exists()
    if args.mode=='exterior':
        with patch.object(exterior,'FIT',OUT/'report.json'):
            report = exterior.compute(args.digits)
    else:
        with patch.object(horizon,'OUT',OUT):
            report = horizon.horizon(args.digits)
    for item in (Path(__file__),Path(horizon.__file__),OUT/'replay.json',ROOT/'scripts/sgb_refinement_recovery.py'):
        report['hashes'][str(item.relative_to(ROOT))] = hashlib.sha256(item.read_bytes()).hexdigest()
    report['variant'] = 'Degree26 fixed refinement step3, extended solve accumulation and100/120 parameter recovery'
    if args.verify:
        exterior.compare(json.loads(path.read_text()),report)
        print('Refinement probe replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
