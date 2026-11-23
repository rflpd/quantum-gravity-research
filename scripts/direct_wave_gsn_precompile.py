"""Bounded parallel cache preparation for the pinned independent radial solver."""
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess


def main():
    out=Path('data/derived/direct-wave-gsn-precompile-v1')
    out.mkdir(exist_ok=False)
    setup=json.loads(Path('data/derived/direct-wave-gsn-setup-v1/report.json').read_text())
    manifest=Path('.local-tools/direct-wave-gsn-env-v1/Manifest.toml')
    expected=hashlib.sha256(Path('data/derived/direct-wave-gsn-setup-v1/Manifest.toml').read_bytes()).hexdigest()
    assert hashlib.sha256(manifest.read_bytes()).hexdigest()==expected
    cache=Path('.local-tools/direct-wave-gsn-depot-v1/compiled')
    before=sorted(str(p) for p in cache.rglob('*.ji'))
    env={**os.environ,'JULIA_DEPOT_PATH':setup['depot'],'JULIA_NUM_THREADS':'1',
         'JULIA_NUM_PRECOMPILE_TASKS':'16','JULIA_PKG_PRECOMPILE_AUTO':'0',
         'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    command=['.local-tools/orca-julia-v1/julia-1.10.10/bin/julia','--startup-file=no',
             '--project=.local-tools/direct-wave-gsn-env-v1','scripts/direct_wave_gsn_precompile.jl']
    with (out/'runtime.log').open('w') as log:
        proc=subprocess.Popen(command,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            code=proc.wait(timeout=360)
            status='complete' if code==0 else 'failed'
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid,signal.SIGKILL)
            code=proc.wait()
            status='timeout_group_killed_and_reaped'
    after=sorted(str(p) for p in cache.rglob('*.ji'))
    paths=[Path(__file__),Path('scripts/direct_wave_gsn_precompile.jl'),out/'runtime.log',manifest]
    report=dict(status=status,exit_code=code,command=command,timeout_seconds=360,
        workers=16,cache_files_before=before,cache_files_after=after,
        new_cache_files=len(set(after)-set(before)),
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        manifest_unchanged=hashlib.sha256(manifest.read_bytes()).hexdigest()==expected,
        scope='Compilation infrastructure only; cache files are not physical validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if not k.startswith('cache_files')}),flush=True)


if __name__=='__main__':
    main()
