"""Precision and fixed-coordinate comparison of angular regression probes."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-angular-probe-comparison-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    reports,paths = {},[Path(__file__)]
    for L in (26,30,34):
        directory = ROOT/(f'data/derived/sgb-angular-fit-v1/angular-{L}' if L!=30 else 'data/derived/sgb-split-design-fit-v2')
        for mode in ('exterior','horizon'):
            pair = []
            for digits in (90,110):
                path = directory/f'{mode}-{digits}.json'
                value = json.loads(path.read_text())
                for name,digest in value['hashes'].items():
                    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
                paths.append(path)
                pair.append(value['rows'])
            assert len(pair[0])==len(pair[1])
            keys = ('x','u','factored_vector','old_vector') if mode=='exterior' else ('u','offset','signed_rr')
            assert all(a[k]==b[k] for a,b in zip(*pair) for k in keys)
            reports[L,mode] = pair[0]
    tables = {}
    for mode in ('exterior','horizon'):
        table = []
        coords = ('x','u') if mode=='exterior' else ('u','offset')
        for i,ref in enumerate(reports[30,mode]):
            row = {k:ref[k] for k in coords}
            for L in (26,30,34):
                actual = reports[L,mode][i]
                assert all(actual[k]==ref[k] for k in coords)
                if mode=='exterior':
                    assert actual['old_vector']==ref['old_vector']
                row[str(L)] = actual['factored_max'] if mode=='exterior' else actual['signed_rr']
            table.append(row)
        tables[mode] = table
    report = dict(precision_pairs_equal=True,legacy_control_exact=True,**tables,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Regression probes only. Raw exterior maxima and corrected signed ingoing rr are distinct diagnostics, not invariant convergence or independent validation.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Angular probe comparison replay passed',flush=True)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(tables,indent=2),flush=True)


if __name__=='__main__':
    main()
