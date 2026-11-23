"""Outer negative band with relative and absolute resolution-change records."""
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
    out=Path('data/derived/direct-wave-negative-outer-v1')
    out.mkdir(exist_ok=False)
    parent=Path('data/derived/direct-wave-central-gap-v1')
    source=parent/'responses.npz'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==json.loads((parent/'summary.json').read_text())['arrays_sha256']
    with np.load(source) as d:
        time,base=d['time'],d['total']
    paths=[Path(__file__),source,parent/'summary.json',Path('scripts/direct_wave_offgrid_band.py'),
           Path('scripts/direct_wave_offgrid_time_refinement.py'),Path('scripts/direct_wave_matched_band.py')]
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    jobs=[]
    for order in (64,128):
        nodes,weights=roots_legendre(order)
        jobs.extend((order,i,float(-.8+.5*x),float(.5*w)) for i,(x,w) in enumerate(zip(nodes,weights)))
    rows=[]
    with ThreadPoolExecutor(max_workers=16) as pool:
        futures=[pool.submit(case,out,*job) for job in jobs]
        for future in as_completed(futures):
            row=future.result()
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=sorted(rows,key=lambda r:(r['order'],r['index'])),
                batch_terminal=len(rows)==192,band=[-1.3,-.3],workers=16,hashes=hashes),indent=2)+'\n')
            if len(rows)%16==0 or row['status']!='complete':
                print(json.dumps(dict(completed=len(rows),total=192,status=row['status'])),flush=True)
    assert all(r['status']=='complete' for r in rows)
    for r in rows:
        for run in r['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    coarse,fine=[transform([r for r in rows if r['order']==order],time) for order in (64,128)]
    selected=[r for r in rows if r['order']==128]
    envelope=np.sum([r['weight']*abs(np.array([complex(*v) for v in r['rows'][1]['totals']])-
                                   np.array([complex(*v) for v in r['rows'][0]['totals']])) for r in selected],axis=0)
    intervals=[]
    for left,right in ((100,200),(240,280),(280,320),(320,400),(0,400)):
        mask=(time>=left)&(time<=right)
        def norm(v):
            return np.sqrt(simpson(abs(v[:,mask])**2,x=time[mask],axis=1))
        source_change=np.sqrt(right-left)*envelope/norm(base)
        frequency_change=norm(fine-coarse)/norm(base)
        intervals.append(dict(interval=[left,right],addition_over_base=(norm(fine)/norm(base)).tolist(),
            quadrature_over_addition=(norm(fine-coarse)/norm(fine)).tolist(),
            quadrature_over_base=frequency_change.tolist(),source_change_bound_over_base=source_change.tolist(),
            impact_gate_pass=bool(np.all(source_change+frequency_change<.001))))
    path=out/'responses.npz'
    np.savez(path,time=time,base=base,extension128=fine,extension64=coarse,total=base+fine)
    summary=dict(intervals=intervals,max_source_sampling=max(max(r['sampling_relative']) for r in rows),
        strict_sampling_failures=sum(max(r['sampling_relative'])>1e-8 for r in rows),
        total_impact_threshold=.001,verified_arrays=384,
        arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        scope='Finite raw band [-1.3,1.3], qualified central estimate; no outer-tail bound or strain conversion')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
