"""QR recovery and inspected-point comparison, without fit promotion."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_split_design_fit_v2 as recovery
import sgb_coverage_pair_diagnostic as physics
from sgb_coverage_qr_control import OUT as QR, DESIGN, ROOT
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-coverage-qr-physics-v1'


def initialize_physics():
    physics.initialize()
    for i in (0,1):
        physics.PARAMETERS[f'qr-{i}'] = json.loads((OUT/f'recovery-{i}.json').read_text())['parameters']


def check_hashes(path):
    data = json.loads(path.read_text())
    for name,value in data['hashes'].items():
        assert digest(ROOT/name)==value, name
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--stage',choices=('recovery','physics'),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    check_hashes(QR/'comparison.json')
    if args.stage=='recovery':
        if not args.verify:
            OUT.mkdir(parents=True,exist_ok=False)
        columns = np.load(DESIGN/'design.npz')['columns']
        for i in (0,1):
            source = QR/f'run-{i}/solve.npz'
            metadata = check_hashes(QR/f'run-{i}/report.json')
            assert digest(source)==metadata['array_sha256']
            solution = np.load(source)['solution']
            with ProcessPoolExecutor(max_workers=32,initializer=recovery.initialize,initargs=(solution,columns)) as pool:
                rows = list(pool.map(recovery.recover,range(1592),chunksize=16))
            paths = [Path(__file__),Path(recovery.__file__),source,QR/f'run-{i}/report.json',
                     QR/'comparison.json',DESIGN/'design.npz',recovery.MAP]
            report = dict(run=i,rows=rows,parameters=[r['parameter'] for r in rows],
                          passed=all(r['passed'] for r in rows),
                          eighty_mismatches=sum(not r['eighty_equal'] for r in rows),
                          hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                          scope='100/120recovery agreement at70digits.80digit mismatches retained. Diagnostic, not fit qualification.')
            path = OUT/f'recovery-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==report
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(report,indent=2)+'\n')
            print(json.dumps(dict(run=i,passed=report['passed'],eighty_mismatches=report['eighty_mismatches'])),flush=True)
            assert report['passed']
        assert json.loads((OUT/'recovery-0.json').read_text())['parameters']==json.loads((OUT/'recovery-1.json').read_text())['parameters']
        return
    reference = check_hashes(physics.OUT/'report.json')
    for i in (0,1):
        assert check_hashes(OUT/f'recovery-{i}.json')['passed']
    points = [(row['x'],row['u']) for row in reference['rows']]
    assert len(points)==18
    rows = []
    with ProcessPoolExecutor(max_workers=18,initializer=initialize_physics) as pool:
        for i,row in enumerate(pool.map(physics.evaluate,points)):
            path = OUT/f'point-{i}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    old_match = all(row['pairs'][d][label]==old['pairs'][d][label] for row,old in zip(rows,reference['rows'])
                    for d in ('90','110') for label in ('baseline','original','replay'))
    qr_equal = all(row['pairs'][d]['qr-0']==row['pairs'][d]['qr-1'] for row in rows for d in ('90','110'))
    labels = ('baseline','original','replay','qr-0','qr-1')
    with mp.workdps(70):
        maxima = {label:mp.nstr(max(abs(mp.mpf(v)) for row in rows for v in row['pairs']['110'][label]['residual']),30) for label in labels}
        worse = {label:sum(max(abs(mp.mpf(v)) for v in row['pairs']['110'][label]['residual'])>
                           max(abs(mp.mpf(v)) for v in row['pairs']['110']['baseline']['residual']) for row in rows) for label in labels[1:]}
        differences = {label:{key:mp.nstr(max(abs(mp.mpf(a)-mp.mpf(b)) for row in rows
                                for a,b in zip(row['pairs']['110']['qr-0'][key],row['pairs']['110'][label][key])),30)
                             for key in ('jets','residual')} for label in ('original','replay')}
    paths = [Path(__file__),Path(physics.__file__),physics.OUT/'report.json',OUT/'recovery-0.json',OUT/'recovery-1.json']
    report = dict(rows=rows,precision_equal=all(r['precision_equal'] for r in rows),prior_three_exact=old_match,
                  qr_runs_exact=qr_equal,residual_maxima=maxima,worse_than_baseline_points=worse,qr_vs_svd_max_differences=differences,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='18previously inspected points,90/110physics,40saved digits.All5candidates retained.No best-run selection, acceptance, continuum convergence or reserved24point evaluation.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('QR physical diagnostic replay matches',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['precision_equal'] and old_match and qr_equal


if __name__=='__main__':
    main()
