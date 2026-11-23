"""Frozen n26,L30 basis expansion of the certified coverage cache."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import numpy as np
import sgb_angular_expansion as prior

ROOT = prior.ROOT
SOURCE = ROOT/'data/derived/sgb-multiscale-local-cache-v1'
OUT = ROOT/'data/derived/sgb-multiscale-expansion-v1'
PROTOCOL = ROOT/'docs/sgb_multiscale_coverage_protocol.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def initialize():
    prior.SOURCE = SOURCE
    prior.initialize()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    metadata = json.loads((SOURCE/'report.json').read_text())
    assert metadata['passed']
    for name,value in metadata['hashes'].items():
        assert digest(ROOT/name)==value, name
    initialize()
    protocol = json.loads(PROTOCOL.read_text())
    assert (protocol['n'],protocol['lmax'],protocol['added_count'])==(26,30,324)
    assert prior.POINTS.shape==(324,2)
    for index in range(324):
        path = SOURCE/f'point-{index}.json'
        assert digest(path)==metadata['point_hashes'][path.name]
        point = json.loads(path.read_text())
        assert point['passed'] and point['index']==index
        assert np.array_equal(prior.POINTS[index],point['point'])
        for precision in ('100','120'):
            assert np.array_equal(prior.OPERATORS[index],point['corrected'][precision]['operator'])
            assert np.array_equal(prior.TARGETS[index],point['corrected'][precision]['target'])
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32,initializer=initialize) as pool:
        for row in pool.map(prior.expand,[(i,30) for i in range(324)]):
            rows.append(row)
            if len(rows)%32==0:
                print(f'Coverage expansions {len(rows)}/324',flush=True)
    arrays = dict(points=prior.POINTS,expanded=np.array([r[0] for r in rows]),
                  targets=np.array([r[1] for r in rows]))
    assert arrays['expanded'].shape==(324,8,1592)
    assert all(np.isfinite(v).all() for v in arrays.values())
    path = OUT/'added.npz'
    if args.verify:
        with np.load(path) as saved:
            assert set(saved.files)==set(arrays)
            for key,value in arrays.items():
                assert np.array_equal(saved[key],value), key
    else:
        np.savez_compressed(path,**arrays)
    paths = [Path(__file__),Path(prior.__file__),SOURCE/'report.json',SOURCE/'local-operators.npz',PROTOCOL]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_basis','sgb_factored_infinity','sgb_spectral_precision_audit')]
    report = dict(n=26,lmax=30,shape=list(arrays['expanded'].shape),
                  array_sha256=digest(path),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='324 expansions, mp100 multiplication of certified cached75digit operators by binary64 basis, rounded to binary64. Full reconstruction on verify. Not a design, fit, or physical result.')
    if args.verify:
        assert json.loads((OUT/'report.json').read_text())==report
        print('Full coverage expansion reconstruction passed',flush=True)
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)


if __name__=='__main__':
    main()
