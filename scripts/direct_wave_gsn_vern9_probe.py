"""Bounded staged explicit-integrator probe for one radial mode."""
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess


def main():
    setup=json.loads(Path('data/derived/direct-wave-gsn-setup-v1/report.json').read_text())
    pre=json.loads(Path('data/derived/direct-wave-gsn-precompile-v1/report.json').read_text())
    assert pre['status']=='complete'
    for path,value in pre['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==value
    raw=json.loads(Path('data/raw/direct-wave-gsn-runtime-v1/receipts.json').read_text())
    for row in raw['rows']:
        assert hashlib.sha256(Path(row['path']).read_bytes()).hexdigest()==row['sha256']
    out=Path('data/derived/direct-wave-gsn-vern9-probe-v1')
    out.mkdir(exist_ok=False)
    env={**os.environ,'JULIA_DEPOT_PATH':setup['depot'],'JULIA_NUM_THREADS':'8',
         'JULIA_PKG_PRECOMPILE_AUTO':'0','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    command=['.local-tools/orca-julia-v1/julia-1.10.10/bin/julia','--startup-file=no',
             '--project=.local-tools/direct-wave-gsn-env-v1','scripts/direct_wave_gsn_vern9_probe.jl',str(out)]
    with (out/'runtime.log').open('w') as log:
        proc=subprocess.Popen(command,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            code=proc.wait(timeout=180)
            status='complete' if code==0 else 'failed'
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid,signal.SIGKILL)
            code=proc.wait()
            status='timeout_group_killed_and_reaped'
    paths=[Path(__file__),Path('scripts/direct_wave_gsn_vern9_probe.jl'),out/'runtime.log',
           Path('.local-tools/direct-wave-gsn-env-v1/Manifest.toml')]
    if (out/'radial.toml').exists():
        paths.append(out/'radial.toml')
    report=dict(status=status,exit_code=code,command=command,timeout_seconds=180,
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        scope='Positive-frequency IN probe only. Process status is not independent accuracy validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__=='__main__':
    main()
