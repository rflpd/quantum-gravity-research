"""Post-build matrix/RHS structure checks, not a full assembly replay."""
import argparse
import json
from pathlib import Path
import numpy as np
import sgb_native_resolution_design as build

ROOT = build.ROOT
BASE_OUT = ROOT/'data/derived/sgb-native-resolution-structure-check-v1'
OUT = BASE_OUT
OLD_RHS = ROOT/'data/derived/sgb-manufactured-fit-v1/rhs.npz'


def main():
    global OUT
    parser = argparse.ArgumentParser()
    parser.add_argument('--level',choices=('low','high'),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    OUT = BASE_OUT/args.level
    build.OUT = build.BASE_OUT/args.level
    report_path = build.OUT/'report.json'
    report = json.loads(report_path.read_text())
    data_path = build.OUT/'design.npz'
    assert build.combined.digest(data_path)==report['array_sha256']
    manifest = report['manifest']
    protocol = json.loads(build.PROTOCOL.read_text())
    assert manifest['level']==args.level
    assert manifest['n']==protocol['levels'][args.level]['n'] and manifest['lmax']==protocol['levels'][args.level]['lmax']
    free = manifest['shape'][1]
    assert report['complete_columns']==free
    for name,value in report['manifest']['hashes'].items():
        assert build.combined.digest(ROOT/name)==value
    for name,value in report['column_hashes'].items():
        assert build.combined.digest(build.OUT/name)==value
    data = np.load(data_path)
    source = np.load(build.combined.OUT/'operators.npz')
    rhs = data['rhs']
    assert rhs.shape==(18504,) and np.isfinite(rhs).all()
    assert np.array_equal(rhs,np.load(OLD_RHS)['rhs'])
    assert np.array_equal(data['points'],source['points'])
    assert np.array_equal(data['norms'],source['norms'])
    assert np.array_equal(data['selected'],source['selected'])
    arms = {}
    for arm in ('raw','corrected'):
        matrix, columns = data[f'{arm}_design'], data[f'{arm}_columns']
        assert matrix.shape==(18504,free) and columns.shape==(free,)
        assert np.isfinite(matrix).all() and np.isfinite(columns).all() and (columns>0).all()
        norm_error = np.max(np.abs(np.sum(matrix.astype(np.longdouble)**2,axis=0)-1))
        arms[arm] = dict(shape=list(matrix.shape),min_column_norm=float(min(columns)),
                         max_column_norm=float(max(columns)),max_squared_unit_norm_error=float(norm_error),
                         passed=bool(norm_error<1e-12))
    paths = [Path(__file__),data_path,report_path,build.OUT/'manifest.json',OLD_RHS,
             build.combined.OUT/'operators.npz']
    result = dict(level=args.level,arms=arms,passed=all(v['passed'] for v in arms.values()),
                  source_rhs_exactly_matches_previous_benchmark=True,
                  points_norms_selected_unchanged=True,normalization_gate='1e-12',
                  hashes={str(p.relative_to(ROOT)):build.combined.digest(p) for p in paths},
                  scope='All completed column hashes and input hashes checked; both full matrix shapes/finiteness/positive norms/unit column norms and unchanged previous benchmark RHS. Not full assembly replay, rank, fit or physical qualification.')
    if args.verify:
        assert json.loads((OUT/'report.json').read_text())==result
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        (OUT/'report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='hashes'},indent=2),flush=True)
    assert result['passed']


if __name__=='__main__':
    main()
