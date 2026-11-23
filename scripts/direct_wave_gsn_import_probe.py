"""Separate import timing from the timed-out radial batch, with reduced compilation."""
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess


def main():
    out=Path('data/derived/direct-wave-gsn-import-probe-v1')
    out.mkdir(exist_ok=False)
    setup=json.loads(Path('data/derived/direct-wave-gsn-setup-v1/report.json').read_text())
    env={**os.environ,'JULIA_DEPOT_PATH':setup['depot'],'JULIA_NUM_THREADS':'8',
         'JULIA_PKG_PRECOMPILE_AUTO':'0','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    command=['.local-tools/orca-julia-v1/julia-1.10.10/bin/julia','--startup-file=no',
             '--compiled-modules=no','--compile=min','-O0','--project=.local-tools/direct-wave-gsn-env-v1',
             'scripts/direct_wave_gsn_import_probe.jl']
    with (out/'runtime.log').open('w') as log:
        proc=subprocess.Popen(command,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            code=proc.wait(timeout=120)
            status='complete' if code==0 else 'failed'
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid,signal.SIGKILL)
            code=proc.wait()
            status='timeout_group_killed_and_reaped'
    paths=[Path(__file__),Path('scripts/direct_wave_gsn_import_probe.jl'),out/'runtime.log',
           Path('.local-tools/direct-wave-gsn-env-v1/Manifest.toml')]
    result=dict(status=status,exit_code=code,command=command,timeout_seconds=120,
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        scope='Import-only diagnostic, not a radial calculation or physical validation.')
    (out/'report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
