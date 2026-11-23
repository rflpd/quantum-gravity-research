"""Degree-aware wrapper for the established native residual probes."""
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
    parser.add_argument('--n',type=int,choices=(22,30),required=True)
    parser.add_argument('--mode',choices=('exterior','horizon'),required=True)
    parser.add_argument('--digits',type=int,choices=(90,110),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    out = ROOT/f'data/derived/sgb-split-radial-fit-v1/degree-{args.n}'
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for path in (out/'report.json',out/'action-check.json'):
        metadata = json.loads(path.read_text())
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value
    assert json.loads((out/'action-check.json').read_text())['passed']
    assert json.loads((out/'replay.json').read_text())['passed']
    path = out/f'{args.mode}-{args.digits}.json'
    if not args.verify:
        assert not path.exists()
    def degree_jets(parameters,n,lmax,x,u,p):
        assert n==26 and lmax==30
        return jets(parameters,args.n,lmax,x,u,p)
    if args.mode=='exterior':
        with patch.object(exterior,'FIT',out/'report.json'),patch.object(exterior,'jets',degree_jets):
            report = exterior.compute(args.digits)
        report['scope'] = 'Twelve prescribed raw exterior probes, radial degree specified by n. Legacy degree26 old arm remains only a fixed control. frame_r4 components are not invariant norms.'
    else:
        with patch.object(horizon,'OUT',out),patch.object(horizon,'jets',degree_jets):
            report = horizon.horizon(args.digits)
        report['scope'] = 'Degree-specific native decimal parameters and diagnostic horizon corrections; finite true-root offsets, not an invariant convergence test or globally refitted solution.'
    for item in (Path(__file__),Path(horizon.__file__),out/'action-check.json',out/'replay.json'):
        report['hashes'][str(item.relative_to(ROOT))] = digest(item)
    report['n'] = args.n
    if args.verify:
        exterior.compare(json.loads(path.read_text()),report)
        print('Radial native probe replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
