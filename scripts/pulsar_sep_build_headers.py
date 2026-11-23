#!/usr/bin/env python3
"""Resume failed library target after explicitly generating built headers."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import time

from pulsar_sep_build_pilot import ROOT, WORK, OUT


def main():
    dest = ROOT/'data/derived/pulsar-sep-build-headers-v1'
    dest.mkdir()
    prior = json.loads((OUT/'checks.json').read_text())
    if prior['status'] != 'FAILED' or prior['records'][-1]['returncode'] != 2:
        raise ValueError('Unexpected previous build state')
    source = WORK/'tempo2'
    records = []
    start = time.monotonic()
    env = dict(os.environ, TEMPO2=str(WORK/'runtime'), OMP_NUM_THREADS='1',
               OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    result = dict(records=records, status='STARTED', no_data_evaluation=True,
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    try:
        for args in (['make', 'TKlongdouble.h', 'TKcholesky.h', 'enum_str.h'],
                     ['make', '-j8', 'libtempo2.la']):
            log = dest/f'{len(records):02d}.log'
            row = dict(command=args, log=str(log.relative_to(ROOT)))
            records.append(row)
            with log.open('xb') as stream:
                proc = subprocess.Popen(args, cwd=source, env=env, stdout=stream,
                                        stderr=subprocess.STDOUT, start_new_session=True)
                try:
                    while proc.poll() is None:
                        time.sleep(1)
                        size = sum(p.stat().st_size for base in (WORK, OUT, dest) for p in base.rglob('*') if p.is_file())
                        if size > 2*1024**3 or shutil.disk_usage(ROOT).free < 100*1024**3 or time.monotonic()-start+prior['elapsed_seconds'] > 1800:
                            raise RuntimeError('Combined build budget exceeded')
                finally:
                    if proc.poll() is None:
                        os.killpg(proc.pid, signal.SIGTERM)
                        try:
                            proc.wait(timeout=5)
                        except subprocess.TimeoutExpired:
                            os.killpg(proc.pid, signal.SIGKILL)
                            proc.wait()
                    row.update(returncode=proc.returncode, log_sha256=hashlib.sha256(log.read_bytes()).hexdigest())
            print(args, proc.returncode, flush=True)
            if proc.returncode:
                raise RuntimeError('Build failed')
        result['status'] = 'LIBRARIES_BUILT'
        result['artifacts'] = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                               for p in (source/'.libs/libtempo2.a', source/'sofa/.libs/libsofa.a', source/'TKlongdouble.h', source/'config.h')}
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result['elapsed_seconds'] = time.monotonic()-start
        with (dest/'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')


if __name__ == '__main__':
    main()
