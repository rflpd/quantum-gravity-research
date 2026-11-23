"""Bounded isolated Julia setup, retaining all outcomes and reaping on timeout."""
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess


def main():
    raw=Path('data/raw/direct-wave-gsn-runtime-v1')
    receipt=json.loads((raw/'receipts.json').read_text())
    assert receipt['acquisition_complete']
    for row in receipt['rows']:
        assert hashlib.sha256(Path(row['path']).read_bytes()).hexdigest()==row['sha256']
    out=Path('data/derived/direct-wave-gsn-setup-v1')
    out.mkdir(exist_ok=False)
    env={**os.environ,'JULIA_DEPOT_PATH':str(Path('.local-tools/direct-wave-gsn-depot-v1').resolve())+':'+str(Path('.local-tools/orca-depot-v1').resolve()),
         'JULIA_NUM_THREADS':'8','JULIA_NUM_PRECOMPILE_TASKS':'8','JULIA_PKG_PRECOMPILE_AUTO':'0',
         'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    command=['.local-tools/orca-julia-v1/julia-1.10.10/bin/julia','--startup-file=no','scripts/direct_wave_gsn_environment.jl']
    with (out/'setup.log').open('w') as log:
        proc=subprocess.Popen(command,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            code=proc.wait(timeout=240)
            status='complete' if code==0 else 'failed'
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid,signal.SIGKILL)
            code=proc.wait()
            status='timeout_group_killed_and_reaped'
    paths=[Path(__file__),Path('scripts/direct_wave_gsn_environment.jl'),raw/'receipts.json',out/'setup.log']
    for name in ('Project.toml','Manifest.toml'):
        source=Path('.local-tools/direct-wave-gsn-env-v1')/name
        if source.exists():
            (out/name).write_bytes(source.read_bytes())
            paths.append(out/name)
    report=dict(status=status,exit_code=code,command=command,timeout_seconds=240,
        depot=env['JULIA_DEPOT_PATH'],
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        scope='Dependency setup only, no independent radial solution executed.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__=='__main__':
    main()
