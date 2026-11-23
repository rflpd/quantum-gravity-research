"""Planning diagnostics from verified existing arrays, not rigorous tail bounds."""
import hashlib
import json
from pathlib import Path

import numpy as np


def main():
    root = Path('data/derived/direct-wave-input-precision-v1')
    out = Path('data/derived/direct-wave-interval-domain-audit-v2')
    out.mkdir(exist_ok=False)
    cpath = root/'rebuilt.json'
    c = json.loads(cpath.read_text())
    paths = [Path(__file__),cpath,root/'report.json']
    records = []
    for panels in (128,256):
        path = root/f'rebuilt_{panels}.npz'
        receipt_path = path.with_suffix('.json')
        receipt = json.loads(receipt_path.read_text())
        assert hashlib.sha256(path.read_bytes()).hexdigest()==receipt['arrays_sha256']
        assert receipt['omega']==-.5 and receipt['endpoint']==-75
        paths.extend([path,receipt_path])
        data = np.load(path)
        terms = data['weights']*data['integrand']
        total = np.sum(terms)
        recorded = complex(*receipt['integral'])
        assert abs(total-recorded)<1e-18
        absolute = float(np.sum(abs(terms)))
        regions = []
        for gap in (1e-3,1e-5,1e-7,1e-9):
            mask = data['gap']<gap
            norm = float(np.sum(abs(terms[mask])))
            regions.append(dict(gap_below=gap,sampled_absolute_norm=norm,
                                norm_over_total_magnitude=norm/abs(total),nodes=int(mask.sum())))
        records.append(dict(panels=panels,total=[total.real,total.imag],
                            sampled_absolute_norm=absolute,cancellation_ratio=absolute/abs(total),
                            startup_above_3p5_sampled_norm=float(np.sum(abs(terms[data['gap']>3.5-c['rp']]))),
                            near_horizon=regions))
    report = dict(omega=-.5,records=records,numpy_version=np.__version__,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Existing matched-input local arrays only. Masks cut through panels; sampled absolute norms are planning diagnostics, not exact interval integrals, certified omission bounds or independent validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(records),flush=True)


if __name__ == '__main__':
    main()
