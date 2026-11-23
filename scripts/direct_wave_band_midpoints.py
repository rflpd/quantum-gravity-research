"""Add midpoint source frequencies without overwriting the existing grid."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

import numpy as np
from scipy.integrate import simpson


def main():
    out = Path('data/derived/direct-wave-band-midpoints-v1')
    out.mkdir(exist_ok=False)
    parent = Path('data/derived/direct-wave-matched-band-v1/report.json')
    old = json.loads(parent.read_text())
    assert old['batch_terminal'] and all(r.get('exit_code')==0 for r in old['rows'])
    env = {**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1'}
    rows = []
    paths = [Path(__file__),parent,Path('scripts/direct_wave_matched_band.py'),
             Path('scripts/direct_wave_frequency_extension.py')]
    hashes = {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    for i in range(3,18,2):
        omega = i/20
        angular_path,output = out/f'angular_{i}.json',out/f'case_{i}.json'
        row = dict(omega=omega)
        try:
            angular = subprocess.run(['.tools/direct-wave/bin/python','scripts/direct_wave_frequency_extension.py',
                '--angular','--omega',str(omega)],capture_output=True,text=True,timeout=30,env=env)
            assert angular.returncode==0,angular.stderr
            json.loads(angular.stdout)
            angular_path.write_text(angular.stdout)
            run = subprocess.run(['.tools/pybhpt/bin/python','scripts/direct_wave_matched_band.py',
                '--omega',str(omega),'--angular',str(angular_path),'--output',str(output)],
                capture_output=True,text=True,timeout=60,env=env)
            row.update(exit_code=run.returncode,stderr=run.stderr)
            if run.returncode==0:
                row.update(json.loads(output.read_text()))
        except subprocess.TimeoutExpired:
            row['status']='timeout_child_killed_and_reaped'
        rows.append(row)
        (out/'report.json').write_text(json.dumps(dict(rows=rows,batch_terminal=len(rows)==8,
            hashes=hashes,scope='Midpoints for fixed positive band, not a waveform'),indent=2)+'\n')
        print(json.dumps({k:v for k,v in row.items() if k!='rows'}),flush=True)
    assert all(r.get('exit_code')==0 for r in rows)
    allrows = sorted(old['rows']+rows,key=lambda r:r['omega'])
    for row in allrows:
        for run in row['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    for path,digest in {**old['hashes'],**hashes}.items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
    omega = np.array([r['omega'] for r in allrows])
    z = np.array([[complex(*v) for v in r['rows'][-1]['totals']] for r in allrows])
    estimates = []
    for stride in (4,2,1):
        w,v = omega[::stride],z[::stride]
        norm = np.sqrt(simpson(abs(v[:,1])**2,x=w))
        ratios = [float(np.sqrt(simpson(abs(v[:,j]-v[:,1])**2,x=w))/norm) for j in (0,2)]
        estimates.append(dict(step=.05*stride,baseline_band_norm=float(norm),difference_ratios=ratios))
    summary = dict(estimates=estimates,max_source_sampling=max(max(r['sampling_relative']) for r in allrows),
                   omega=omega.tolist(),scope='Raw coefficient norm, not energy or full waveform',
                   verified_arrays=2*len(allrows),hashes=hashes)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    main()
