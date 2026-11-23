"""Coarse/fine frequency-grid diagnostic; no time-domain waveform inference."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson


def main():
    source = Path('data/derived/direct-wave-matched-band-v1/report.json')
    d = json.loads(source.read_text())
    assert d['batch_terminal'] and all(r.get('exit_code')==0 for r in d['rows'])
    for path,digest in d['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
    for row in d['rows']:
        for run in row['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    omega = np.array([r['omega'] for r in d['rows']])
    z = np.array([[complex(*v) for v in r['rows'][-1]['totals']] for r in d['rows']])
    estimates = []
    for stride in (2,1):
        w,values = omega[::stride],z[::stride]
        norm = np.sqrt(simpson(abs(values[:,1])**2,x=w))
        ratios = [float(np.sqrt(simpson(abs(values[:,j]-values[:,1])**2,x=w))/norm) for j in (0,2)]
        estimates.append(dict(step=.1*stride,baseline_band_norm=float(norm),difference_ratios=ratios))
    out = Path('data/derived/direct-wave-matched-band-summary-v1')
    out.mkdir(exist_ok=False)
    report = dict(estimates=estimates,
        max_source_sampling=max(max(r['sampling_relative']) for r in d['rows']),
        pointwise_difference_ratios=(abs(z[:,[0,2]]-z[:,1,None])/abs(z[:,1,None])).tolist(),
        omega=omega.tolist(),
        scope='Diagnostic raw-coefficient norm over fixed positive band only; not radiated energy or observed strain',
        source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
