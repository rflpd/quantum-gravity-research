"""Physical positive-frequency extension, with two off-grid resolutions."""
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
    out=Path('data/derived/direct-wave-high-band-v1')
    out.mkdir(exist_ok=False)
    parent=Path('data/derived/direct-wave-offgrid-time-refinement-v1/report.json')
    previous=json.loads(parent.read_text())
    assert previous['batch_terminal'] and all(r['status']=='complete' for r in previous['rows'])
    paths=[Path(__file__),parent,Path('scripts/direct_wave_offgrid_band.py'),
           Path('scripts/direct_wave_offgrid_time_refinement.py'),Path('scripts/direct_wave_matched_band.py')]
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    jobs=[]
    for order in (32,64):
        nodes,weights=roots_legendre(order)
        jobs.extend((order,i,float(1.1+.2*x),float(.2*w)) for i,(x,w) in enumerate(zip(nodes,weights)))
    rows=[]
    with ThreadPoolExecutor(max_workers=16) as pool:
        futures=[pool.submit(case,out,*job) for job in jobs]
        for future in as_completed(futures):
            row=future.result()
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=sorted(rows,key=lambda r:(r['order'],r['index'])),
                band=[.9,1.3],batch_terminal=len(rows)==96,workers=16,hashes=hashes),indent=2)+'\n')
            if len(rows)%8==0 or row['status']!='complete':
                print(json.dumps(dict(completed=len(rows),total=96,last_status=row['status'])),flush=True)
    assert all(r['status']=='complete' for r in rows)
    for row in rows:
        for run in row['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    time=np.linspace(0,400,1601)
    base=transform(previous['rows'],time)
    coarse,fine=[transform([r for r in rows if r['order']==order],time) for order in (32,64)]
    total=base+fine
    intervals=[]
    for left,right in ((100,200),(240,280),(280,320),(320,400),(0,400)):
        mask=(time>=left)&(time<=right)
        t=time[mask]
        def norm(v):
            return np.sqrt(simpson(abs(v[:,mask])**2,x=t,axis=1))
        intervals.append(dict(interval=[left,right],
            extension_relative_to_base=(norm(fine)/norm(base)).tolist(),
            extension_quadrature_relative=(norm(fine-coarse)/norm(fine)).tolist(),
            quadrature_relative_to_total=(norm(fine-coarse)/norm(total)).tolist(),
            startup_ratios=[float(np.sqrt(simpson(abs(total[j,mask]-total[1,mask])**2,x=t))/norm(total)[1]) for j in (0,2)]))
    path=out/'time_response.npz'
    np.savez(path,time=time,base=base,extension64=fine,extension32=coarse,total=total)
    summary=dict(intervals=intervals,peak_times=[float(time[np.argmax(abs(v))]) for v in total],
        max_source_sampling=max(max(r['sampling_relative']) for r in rows),verified_arrays=192,
        arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        scope='Raw positive band [0.1,1.3]; still no negative/zero-frequency completion or strain conversion')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
