"""Locate the failed comparison and triangulate against the native MST solution."""
import hashlib
import json
from pathlib import Path
import tomllib

import cybhpt_full
import numpy as np

from direct_wave_piecewise_integral import PiecewiseIn, angular_for


def main():
    inp = Path('data/derived/direct-wave-nearhorizon-input-v1')
    independent = Path('data/derived/direct-wave-nearhorizon-radial-v1')
    local = Path('data/derived/direct-wave-nearhorizon-local-v1')
    comparison = Path('data/derived/direct-wave-nearhorizon-comparison-v1')
    paths = [Path(__file__),Path(cybhpt_full.__file__),Path('scripts/direct_wave_piecewise_integral.py')]
    for root in (inp,independent,local,comparison):
        path = root/'report.json'
        report = json.loads(path.read_text())
        for filename,digest in report['hashes'].items():
            assert hashlib.sha256(Path(filename).read_bytes()).hexdigest()==digest
        paths.append(path)
    data = np.load(inp/'nodes.npz')
    radii,gaps = data['radii'],data['gaps']
    sort = np.argsort(radii)
    reverse = np.argsort(sort)
    rows = []
    for omega in (.5,-.5):
        native = PiecewiseIn(omega,angular_for(omega)['lam']).mst(radii[sort])[:,reverse]
        radial_path = independent/str(omega)/'radial.toml'
        j = tomllib.loads(radial_path.read_text())
        julia = np.array([[complex(*z) for z in j[k]] for k in ('values','derivatives')])
        lpath,cpath = local/f'{omega}.npz',comparison/f'{omega}.npz'
        loc,cmp = np.load(lpath),np.load(cpath)
        production = np.array([loc['radial'],loc['derivative']])
        paths.extend([radial_path,lpath,cpath])
        error_native = abs(native/production-1)
        error_julia = abs(julia/production-1)
        source_error = abs(cmp['source']/loc['source']-1)
        bins = []
        for minimum in (1e-5,3e-5,1e-4,1e-3,.01):
            mask = gaps>=minimum
            bins.append(dict(minimum_gap=minimum,nodes=int(mask.sum()),
                             julia_vs_production_radial=float(np.max(error_julia[:,mask])),
                             mst_vs_production_radial=float(np.max(error_native[:,mask])),
                             source_relative_difference=float(np.max(source_error[mask]))))
        index = np.unravel_index(np.argmax(error_julia),error_julia.shape)
        rows.append(dict(omega=omega,bins=bins,
                         maximum_mst_vs_production=float(np.max(error_native)),
                         mst_diagnostic_gate_pass=bool(np.isfinite(error_native).all() and np.max(error_native)<1e-8),
                         maximum_julia_vs_production=float(np.max(error_julia)),
                         worst_julia_gap=float(gaps[index[1]]),
                         worst_julia_quantity=('value','derivative')[index[0]]))
    out = Path('data/derived/direct-wave-nearhorizon-diagnosis-v1')
    out.mkdir(exist_ok=False)
    report = dict(rows=rows,mst_diagnostic_relative_threshold=1e-8,
                  original_comparison_still_failed=True,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Radial implementation diagnostic, not a repair or proof of which internal operation causes loss. Native MST and production series share physical conventions; no new physics.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
