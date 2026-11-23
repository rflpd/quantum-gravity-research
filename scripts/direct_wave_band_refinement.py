"""Versioned dyadic frequency refinement with a declared aggregate gate."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

import numpy as np
from scipy.integrate import simpson


def main(level):
    if level not in (2,3,4):
        raise ValueError('Supported levels 2..4')
    root = Path('data/derived')
    parents = [root/'direct-wave-matched-band-v1/report.json',root/'direct-wave-band-midpoints-v1/report.json']
    parents += [root/f'direct-wave-band-refinement-l{k}/report.json' for k in range(2,level)]
    old = []
    for p in parents:
        d = json.loads(p.read_text())
        assert d['batch_terminal'] and all(r.get('exit_code')==0 for r in d['rows'])
        for name,digest in d['hashes'].items():
            assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
        old.extend(d['rows'])
    out = root/f'direct-wave-band-refinement-l{level}'
    out.mkdir(exist_ok=False)
    denominator = 10*2**level
    indices = list(range(denominator//10+1,9*denominator//10,2))
    env = {**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    paths = [Path(__file__),*parents,Path('scripts/direct_wave_matched_band.py'),
             Path('scripts/direct_wave_frequency_extension.py')]
    hashes = {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    rows = []
    for i in indices:
        omega = i/denominator
        ap,output = out/f'angular_{i}.json',out/f'case_{i}.json'
        row = dict(omega=omega)
        try:
            angular = subprocess.run(['.tools/direct-wave/bin/python','scripts/direct_wave_frequency_extension.py',
                '--angular','--omega',str(omega)],capture_output=True,text=True,timeout=30,env=env)
            assert angular.returncode==0,angular.stderr
            json.loads(angular.stdout)
            ap.write_text(angular.stdout)
            run = subprocess.run(['.tools/pybhpt/bin/python','scripts/direct_wave_matched_band.py',
                '--omega',str(omega),'--angular',str(ap),'--output',str(output)],
                capture_output=True,text=True,timeout=60,env=env)
            row.update(exit_code=run.returncode,stderr=run.stderr)
            if run.returncode==0:
                row.update(json.loads(output.read_text()))
        except subprocess.TimeoutExpired:
            row['status']='timeout_child_killed_and_reaped'
        rows.append(row)
        (out/'report.json').write_text(json.dumps(dict(rows=rows,batch_terminal=len(rows)==len(indices),
            hashes=hashes,scope='Fixed-band refinement; no full waveform',threshold=.01),indent=2)+'\n')
        print(json.dumps({k:v for k,v in row.items() if k!='rows'}),flush=True)
    assert all(r.get('exit_code')==0 for r in rows)
    combined = sorted(old+rows,key=lambda r:r['omega'])
    for r in combined:
        for run in r['rows']:
            assert hashlib.sha256(Path(run['arrays']).read_bytes()).hexdigest()==run['arrays_sha256']
    w = np.array([r['omega'] for r in combined])
    assert np.allclose(np.diff(w),1/denominator,rtol=0,atol=1e-14)
    z = np.array([[complex(*v) for v in r['rows'][-1]['totals']] for r in combined])
    estimates = []
    for stride in (2,1):
        x,v = w[::stride],z[::stride]
        norm = np.sqrt(simpson(abs(v[:,1])**2,x=x))
        ratios = [np.sqrt(simpson(abs(v[:,j]-v[:,1])**2,x=x))/norm for j in (0,2)]
        estimates.append([float(norm),*map(float,ratios)])
    changes = abs(np.array(estimates[1])/np.array(estimates[0])-1)
    summary = dict(spacing=1/denominator,estimates=estimates,relative_changes=changes.tolist(),
                   gate_pass=bool(np.all(changes<.01)),threshold=.01,
                   verified_arrays=2*len(combined),
                   max_source_sampling=max(max(r['sampling_relative']) for r in combined),
                   scope='Empirical fixed-band norm convergence, not a rigorous error bound or waveform',hashes=hashes)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--level',type=int,required=True)
    main(p.parse_args().level)
