"""Angular-aware native residual regression probes at fixed radial degree26."""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import sgb_factored_fit_probes as exterior
import sgb_mp_recovery_probes as horizon
from sgb_factored_infinity import jets

ROOT = exterior.ROOT


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lmax',type=int,choices=(26,34),required=True)
    parser.add_argument('--mode',choices=('exterior','horizon'),required=True)
    parser.add_argument('--digits',type=int,choices=(90,110),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    out = ROOT/f'data/derived/sgb-angular-fit-v1/angular-{args.lmax}'
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for path in (out/'report.json',out/'action-check.json'):
        for name,value in json.loads(path.read_text())['hashes'].items():
            assert digest(ROOT/name)==value
    assert json.loads((out/'action-check.json').read_text())['passed']
    assert json.loads((out/'replay.json').read_text())['passed']
    path = out/f'{args.mode}-{args.digits}.json'
    if not args.verify:
        assert not path.exists()
    def angular_jets(parameters,n,lmax,x,u,p):
        assert n==26 and lmax==30
        return jets(parameters,n,args.lmax,x,u,p)
    if args.mode=='exterior':
        with patch.object(exterior,'FIT',out/'report.json'),patch.object(exterior,'jets',angular_jets):
            report = exterior.compute(args.digits)
        report['scope'] = 'Twelve prescribed raw exterior regression probes, actual angular degree given by lmax. Legacy arm unchanged. Not invariant norms or independent discovery validation.'
    else:
        with patch.object(horizon,'OUT',out),patch.object(horizon,'jets',angular_jets):
            report = horizon.horizon(args.digits)
        report['scope'] = 'Angular-aware native fields and diagnostic horizon correction at finite true-root offsets. Not invariant convergence or globally refitted solution.'
    for item in (Path(__file__),Path(horizon.__file__),out/'action-check.json',out/'replay.json'):
        report['hashes'][str(item.relative_to(ROOT))] = digest(item)
    report['n'],report['lmax'] = 26,args.lmax
    if args.verify:
        exterior.compare(json.loads(path.read_text()),report)
        print('Angular native probe replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
