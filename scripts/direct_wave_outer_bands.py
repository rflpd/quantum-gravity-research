"""Separate upper/lower positive-band additions with retained failure records."""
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
    out=Path('data/derived/direct-wave-outer-bands-v1')
    out.mkdir(exist_ok=False)
    bands={'upper':(1.3,1.7,(32,64)),'lower':(.05,.1,(16,32))}
    parent=Path('data/derived/direct-wave-high-band-v1')
    metadata=json.loads((parent/'summary.json').read_text())
    source=parent/'time_response.npz'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==metadata['arrays_sha256']
    with np.load(source) as data:
        time,base=data['time'],data['total']
    paths=[Path(__file__),source,parent/'summary.json',Path('scripts/direct_wave_offgrid_band.py'),
           Path('scripts/direct_wave_offgrid_time_refinement.py'),Path('scripts/direct_wave_matched_band.py')]
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    rows=[]
    jobs=[]
    for name,(lo,hi,orders) in bands.items():
        folder=out/name
        folder.mkdir()
        for order in orders:
            nodes,weights=roots_legendre(order)
            jobs.extend((name,folder,order,i,float((lo+hi)/2+(hi-lo)*x/2),float((hi-lo)*w/2))
                        for i,(x,w) in enumerate(zip(nodes,weights)))
    with ThreadPoolExecutor(max_workers=16) as pool:
        pending={pool.submit(case,folder,order,i,omega,weight):name
                 for name,folder,order,i,omega,weight in jobs}
        for future in as_completed(pending):
            row=future.result()
            row['band_name']=pending[future]
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=sorted(rows,key=lambda r:(r['band_name'],r['order'],r['index'])),
                batch_terminal=len(rows)==len(jobs),bands=bands,workers=16,hashes=hashes),indent=2)+'\n')
            if len(rows)%8==0 or row['status']!='complete':
                print(json.dumps(dict(completed=len(rows),total=len(jobs),band=row['band_name'],status=row['status'])),flush=True)
    summaries=[]
    total=base.copy()
    arrays=dict(time=time,base=base)
    for name,(_,_,orders) in bands.items():
        group=[r for r in rows if r['band_name']==name]
        if any(r['status']!='complete' for r in group):
            summaries.append(dict(band=name,status='incomplete_not_added'))
            continue
        for row in group:
            for run in row['rows']:
                assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
        coarse,fine=[transform([r for r in group if r['order']==order],time) for order in orders]
        total+=fine
        arrays[name]=fine
        arrays[name+'_coarse']=coarse
        intervals=[]
        for left,right in ((100,200),(240,280),(280,320),(320,400),(0,400)):
            mask=(time>=left)&(time<=right)
            def norm(v):
                return np.sqrt(simpson(abs(v[:,mask])**2,x=time[mask],axis=1))
            intervals.append(dict(interval=[left,right],addition_over_old=(norm(fine)/norm(base)).tolist(),
                quadrature_over_addition=(norm(fine-coarse)/norm(fine)).tolist(),
                quadrature_over_old=(norm(fine-coarse)/norm(base)).tolist()))
        summaries.append(dict(band=name,status='complete',intervals=intervals,
            max_source_sampling=max(max(r['sampling_relative']) for r in group)))
    arrays['total_available']=total
    path=out/'responses.npz'
    np.savez(path,**arrays)
    summary=dict(bands=summaries,all_bands_complete=all(s['status']=='complete' for s in summaries),
        arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        scope='Positive extensions only; incomplete bands never silently added; no zero or negative completion')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
