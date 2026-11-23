#!/usr/bin/env python3
"""Bounded isolated Tempo2 library build; no data evaluation or fitting."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import signal
import subprocess
import tarfile
import time

from pulsar_sep_tempo_verify import verify
from pulsar_sep_tempo_source import ROOT, RAW, COMMIT

WORK = ROOT/'.tools/pulsar-reconstruction-serial-v1'
OUT = ROOT/'data/derived/pulsar-sep-build-serial-v1'


def main():
    if WORK.exists() or OUT.exists():
        raise FileExistsError('Preserve prior build')
    receipt = verify()
    WORK.mkdir(parents=True)
    OUT.mkdir(parents=True)
    start = time.monotonic()
    records = []
    env = dict(os.environ, TEMPO2=str(WORK/'runtime'), OMP_NUM_THREADS='1',
               OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1',
               CFLAGS='-O2 -UHAVE_OPENMP', CXXFLAGS='-O2 -UHAVE_OPENMP')
    def budget():
        size = sum(p.stat().st_size for base in (WORK, OUT) for p in base.rglob('*') if p.is_file())
        if size > 2*1024**3 or shutil.disk_usage(ROOT).free < 100*1024**3 or time.monotonic()-start > 1800:
            raise RuntimeError('Build budget exceeded')
        return size

    def run(args, cwd):
        budget()
        log = OUT/f'{len(records):02d}.log'
        record = dict(command=args, cwd=str(cwd.relative_to(ROOT)), log=str(log.relative_to(ROOT)))
        records.append(record)
        began = time.monotonic()
        with log.open('xb') as stream:
            proc = subprocess.Popen(args, cwd=cwd, env=env, stdout=stream,
                                    stderr=subprocess.STDOUT, start_new_session=True)
            try:
                while proc.poll() is None:
                    time.sleep(1)
                    budget()
            finally:
                if proc.poll() is None:
                    os.killpg(proc.pid, signal.SIGTERM)
                    try:
                        proc.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        os.killpg(proc.pid, signal.SIGKILL)
                        proc.wait()
                record.update(returncode=proc.returncode, elapsed_seconds=time.monotonic()-began,
                              log_sha256=hashlib.sha256(log.read_bytes()).hexdigest())
        print(args, record['returncode'], flush=True)
        if proc.returncode:
            raise RuntimeError('Build command failed; retain log')

    result = dict(status='STARTED', records=records, no_fit_or_data_evaluation=True,
                  precision='long double; matches supplied Nutimo installer default',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    try:
        source = WORK/'tempo2'
        source.mkdir()
        prefix = f'tempo2-{COMMIT}/'
        with tarfile.open(RAW/'source.tar.gz', 'r|gz') as archive:
            for member in archive:
                if member.isdir():
                    continue
                name = member.name.removeprefix(prefix)
                if name not in receipt['members'] or PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts:
                    raise ValueError('Unsafe member')
                if not member.isfile():
                    raise ValueError('No link extraction authorized')
                blob = archive.extractfile(member).read()
                if hashlib.sha256(blob).hexdigest() != receipt['members'][name]['archive_sha256']:
                    raise ValueError('Archive changed')
                path = source/name
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open('xb') as stream:
                    stream.write(blob)
                path.chmod(0o755 if receipt['members'][name]['mode'] == '100755' else 0o644)
        budget()
        for command in (['g++', '--version'], ['gfortran', '--version'], ['make', '--version'], ['autoconf', '--version']):
            run(command, source)
        run(['bash', 'bootstrap'], source)
        run(['./configure', '--prefix='+str(WORK/'install'), '--disable-shared', '--enable-static',
             '--disable-float128', 'ax_cv_cxx_openmp=unknown',
             'ax_cv_c_openmp=unknown'], source)
        run(['make', '-j8', '-C', 'sofa', 'libsofa.la'], source)
        run(['make', 'TKlongdouble.h', 'TKcholesky.h', 'enum_str.h'], source)
        run(['make', '-j8', 'libtempo2.la'], source)
        run(['nm', '-u', '.libs/libtempo2.a'], source)
        symbols = (OUT/f'{len(records)-1:02d}.log').read_text()
        flags = [line for line in (source/'Makefile').read_text().splitlines()
                 if line.startswith(('CFLAGS =', 'CXXFLAGS =', 'LDFLAGS ='))]
        if any('-fopenmp' in line or '-DHAVE_OPENMP' in line for line in flags):
            raise ValueError('OpenMP flags remain')
        if any('GOMP_' in line or ' U omp_' in line for line in symbols.splitlines()):
            raise ValueError('OpenMP symbol dependencies remain')
        result['serial_checks'] = dict(flags=flags, no_openmp_symbols=True)
        result['status'] = 'LIBRARIES_BUILT'
        result['artifacts'] = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                               for p in (source/'.libs/libtempo2.a', source/'sofa/.libs/libsofa.a', source/'TKlongdouble.h')}
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result['elapsed_seconds'] = time.monotonic()-start
        with (OUT/'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')


if __name__ == '__main__':
    main()
