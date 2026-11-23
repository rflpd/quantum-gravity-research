"""Full labelled conditional baseline with durable per-galaxy outcomes."""
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import resource
import time
import traceback
import zipfile

import numpy as np
from astropy.table import Table
from scripts.sparc_amplitude_quadrature import run, axis_check


def evaluate(job):
    started = time.monotonic()
    result = dict(galaxy=job[0], points=len(job[1]), worker_pid=os.getpid(),
                  numerical_qualified=False)
    try:
        if not len(job[1]) or min(job[2]) <= 0:
            raise ValueError('Empty selected curve or invalid prior widths')
        result['joint'] = run(job)
        if result['joint']['refinement_gate']:
            result['axes'] = axis_check(job)
            result['numerical_qualified'] = result['axes']['refinement_gate']
        result['status'] = ('numerically_qualified' if result['numerical_qualified'] else
                            'axis_failure' if 'axes' in result else 'joint_failure')
    except Exception as error:
        result.update(status='exception', error=str(error), traceback=traceback.format_exc())
    result.update(elapsed_seconds=time.monotonic()-started,
                  peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    return result


def main():
    root = Path(__file__).resolve().parents[1]
    for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        if os.environ.get(variable) != '1':
            raise ValueError(variable+' must be set to 1 before interpreter startup')
    axis = json.loads((root/'data/derived/sparc-amplitude-axis-v1/results.json').read_text())
    synthetic = json.loads((root/'data/derived/sparc-synthetic-validation-v1/results.json').read_text())
    assert all(r['refinement_gate'] for r in axis['galaxies'])
    assert all(r['passed'] for r in synthetic['cases'])
    raw = root/'data/raw/sparc-source-gate-v1'
    receipts = json.loads((raw/'receipts.json').read_text())
    for r in receipts:
        assert hashlib.sha256((raw/r['name']).read_bytes()).hexdigest() == r['sha256']
    sample_path = root/'data/derived/sparc-local-sample-v1/sample.json'
    sample = json.loads(sample_path.read_text())
    names = ['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff',
             'SBeff','Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog = Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',data_start=98,names=names,guess=False)
    jobs = []
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for member in sample['membership']:
            name = member['galaxy']
            data = np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            meta = catalog[catalog['Galaxy']==name][0]
            jobs.append((name,data,[float(meta[k]) for k in ('D','e_D','Inc','e_Inc')]))
    out = root/'data/derived/sparc-full-baseline-v1'
    out.mkdir(exist_ok=False)
    workers = min(32,len(os.sched_getaffinity(0)),len(jobs))
    provenance = dict(inputs=receipts, sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),
                      workers=workers, started_utc=datetime.now(timezone.utc).isoformat(),
                      expected_galaxies=[job[0] for job in jobs],
                      scripts={name:hashlib.sha256((root/'scripts'/name).read_bytes()).hexdigest()
                               for name in ('sparc_full_baseline.py','sparc_amplitude_quadrature.py')})
    (out/'provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
    results = []
    started = time.monotonic()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(evaluate,job):job[0] for job in jobs}
        for future in as_completed(futures):
            result = future.result()
            assert result['galaxy'] == futures[future]
            (out/(result['galaxy']+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
            results.append(result)
            print(json.dumps(dict(completed=len(results),galaxy=result['galaxy'],status=result['status'])),flush=True)
    assert {r['galaxy'] for r in results} == set(provenance['expected_galaxies'])
    summary = dict(total=len(results),points=sum(r['points'] for r in results),
                   statuses={status:sum(r['status']==status for r in results) for status in
                             ('numerically_qualified','joint_failure','axis_failure','exception')},
                   elapsed_seconds=time.monotonic()-started,
                   worker_pids=sorted({r['worker_pid'] for r in results}),
                   maximum_worker_rss_kib=max(r['peak_rss_kib'] for r in results),
                   completed_utc=datetime.now(timezone.utc).isoformat())
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2),flush=True)


if __name__ == '__main__':
    main()
