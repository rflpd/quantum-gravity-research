"""Verify precision pairs and tabulate all three radial residual sequences."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-split-radial-probe-comparison-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    reports,paths = {},[Path(__file__)]
    for n in (22,26,30):
        directory = ROOT/(f'data/derived/sgb-split-radial-fit-v1/degree-{n}' if n!=26 else 'data/derived/sgb-split-design-fit-v2')
        for mode in ('exterior','horizon'):
            pair = []
            for digits in (90,110):
                path = directory/f'{mode}-{digits}.json'
                value = json.loads(path.read_text())
                for name,digest in value['hashes'].items():
                    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
                paths.append(path)
                pair.append(value)
            assert len(pair[0]['rows'])==len(pair[1]['rows'])
            for a,b in zip(pair[0]['rows'],pair[1]['rows']):
                keys = ('x','u','factored_vector','old_vector') if mode=='exterior' else ('u','offset','signed_rr')
                assert all(a[k]==b[k] for k in keys)
            reports[n,mode] = pair[0]['rows']
    exterior,horizon = [],[]
    for i,reference in enumerate(reports[26,'exterior']):
        row = dict(x=reference['x'],u=reference['u'])
        for n in (22,26,30):
            actual = reports[n,'exterior'][i]
            assert (actual['x'],actual['u'])==(row['x'],row['u'])
            assert actual['old_vector']==reference['old_vector']
            row[str(n)] = actual['factored_max']
        exterior.append(row)
    for i,reference in enumerate(reports[26,'horizon']):
        row = dict(u=reference['u'],offset=reference['offset'])
        for n in (22,26,30):
            actual = reports[n,'horizon'][i]
            assert (actual['u'],actual['offset'])==(row['u'],row['offset'])
            row[str(n)] = actual['signed_rr']
        horizon.append(row)
    report = dict(precision_pairs_equal=True,legacy_exterior_control_exact=True,exterior=exterior,horizon=horizon,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Raw frame-scaled exterior maxima and signed corrected ingoing rr kept separate. Fixed finite probes, not invariant errors, horizon limits or convergence certification.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Radial probe comparison replay passed',flush=True)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)


if __name__=='__main__':
    main()
