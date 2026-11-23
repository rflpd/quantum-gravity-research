"""Finite positive-band inverse transforms, not complete observer waveforms."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson


def main():
    source=Path('data/derived/direct-wave-band-intervals-l4')
    meta=json.loads((source/'report.json').read_text())
    path=source/'spectrum.npz'
    assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['spectrum_sha256']
    with np.load(path) as data:
        w,z=data['omega'],data['raw_coefficients']
    gp=Path('data/derived/direct-wave-offgrid-band-v1/report.json')
    report=json.loads(gp.read_text())
    assert report['batch_terminal'] and all(r['status']=='complete' for r in report['rows'])
    group=sorted([r for r in report['rows'] if r['order']==64],key=lambda r:r['index'])
    gw=np.array([r['omega'] for r in group])
    weights=np.array([r['weight'] for r in group])
    gz=np.array([[complex(*v) for v in r['rows'][-1]['totals']] for r in group])
    time=np.linspace(0,400,801)
    values=[]
    for stride in (2,1):
        x,v=w[::stride],z[::stride]
        values.append(simpson(v[:,:,None]*np.exp(-1j*x[:,None,None]*time),x=x,axis=0))
    gauss=np.sum(weights[:,None,None]*gz[:,:,None]*np.exp(-1j*gw[:,None,None]*time),axis=0)
    fine=values[-1]
    norms=np.linalg.norm(fine,axis=1)
    rows=[]
    for left,right in ((0,100),(100,200),(200,300),(300,400)):
        mask=(time>=left)&(time<=right)
        baseline=np.linalg.norm(fine[1,mask])
        rows.append(dict(interval=[left,right],
            startup_difference_ratios=[float(np.linalg.norm(fine[j,mask]-fine[1,mask])/baseline) for j in (0,2)],
            gauss_relative=float(np.linalg.norm(gauss[1,mask]-fine[1,mask])/baseline)))
    out=Path('data/derived/direct-wave-band-time-v1')
    out.mkdir(exist_ok=False)
    arrays=out/'response.npz'
    np.savez(arrays,time=time,uniform_fine=fine,uniform_coarse=values[0],gauss=gauss,durations=[30,60,90])
    result=dict(scope='Raw inverse over positive band [0.1,0.9], no angular factor, no strain conversion, no full waveform',
        convention='integral d_omega Z_raw exp(-i omega u), no extra 1/(2pi)',
        clock='Unshifted source release origin; not NR-peak aligned',
        uniform_relative=(np.linalg.norm(fine-values[0],axis=1)/norms).tolist(),
        gauss_relative=(np.linalg.norm(fine-gauss,axis=1)/norms).tolist(),
        intervals=rows,arrays_sha256=hashlib.sha256(arrays.read_bytes()).hexdigest(),
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),path,gp]})
    (out/'report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
