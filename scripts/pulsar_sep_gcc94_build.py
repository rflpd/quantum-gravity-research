#!/usr/bin/env python3
"""Build a bounded GCC 9.4 plus Boost 1.55 contrast, retaining host runtime."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import shlex
from pulsar_sep_boost155_source import HEADERS, OUT as BOOST_SOURCE
from pulsar_sep_dense_control import patch_source
from pulsar_sep_gcc94_source import TOOLCHAIN, OUT as GCC_SOURCE
from pulsar_sep_gcc94_isl import TARGET as ISL, OUT as ISL_SOURCE
import signal
import subprocess
import tarfile
import time

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT/'.tools/pulsar-nutimo-gcc94-v1'
OUT = ROOT/'data/derived/pulsar-sep-gcc94-build-v1'
TEMPO = ROOT/'.tools/pulsar-reconstruction-serial-v1/tempo2'
CORE = 'AllTheories3Bodies Delay_brut Fittriple-compute Fittriple-init Fittriple-IO Fittriple-diagnostics IO Orbital_elements Spline Utilities Diagnostics Parameters'.split()


def main():
    if WORK.exists() or OUT.exists():
        raise FileExistsError('Preserve build')
    for source_dir in (GCC_SOURCE, ISL_SOURCE):
        receipt = json.loads((source_dir/'checks.json').read_text())
        if receipt['status'] != 'VERIFIED_EXTRACTED':
            raise ValueError('Compiler dependency acquisition incomplete')
        for name, record in receipt['downloads'].items():
            if hashlib.sha256((source_dir/name).read_bytes()).hexdigest() != record['sha256']:
                raise ValueError('Compiler dependency archive changed')
    compiler = TOOLCHAIN/'usr/bin/g++-9'
    boost = json.loads((BOOST_SOURCE/'checks.json').read_text())
    if boost['status'] != 'VERIFIED':
        raise ValueError('Boost source not verified')
    for path, sha in boost['header_hashes'].items():
        if hashlib.sha256((HEADERS/path).read_bytes()).hexdigest() != sha:
            raise ValueError('Boost header changed')
    archive = ROOT/'data/raw/pulsar-sep-model-v1/nutimo.tar.bz2'
    if hashlib.sha256(archive.read_bytes()).hexdigest() != 'b6bb9ea07292763ce6fe0ad10b54189f986c5e6fe3d5b0b32ea5272d3cf32c61':
        raise ValueError('Source changed')
    receipt = json.loads((ROOT/'data/derived/pulsar-sep-build-serial-v1/checks.json').read_text())
    for path, digest in receipt['artifacts'].items():
        if hashlib.sha256((ROOT/path).read_bytes()).hexdigest() != digest:
            raise ValueError('Library/header changed')
    WORK.mkdir(parents=True)
    OUT.mkdir(parents=True)
    start = time.monotonic()
    result = dict(status='STARTED', no_data_evaluation=True, records=[],
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  source_sha256=hashlib.sha256(archive.read_bytes()).hexdigest())
    try:
        with tarfile.open(archive) as source:
            for member in source:
                if not member.name.startswith('nutimo/src/') or not member.name.endswith(('.cpp', '.h')):
                    continue
                name = member.name.removeprefix('nutimo/src/')
                if not member.isfile() or PurePosixPath(name).name != name:
                    raise ValueError('Unsafe source member')
                with (WORK/name).open('xb') as stream:
                    stream.write(source.extractfile(member).read())
        source = WORK/'AllTheories3Bodies.cpp'
        source.write_text(patch_source(source.read_text(), False))
        shutil.copyfile(ROOT/'scripts/pulsar_sep_evaluator.cpp', WORK/'evaluator.cpp')
        result['driver_sha256'] = hashlib.sha256((WORK/'evaluator.cpp').read_bytes()).hexdigest()
        commands = [[str(compiler), '-std=gnu++11', '-O2', '-I'+str(HEADERS), '-I'+str(TEMPO), '-MD', '-MF', name+'.d', '-c', name+'.cpp', '-o', name+'.o'] for name in CORE+['evaluator']]
        commands.append([str(compiler), '-o', 'evaluator']+[name+'.o' for name in CORE+['evaluator']]+[
            str(TEMPO/'.libs/libtempo2.a'), str(TEMPO/'sofa/.libs/libsofa.a'),
            '-llapack', '-lblas', '-lgfortran', '-lm', '-ldl'])
        # Batches bound compilation to eight workers; linking waits for all objects.
        batches = [commands[:8], commands[8:-1], commands[-1:]]
        env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1',
                   LD_LIBRARY_PATH=str(ISL/'usr/lib/x86_64-linux-gnu'))
        probes = [[str(compiler), '--version'], [str(compiler), '-v', '-E', '-x', 'c++', '/dev/null'],
                  ['ldd', str(TOOLCHAIN/'usr/lib/gcc/x86_64-linux-gnu/9/cc1plus')]]
        result['environment_probes'] = []
        for command in probes:
            proc = subprocess.run(command, env=env, capture_output=True, text=True, timeout=30, check=True)
            result['environment_probes'].append(dict(command=command, stdout=proc.stdout, stderr=proc.stderr))
        result['compiler_sha256'] = hashlib.sha256(compiler.read_bytes()).hexdigest()
        for batch in batches:
            active = []
            try:
                for command in batch:
                    log = OUT/f'{len(result["records"]):02d}.log'
                    record = dict(command=command, log=str(log.relative_to(ROOT)))
                    result['records'].append(record)
                    stream = log.open('xb')
                    proc = subprocess.Popen(command, cwd=WORK, env=env, stdout=stream,
                                            stderr=subprocess.STDOUT, start_new_session=True)
                    active.append((proc, stream, log, record))
                while any(p.poll() is None for p,_,_,_ in active):
                    time.sleep(1)
                    size = sum(p.stat().st_size for base in (WORK, OUT) for p in base.rglob('*') if p.is_file())
                    if size > 2*1024**3 or shutil.disk_usage(ROOT).free < 100*1024**3 or time.monotonic()-start > 1800:
                        raise RuntimeError('Build budget')
            finally:
                for proc, stream, log, record in active:
                    if proc.poll() is None:
                        os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
                    stream.close()
                    record.update(returncode=proc.returncode, log_sha256=hashlib.sha256(log.read_bytes()).hexdigest())
            if any(p.returncode for p,_,_,_ in active):
                raise RuntimeError('Compile/link failed; retained logs')
            print('Completed batch', len(batch), flush=True)
        dependencies = set()
        other_headers = set()
        for name in CORE+['evaluator']:
            data = (WORK/(name+'.d')).read_text().replace('\\\n', ' ')
            for token in shlex.split(data.split(':', 1)[1]):
                path = Path(token)
                if not path.is_absolute():
                    path = WORK/path
                path = path.resolve()
                if path.is_file() and not path.is_relative_to(WORK):
                    other_headers.add(path)
                if 'boost' in path.parts:
                    if not path.is_relative_to(HEADERS):
                        raise ValueError('Mixed Boost dependency: '+str(path))
                    dependencies.add(path)
        if not dependencies:
            raise ValueError('No Boost dependencies captured')
        result['consumed_header_hashes'] = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(other_headers)}
        proc = subprocess.run(['ldd', str(WORK/'evaluator')], env=env, capture_output=True, text=True, timeout=30, check=True)
        result['runtime_libraries'] = proc.stdout
        if 'not found' in proc.stdout:
            raise ValueError('Unresolved runtime library')
        result['boost_dependencies'] = {str(p.relative_to(HEADERS)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(dependencies)}
        result['source_files'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in WORK.iterdir() if p.suffix in ('.cpp', '.h', '.d')}
        result.update(status='BUILT', executable_sha256=hashlib.sha256((WORK/'evaluator').read_bytes()).hexdigest())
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
