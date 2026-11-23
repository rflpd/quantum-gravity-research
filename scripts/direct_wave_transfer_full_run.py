"""Four bounded direct-Teukolsky controls; no automatic legacy fallback."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import signal
import numpy as np
import subprocess


def main():
    parent = Path('data/derived/direct-wave-conversion-precision-v1/report.json')
    previous = json.loads(parent.read_text())
    assert previous['status']=='complete' and previous['diagnostic_integrity_pass']
    for name,digest in previous['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    pinned = Path('data/raw/direct-wave-gsn-runtime-v1/receipts.json')
    for row in json.loads(pinned.read_text())['rows']:
        assert hashlib.sha256(Path(row['path']).read_bytes()).hexdigest()==row['sha256']
    setup_path = Path('data/derived/direct-wave-gsn-setup-v1/report.json')
    setup = json.loads(setup_path.read_text())
    grid_input = Path('data/derived/direct-wave-consistent-dense-track-v1/report.json')
    smoke = Path('data/derived/direct-wave-frequency-transfer-comparison-v1/report.json')
    for report_path in (grid_input,smoke):
        checked = json.loads(report_path.read_text())
        assert checked['gate_pass']
        for path,digest in checked['hashes'].items():
            assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
    out = Path('data/derived/direct-wave-transfer-full-radial-v1')
    out.mkdir(exist_ok=False)
    node_paths,lines,segments = [],[],[]
    offset = 0
    for segment,mode,key in [('startup','radius','radii'),('exterior','radius','radii'),
                             ('nearhorizon','gap','gaps'),('tail','gap','gaps')]:
        path = grid_input.parent/f'{segment}.npz'
        node_paths.append(path)
        values = np.load(path)[key].astype(float)
        lines.extend(f'{mode} {value:.17g}\n' for value in values)
        segments.append(dict(name=segment,mode=mode,start=offset,stop=offset+len(values)))
        offset += len(values)
    assert offset==5424
    (out/'nodes.txt').write_text(''.join(lines))
    (out/'segments.json').write_text(json.dumps(segments,indent=2)+'\n')
    script = Path('scripts/direct_wave_transfer_full_radial.jl')
    env = {**os.environ,'JULIA_DEPOT_PATH':setup['depot'],'JULIA_NUM_THREADS':'1',
           'JULIA_PKG_PRECOMPILE_AUTO':'0','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}

    def run(case):
        omega,n = case
        folder = out/f'{omega}_{n}'
        folder.mkdir()
        command = ['.local-tools/orca-julia-v1/julia-1.10.10/bin/julia','--startup-file=no',
                   '--compile=min','--project=.local-tools/direct-wave-gsn-env-v1',str(script),
                   str(folder),str(omega),str(n),str(out/'nodes.txt')]
        with (folder/'runtime.log').open('w') as log:
            proc = subprocess.Popen(command,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
            try:
                code = proc.wait(timeout=180)
                status = 'complete' if code==0 else 'failed'
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid,signal.SIGKILL)
                code = proc.wait()
                status = 'timeout_group_killed_and_reaped'
        record = dict(omega=omega,N=n,status=status,exit_code=code,command=command)
        print(json.dumps(record),flush=True)
        return record

    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(run,[(w,n) for w in (.2,.7) for n in (64,80)]))
    paths = node_paths+[out/'segments.json',out/'nodes.txt',Path(__file__),script,parent,pinned,setup_path,grid_input,smoke,
             Path('data/derived/direct-wave-isem-smoke-v1/report.json'),
             Path('.local-tools/direct-wave-gsn-env-v1/Manifest.toml')]
    paths.extend(out.rglob('runtime.log'))
    paths.extend(out.rglob('radial.toml'))
    report = dict(status='complete' if all(r['status']=='complete' for r in rows) else 'incomplete',
                  rows=rows,workers=4,timeout_seconds_per_job=180,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Pinned low-level explicit-control ISEM fresh5424-node full corrected source domain at tol1e-14,N64/80; public selector incompatible; comparison required before accepting any numerical result.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(status=report['status'])),flush=True)


if __name__=='__main__':
    main()





