"""Explicit negative-frequency coverage at fixed m=2; no reality shortcut."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.special import roots_legendre

from direct_wave_offgrid_band import case
from direct_wave_offgrid_time_refinement import transform


def main():
    out=Path('data/derived/direct-wave-negative-band-v1')
    out.mkdir(exist_ok=False)
    parent=Path('data/derived/direct-wave-outer-bands-v1')
    source=parent/'responses.npz'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==json.loads((parent/'summary.json').read_text())['arrays_sha256']
    with np.load(source) as d:
        time=d['time']
        base=d['base']+d['lower']
    paths=[Path(__file__),source,parent/'summary.json',Path('scripts/direct_wave_offgrid_band.py'),
           Path('scripts/direct_wave_offgrid_time_refinement.py'),Path('scripts/direct_wave_matched_band.py')]
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    jobs=[]
    for order in (32,64):
        nodes,weights=roots_legendre(order)
        jobs.extend((order,i,float(-.175+.125*x),float(.125*w)) for i,(x,w) in enumerate(zip(nodes,weights)))
    rows=[]
    with ThreadPoolExecutor(max_workers=16) as pool:
        pending=[pool.submit(case,out,*job) for job in jobs]
        for future in as_completed(pending):
            row=future.result()
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=sorted(rows,key=lambda r:(r['order'],r['index'])),
                batch_terminal=len(rows)==96,workers=16,band=[-.3,-.05],hashes=hashes),indent=2)+'\n')
            if len(rows)%8==0 or row['status']!='complete':
                print(json.dumps(dict(completed=len(rows),total=96,status=row['status'])),flush=True)
    assert all(r['status']=='complete' for r in rows)
    for r in rows:
        for run in r['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    coarse,fine=[transform([r for r in rows if r['order']==order],time) for order in (32,64)]
    total=base+fine
    intervals=[]
    for left,right in ((100,200),(240,280),(280,320),(320,400),(0,400)):
        mask=(time>=left)&(time<=right)
        def norm(v):
            return np.sqrt(simpson(abs(v[:,mask])**2,x=time[mask],axis=1))
        intervals.append(dict(interval=[left,right],addition_over_base=(norm(fine)/norm(base)).tolist(),
            quadrature_over_addition=(norm(fine-coarse)/norm(fine)).tolist(),
            quadrature_over_base=(norm(fine-coarse)/norm(base)).tolist()))
    path=out/'responses.npz'
    np.savez(path,time=time,positive_base=base,negative64=fine,negative32=coarse,total=total)
    summary=dict(intervals=intervals,max_source_sampling=max(max(r['sampling_relative']) for r in rows),
        strict_sampling_failures=sum(max(r['sampling_relative'])>1e-8 for r in rows),
        arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),verified_arrays=192,
        scope='Only negative [-0.3,-0.05] plus positive [0.05,1.3]; central gap and outer bands remain')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
