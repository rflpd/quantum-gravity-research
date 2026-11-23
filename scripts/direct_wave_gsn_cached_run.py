"""Separate bounded cached import and radial stages, with immutable results."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess


def main(stage):
    setup=json.loads(Path('data/derived/direct-wave-gsn-setup-v1/report.json').read_text())
    pre=json.loads(Path('data/derived/direct-wave-gsn-precompile-v1/report.json').read_text())
    assert pre['status']=='complete' and pre['manifest_unchanged']
    for path,value in pre['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==value
    if stage=='radial':
        imported=json.loads(Path('data/derived/direct-wave-gsn-cached-import-v1/report.json').read_text())
        assert imported['status']=='complete'
    out=Path(f'data/derived/direct-wave-gsn-cached-{stage}-v1')
    out.mkdir(exist_ok=False)
    script=Path('scripts/direct_wave_gsn_import_probe.jl' if stage=='import' else 'scripts/direct_wave_gsn_radial_cached.jl')
    timeout=60 if stage=='import' else 180
    env={**os.environ,'JULIA_DEPOT_PATH':setup['depot'],'JULIA_NUM_THREADS':'8',
         'JULIA_NUM_PRECOMPILE_TASKS':'16','JULIA_PKG_PRECOMPILE_AUTO':'0',
         'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    command=['.local-tools/orca-julia-v1/julia-1.10.10/bin/julia','--startup-file=no',
             '--project=.local-tools/direct-wave-gsn-env-v1',str(script)]
    if stage=='radial':
        command.append(str(out))
    with (out/'runtime.log').open('w') as log:
        proc=subprocess.Popen(command,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            code=proc.wait(timeout=timeout)
            status='complete' if code==0 else 'failed'
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid,signal.SIGKILL)
            code=proc.wait()
            status='timeout_group_killed_and_reaped'
    paths=[Path(__file__),script,out/'runtime.log',Path('.local-tools/direct-wave-gsn-env-v1/Manifest.toml')]
    if (out/'radial.toml').exists():
        paths.append(out/'radial.toml')
    report=dict(stage=stage,status=status,exit_code=code,command=command,timeout_seconds=timeout,
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        scope='Process status only; per-case status and independent comparison still required.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('stage',choices=('import','radial'))
    main(parser.parse_args().stage)
