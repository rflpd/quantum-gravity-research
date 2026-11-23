"""Bounded concurrent off-grid frequency quadrature using unchanged source checks."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import subprocess

import numpy as np
from scipy.special import roots_legendre


def case(out, order, index, omega, weight):
    env = {**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1'}
    ap,output = out/f'angular_{order}_{index}.json',out/f'case_{order}_{index}.json'
    row = dict(order=order,index=index,omega=float(omega),weight=float(weight))
    try:
        angular = subprocess.run(['.tools/direct-wave/bin/python','scripts/direct_wave_frequency_extension.py',
            '--angular','--omega',str(omega)],capture_output=True,text=True,timeout=60,env=env)
        if angular.returncode:
            return {**row,'status':'angular_failed','stderr':angular.stderr}
        json.loads(angular.stdout)
        ap.write_text(angular.stdout)
        run = subprocess.run(['.tools/pybhpt/bin/python','scripts/direct_wave_matched_band.py',
            '--omega',str(omega),'--angular',str(ap),'--output',str(output)],
            capture_output=True,text=True,timeout=120,env=env)
        row.update(exit_code=run.returncode,stderr=run.stderr,
                   status='complete' if run.returncode==0 else 'source_failed')
        if run.returncode==0:
            row.update(json.loads(output.read_text()))
            row['angular_sha256']=hashlib.sha256(ap.read_bytes()).hexdigest()
    except subprocess.TimeoutExpired:
        row['status']='timeout_child_killed_and_reaped'
    return row


def main():
    out=Path('data/derived/direct-wave-offgrid-band-v1')
    out.mkdir(exist_ok=False)
    reference=Path('data/derived/direct-wave-band-refinement-l4/summary.json')
    paths=[Path(__file__),reference,Path('scripts/direct_wave_matched_band.py'),
           Path('scripts/direct_wave_frequency_extension.py'),Path('scripts/direct_wave_regular_integral.py'),
           Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')]
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    jobs=[]
    for order in (32,64):
        nodes,weights=roots_legendre(order)
        jobs.extend((order,i,float(.5+.4*x),float(.4*w)) for i,(x,w) in enumerate(zip(nodes,weights)))
    rows=[]
    with ThreadPoolExecutor(max_workers=16) as pool:
        futures=[pool.submit(case,out,*job) for job in jobs]
        for future in as_completed(futures):
            row=future.result()
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=sorted(rows,key=lambda r:(r['order'],r['index'])),
                batch_terminal=len(rows)==len(jobs),workers=16,hashes=hashes,
                scope='Off-grid quadrature of same positive-band model, not independent physics'),indent=2)+'\n')
            print(json.dumps(dict(completed=len(rows),total=len(jobs),order=row['order'],
                omega=row['omega'],status=row['status'])),flush=True)
    assert all(r['status']=='complete' for r in rows)
    estimates=[]
    for order in (32,64):
        group=sorted([r for r in rows if r['order']==order],key=lambda r:r['index'])
        weights=np.array([r['weight'] for r in group])
        z=np.array([[complex(*v) for v in r['rows'][-1]['totals']] for r in group])
        norm=np.sqrt(np.sum(weights*abs(z[:,1])**2))
        ratios=[np.sqrt(np.sum(weights*abs(z[:,j]-z[:,1])**2))/norm for j in (0,2)]
        estimates.append([float(norm),*map(float,ratios)])
    target=np.array(json.loads(reference.read_text())['estimates'][-1])
    for row in rows:
        for run in row['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    changes=abs(np.array(estimates[1])/np.array(estimates[0])-1)
    cross=abs(np.array(estimates[1])/target-1)
    summary=dict(estimates=estimates,orders=[32,64],relative_refinement=changes.tolist(),
        relative_to_uniform=cross.tolist(),threshold=.01,
        gate_pass=bool(np.all(changes<.01) and np.all(cross<.01)),
        max_source_sampling=max(max(r['sampling_relative']) for r in rows),
        verified_arrays=2*len(rows),hashes=hashes)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
