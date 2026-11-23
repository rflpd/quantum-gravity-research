"""Archive a verified combined spectrum and interval refinement diagnostics."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson


def main(level):
    root = Path('data/derived')
    names = ['direct-wave-matched-band-v1','direct-wave-band-midpoints-v1']
    names += [f'direct-wave-band-refinement-l{k}' for k in range(2,level+1)]
    rows,hashes = [],{}
    for name in names:
        p = root/name/'report.json'
        d = json.loads(p.read_text())
        assert d['batch_terminal'] and all(r.get('exit_code')==0 for r in d['rows'])
        for path,digest in d['hashes'].items():
            assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
        hashes[str(p)] = hashlib.sha256(p.read_bytes()).hexdigest()
        rows.extend(d['rows'])
    rows.sort(key=lambda r:r['omega'])
    w = np.array([r['omega'] for r in rows])
    z = np.array([[complex(*v) for v in r['rows'][-1]['totals']] for r in rows])
    for r in rows:
        for run in r['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    width = 2**level
    intervals = []
    for i in range(0,len(w)-1,width):
        x,v = w[i:i+width+1],z[i:i+width+1]
        f = np.column_stack([abs(v[:,1])**2,abs(v[:,0]-v[:,1])**2,abs(v[:,2]-v[:,1])**2])
        fine = simpson(f,x=x,axis=0)
        coarse = simpson(f[::2],x=x[::2],axis=0)
        intervals.append(dict(left=float(x[0]),right=float(x[-1]),
                              fine_squared_norms=fine.tolist(),change=(fine-coarse).tolist()))
    out = root/f'direct-wave-band-intervals-l{level}'
    out.mkdir(exist_ok=False)
    path = out/'spectrum.npz'
    np.savez(path,omega=w,raw_coefficients=z,durations=np.array([30,60,90]))
    report = dict(intervals=intervals,hashes=hashes,
        spectrum_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope='Finite positive-band raw spectrum only; not observer strain or a full waveform')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--level',type=int,required=True)
    main(p.parse_args().level)
