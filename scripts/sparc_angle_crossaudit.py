"""Cross-formulation audit of earlier passes, with no status overwrites."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import io
import json
import os
from pathlib import Path
import time
import zipfile
import numpy as np
from astropy.table import Table
from scripts.sparc_amplitude_quadrature import integrate_order
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior


def audit(job):
    name,data,meta,old=job
    started=time.monotonic()
    result=dict(galaxy=name,old_log_integral=old,worker_pid=os.getpid())
    try:
        runs=[integrate_order(data,meta,128,64,angle,prior_factory=PhysicalAnglePrior)
              for angle in (256,512)]
        change=abs(runs[1]['log_integral']-runs[0]['log_integral'])
        cross=abs(runs[-1]['log_integral']-old)
        result.update(runs=runs,angle_refinement=change,cross_difference=cross,
                      status='pass' if max(change,cross)<.01 else 'cross_failure')
    except Exception as error:
        result.update(status='exception',error=repr(error))
    result['elapsed_seconds']=time.monotonic()-started
    return result


def main():
    root=Path(__file__).resolve().parents[1]
    for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(name)=='1'
    previous=root/'data/derived/sparc-full-baseline-v1'
    provenance=json.loads((previous/'provenance.json').read_text())
    old={name:json.loads((previous/(name+'.json')).read_text()) for name in provenance['expected_galaxies']}
    selected={name:r for name,r in old.items() if r['numerical_qualified']}
    raw=root/'data/raw/sparc-source-gate-v1'
    for r in provenance['inputs']:
        assert hashlib.sha256((raw/r['name']).read_bytes()).hexdigest()==r['sha256']
    sample_path=root/'data/derived/sparc-local-sample-v1/sample.json'
    assert hashlib.sha256(sample_path.read_bytes()).hexdigest()==provenance['sample_sha256']
    sample=json.loads(sample_path.read_text())
    names=['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff','SBeff',
           'Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog=Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',data_start=98,names=names,guess=False)
    jobs=[]
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for member in sample['membership']:
            name=member['galaxy']
            if name not in selected:
                continue
            data=np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            row=catalog[catalog['Galaxy']==name][0]
            jobs.append((name,data,[float(row[k]) for k in ('D','e_D','Inc','e_Inc')],
                         selected[name]['joint']['runs'][-1]['log_integral']))
    out=root/'data/derived/sparc-angle-crossaudit-v1'
    out.mkdir(exist_ok=False)
    workers=min(32,len(os.sched_getaffinity(0)),len(jobs))
    (out/'provenance.json').write_text(json.dumps(dict(original=provenance,workers=workers,
        selected=sorted(selected),previous_hashes={n:hashlib.sha256((previous/(n+'.json')).read_bytes()).hexdigest()
                                                 for n in selected},
        current_implementation_hashes={n:hashlib.sha256((root/'scripts'/n).read_bytes()).hexdigest()
           for n in ('sparc_angle_crossaudit.py','sparc_amplitude_quadrature.py','sparc_angle_prior_audit.py')}
        ),indent=2)+'\n')
    results=[]
    started=time.monotonic()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures={pool.submit(audit,job):job[0] for job in jobs}
        for future in as_completed(futures):
            result=future.result()
            assert result['galaxy']==futures[future]
            results.append(result)
            (out/(result['galaxy']+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
            print(json.dumps(dict(completed=len(results),galaxy=result['galaxy'],status=result['status'])),flush=True)
    assert {r['galaxy'] for r in results}==set(selected)
    summary=dict(total=len(results),counts={s:sum(r['status']==s for r in results) for s in
                                          ('pass','cross_failure','exception')},
                 elapsed_seconds=time.monotonic()-started,
                 worker_pids=sorted({r['worker_pid'] for r in results}))
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
