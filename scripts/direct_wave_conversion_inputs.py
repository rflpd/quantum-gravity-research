"""Native MST reference vectors for a conversion-conditioning experiment."""
import hashlib
import json
from pathlib import Path

import cybhpt_full
import numpy as np

from direct_wave_piecewise_integral import PiecewiseIn, angular_for


def main():
    parent = Path('data/derived/direct-wave-nearhorizon-diagnosis-v1/report.json')
    report = json.loads(parent.read_text())
    assert all(r['mst_diagnostic_gate_pass'] for r in report['rows'])
    for name,digest in report['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    out = Path('data/derived/direct-wave-conversion-input-v1')
    out.mkdir(exist_ok=False)
    rp = 1+np.sqrt(1-.7**2)
    gaps = np.array([1e-5,1e-4,1e-3,1e-2])
    radii = rp+gaps
    rows = []
    for omega in (.5,-.5):
        lam = angular_for(omega)['lam']
        reference = PiecewiseIn(omega,lam).mst(radii)
        assert np.isfinite(reference).all()
        for i,r in enumerate(radii):
            v,dv = reference[:,i]
            rows.append([omega,lam,r,v.real,v.imag,dv.real,dv.imag])
    np.savetxt(out/'reference.tsv',rows,delimiter='\t',fmt='%.17g')
    paths = [Path(__file__),parent,Path(cybhpt_full.__file__),out/'reference.tsv',
             Path('scripts/direct_wave_piecewise_integral.py'),
             Path('data/derived/direct-wave-angular-gate-v1/report.json'),
             Path('data/derived/direct-wave-frequency-gate-v1/angular.json')]
    record = dict(columns=['omega','lambda','r','real_R','imag_R','real_dR','imag_dR'],
                  gaps=gaps.tolist(),spin=.7,rows=len(rows),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Rounded native MST vectors for synthetic conversion round trips, not new ODE solutions.')
    (out/'report.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record),flush=True)


if __name__=='__main__':
    main()
