"""Open half-band quadratures and shrinking central exclusion controls."""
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
    out=Path('data/derived/direct-wave-central-gap-v1')
    out.mkdir(exist_ok=False)
    parent=Path('data/derived/direct-wave-negative-band-v1')
    sp=parent/'responses.npz'
    assert hashlib.sha256(sp.read_bytes()).hexdigest()==json.loads((parent/'summary.json').read_text())['arrays_sha256']
    with np.load(sp) as d:
        time,base=d['time'],d['total']
    paths=[Path(__file__),sp,parent/'summary.json',Path('scripts/direct_wave_offgrid_band.py'),
           Path('scripts/direct_wave_offgrid_time_refinement.py'),Path('scripts/direct_wave_matched_band.py')]
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    jobs=[]
    exclusions=(0.,.00125,.000625)
    for epsilon in exclusions:
        for sign in (-1,1):
            folder=out/f'eps_{epsilon}_sign_{sign}'
            folder.mkdir()
            for order in (8,16):
                nodes,weights=roots_legendre(order)
                for i,(x,w) in enumerate(zip(nodes,weights)):
                    omega=sign*((.05+epsilon)/2+(.05-epsilon)*x/2)
                    assert omega!=0
                    jobs.append((epsilon,sign,folder,order,i,float(omega),float((.05-epsilon)*w/2)))
    rows=[]
    with ThreadPoolExecutor(max_workers=16) as pool:
        pending={pool.submit(case,folder,order,i,omega,weight):(epsilon,sign)
                 for epsilon,sign,folder,order,i,omega,weight in jobs}
        for future in as_completed(pending):
            row=future.result()
            row['exclusion'],row['sign']=pending[future]
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=sorted(rows,key=lambda r:(r['exclusion'],r['sign'],r['order'],r['index'])),
                batch_terminal=len(rows)==len(jobs),workers=16,hashes=hashes),indent=2)+'\n')
            if len(rows)%12==0 or row['status']!='complete':
                print(json.dumps(dict(completed=len(rows),total=len(jobs),status=row['status'])),flush=True)
    assert all(r['status']=='complete' for r in rows)
    for r in rows:
        for run in r['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    responses={}
    arrays=dict(time=time,base=base)
    for epsilon in exclusions:
        for order in (8,16):
            combined=sum(transform([r for r in rows if r['exclusion']==epsilon and r['order']==order and r['sign']==sign],time)
                         for sign in (-1,1))
            responses[epsilon,order]=combined
            arrays[f'central_{epsilon}_{order}']=combined
    full=responses[0.,16]
    arrays['total']=base+full
    intervals=[]
    for left,right in ((100,200),(240,280),(280,320),(320,400),(0,400)):
        mask=(time>=left)&(time<=right)
        def norm(v):
            return np.sqrt(simpson(abs(v[:,mask])**2,x=time[mask],axis=1))
        intervals.append(dict(interval=[left,right],addition_over_base=(norm(full)/norm(base)).tolist(),
            frequency_change_over_addition=(norm(full-responses[0.,8])/norm(full)).tolist(),
            frequency_change_over_base=(norm(full-responses[0.,8])/norm(base)).tolist(),
            exclusions=[dict(epsilon=e,change_over_base=(norm(full-responses[e,16])/norm(base)).tolist()) for e in exclusions[1:]]))
    path=out/'responses.npz'
    np.savez(path,**arrays)
    summary=dict(intervals=intervals,max_source_sampling=max(max(r['sampling_relative']) for r in rows),
        minimum_sampled_abs_frequency=min(abs(r['omega']) for r in rows),
        verified_arrays=2*len(rows),arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        scope='Numerical open quadrature across central band, not an analytic zero-frequency or strain limit')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
