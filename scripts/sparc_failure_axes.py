"""Diagnose frozen failed integrals without changing their original status."""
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
from scripts.sparc_amplitude_quadrature import axis_check


def main():
    root = Path(__file__).resolve().parents[1]
    for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(name) == '1'
    previous = root/'data/derived/sparc-full-baseline-v1'
    provenance = json.loads((previous/'provenance.json').read_text())
    records = [json.loads((previous/(name+'.json')).read_text()) for name in provenance['expected_galaxies']]
    failed = {r['galaxy'] for r in records if r['status']=='joint_failure'}
    raw = root/'data/raw/sparc-source-gate-v1'
    for record in provenance['inputs']:
        assert hashlib.sha256((raw/record['name']).read_bytes()).hexdigest() == record['sha256']
    sample_path = root/'data/derived/sparc-local-sample-v1/sample.json'
    assert hashlib.sha256(sample_path.read_bytes()).hexdigest() == provenance['sample_sha256']
    sample = json.loads(sample_path.read_text())
    names = ['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff',
             'SBeff','Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog = Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',data_start=98,names=names,guess=False)
    jobs = []
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for member in sample['membership']:
            name = member['galaxy']
            if name not in failed:
                continue
            data = np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            meta = catalog[catalog['Galaxy']==name][0]
            jobs.append((name,data,[float(meta[k]) for k in ('D','e_D','Inc','e_Inc')]))
    out = root/'data/derived/sparc-failure-axes-v1'
    out.mkdir(exist_ok=False)
    workers = min(32,len(os.sched_getaffinity(0)),len(jobs))
    (out/'provenance.json').write_text(json.dumps(dict(
        original=provenance, selected=sorted(failed), workers=workers,
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        original_result_hashes={name:hashlib.sha256((previous/(name+'.json')).read_bytes()).hexdigest()
                                for name in sorted(failed)}),indent=2)+'\n')
    started = time.monotonic()
    results = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(axis_check,job):job[0] for job in jobs}
        for future in as_completed(futures):
            name = futures[future]
            try:
                result = future.result()
                result['dominant_axis'] = result['axis_names'][int(np.argmax(result['axis_changes']))]
            except Exception as error:
                result = dict(galaxy=name,error=repr(error),refinement_gate=False)
            result['original_status_unchanged'] = 'joint_failure'
            (out/(name+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
            results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k != 'runs'}),flush=True)
    assert {r['galaxy'] for r in results} == failed
    summary = dict(total=len(results),axis_stable=sum(r['refinement_gate'] for r in results),
                   elapsed_seconds=time.monotonic()-started,
                   exceptions=sum('error' in r for r in results),
                   interpretation='Diagnostic only; original joint failures not reclassified')
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__ == '__main__':
    main()
