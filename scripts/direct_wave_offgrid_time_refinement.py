"""Higher-order off-grid physical spectrum and late inverse-transform check."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.special import roots_legendre

from direct_wave_offgrid_band import case


def transform(rows,time):
    group=sorted(rows,key=lambda r:r['index'])
    w=np.array([r['omega'] for r in group])
    weights=np.array([r['weight'] for r in group])
    z=np.array([[complex(*v) for v in r['rows'][-1]['totals']] for r in group])
    return np.sum(weights[:,None,None]*z[:,:,None]*np.exp(-1j*w[:,None,None]*time),axis=0)


def main():
    out=Path('data/derived/direct-wave-offgrid-time-refinement-v1')
    out.mkdir(exist_ok=False)
    parent=Path('data/derived/direct-wave-offgrid-band-v1/report.json')
    old=json.loads(parent.read_text())
    assert old['batch_terminal'] and all(r['status']=='complete' for r in old['rows'])
    paths=[Path(__file__),parent,Path('scripts/direct_wave_offgrid_band.py'),
           Path('scripts/direct_wave_matched_band.py'),
           Path('data/derived/direct-wave-band-time-controls-v1/report.json')]
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    nodes,weights=roots_legendre(128)
    rows=[]
    with ThreadPoolExecutor(max_workers=16) as pool:
        futures=[pool.submit(case,out,128,i,float(.5+.4*x),float(.4*w))
                 for i,(x,w) in enumerate(zip(nodes,weights))]
        for future in as_completed(futures):
            row=future.result()
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=sorted(rows,key=lambda r:r['index']),
                batch_terminal=len(rows)==128,workers=16,hashes=hashes),indent=2)+'\n')
            if len(rows)%8==0 or row['status']!='complete':
                print(json.dumps(dict(completed=len(rows),total=128,last_status=row['status'])),flush=True)
    assert all(r['status']=='complete' for r in rows)
    for row in rows:
        for run in row['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    time=np.linspace(0,400,1601)
    fine=transform(rows,time)
    coarse=transform([r for r in old['rows'] if r['order']==64],time)
    reference=Path('data/derived/direct-wave-band-time-controls-v1/case_0.0.npz')
    with np.load(reference) as d:
        assert np.array_equal(time,d['time'])
        uniform=d['fine']
    intervals=[]
    for left,right in ((0,100),(100,200),(200,300),(300,400),(0,400)):
        mask=(time>=left)&(time<=right)
        t=time[mask]
        def norms(v):
            return np.sqrt(simpson(abs(v[:,mask])**2,x=t,axis=1))
        n=norms(fine)
        intervals.append(dict(interval=[left,right],
            gauss_refinement=(norms(coarse-fine)/n).tolist(),
            uniform_difference=(norms(uniform-fine)/n).tolist(),
            source_window_ratios=[float(np.sqrt(simpson(abs(fine[j,mask]-fine[1,mask])**2,x=t))/n[1]) for j in (0,2)]))
    arrays=out/'time_response.npz'
    np.savez(arrays,time=time,gauss128=fine,gauss64=coarse,uniform=uniform)
    summary=dict(intervals=intervals,max_source_sampling=max(max(r['sampling_relative']) for r in rows),
        arrays_sha256=hashlib.sha256(arrays.read_bytes()).hexdigest(),
        reference_sha256=hashlib.sha256(reference.read_bytes()).hexdigest(),verified_source_arrays=256,
        scope='Raw positive-band response only; no full waveform or physics anomaly')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
