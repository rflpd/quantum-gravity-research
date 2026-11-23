#!/usr/bin/env python3
"""One fixed-parameter reconstruction attempt; no fitting or acceptance claim."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import time

from pulsar_sep_stage import ROOT, WORK, digest

OUT = ROOT/'data/derived/pulsar-sep-boost155-control-v1'


def main():
    if OUT.exists():
        raise FileExistsError('Preserve baseline attempt')
    stage = json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())
    for path, sha in stage['hashes'].items():
        if digest(ROOT/path) != sha:
            raise ValueError('Staged input changed')
    exe = ROOT/'.tools/pulsar-nutimo-boost155-v1/evaluator'
    build = json.loads((ROOT/'data/derived/pulsar-sep-boost155-build-v1/checks.json').read_text())
    if build['status'] != 'BUILT' or digest(exe) != build['executable_sha256']:
        raise ValueError('Executable changed')
    if shutil.disk_usage(ROOT).free < 101*1024**3:
        raise RuntimeError('Disk reserve')
    OUT.mkdir(parents=True)
    result = dict(status='STARTED', fitting=False, acceptance_established=False,
                  executable_sha256=digest(exe), script_sha256=digest(Path(__file__)),
                  command=[str(exe), 'model.par', 'selected.tim', str(OUT/'residuals.tsv')])
    start = time.monotonic()
    env = dict(os.environ, TEMPO2=str(WORK/'runtime'), OMP_NUM_THREADS='1',
               OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    try:
        with (OUT/'run.log').open('xb') as stream:
            proc = subprocess.Popen(result['command'], cwd=WORK, env=env,
                                    stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
            try:
                while proc.poll() is None:
                    time.sleep(1)
                    size = sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file())
                    if size>1024**3 or shutil.disk_usage(ROOT).free<100*1024**3 or time.monotonic()-start>600:
                        raise RuntimeError('Evaluation budget exceeded')
            finally:
                if proc.poll() is None:
                    os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
                result['returncode'] = proc.returncode
        result['status'] = 'EVALUATED_UNVALIDATED' if proc.returncode == 0 else 'FAILED'
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result.update(elapsed_seconds=time.monotonic()-start,
                      outputs={p.name:digest(p) for p in OUT.iterdir() if p.is_file()})
        with (OUT/'checks.json').open('x') as stream:
            json.dump(result,stream,indent=2)
            stream.write('\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
