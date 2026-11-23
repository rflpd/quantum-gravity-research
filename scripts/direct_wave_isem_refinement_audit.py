"""Check saved dense ISEM resolution refinement without rerunning the solver."""
import hashlib
import json
from pathlib import Path

import numpy as np

from direct_wave_isem_grid_compare_v2 import verify


def main():
    roots = [Path(f'data/derived/direct-wave-nearhorizon-isem-n{n}-v2') for n in (32,48)]
    reports = [verify(p/'report.json') for p in roots]
    assert all(r['gate_pass'] for r in reports)
    paths = [Path(__file__)] + [p/'report.json' for p in roots]
    rows = []
    for omega in (.5,-.5):
        files = [p/f'{omega}.npz' for p in roots]
        paths.extend(files)
        arrays = [np.load(p) for p in files]
        a,b = [x['integrand'] for x in arrays]
        assert a.shape==b.shape==(1008,)
        pointwise = float(np.max(abs(a-b)/np.maximum(abs(b),1e-100)))
        cases = [next(x for x in r['rows'] if x['omega']==omega) for r in reports]
        z0,z1 = [complex(*r['integrals'][-1]) for r in cases]
        integral = float(abs(z0-z1)/abs(z1))
        normalization = float(abs(arrays[0]['wronskian']/arrays[1]['wronskian']-1))
        metrics = [pointwise,integral,normalization]
        rows.append(dict(omega=omega,maximum_pointwise_change=pointwise,
                         relative_integral_change=integral,normalization_change=normalization,
                         gate_pass=all(np.isfinite(x) and x<1e-6 for x in metrics)))
    out = Path('data/derived/direct-wave-isem-refinement-audit-v1')
    out.mkdir(exist_ok=False)
    report = dict(rows=rows,gate_pass=all(r['gate_pass'] for r in rows),threshold=1e-6,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='N32/N48 comparison on the same 1008-node grid at two frequencies. Not full-source or frequency-wide validation; shared GR and angular inputs.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__ == '__main__':
    main()
