#!/usr/bin/env python3
"""Restore the historical Boost constructor semantics in one fixed control."""
import difflib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import time
from pulsar_sep_stage import ROOT, WORK, digest
from pulsar_sep_nutimo_build import CORE, TEMPO
from pulsar_sep_controls import compare

OUT = ROOT / 'data/derived/pulsar-sep-boost-compat-v1'
SRC = ROOT / '.tools/pulsar-nutimo-v1'


def patch_source(original, alternate):
    replacements = [
        ('interv.second > tpos[tn] and tn < nt', 'tn < nt and interv.second > tpos[tn]'),
        ('interv.second > tneg[tn] and tn >= 0', 'tn >= 0 and interv.second > tneg[tn]'),
    ]
    text = original
    for old, new in replacements:
        if text.count(old) != 1:
            raise ValueError('Ambiguous bounds-order patch')
        text = text.replace(old, new)
    if alternate:
        old = 'Stepper stepper(tolint, tolint, 1. ,1., true);'
        new = 'Stepper stepper(tolint, tolint, 1., 1., value_type(0), true);'
        if text.count(old) != 2:
            raise ValueError('Unexpected stepper count')
        text = text.replace(old, new)
    return text


def main():
    if OUT.exists():
        raise FileExistsError('Preserve prior run')
    if shutil.disk_usage(ROOT).free < 101 * 1024**3:
        raise RuntimeError('Disk reserve')
    stage = json.loads((ROOT / 'data/derived/pulsar-sep-stage-v1/checks.json').read_text())
    for path, sha in stage['hashes'].items():
        if digest(ROOT / path) != sha:
            raise ValueError('Input changed')
    original_path = SRC / 'AllTheories3Bodies.cpp'
    with tarfile.open(ROOT / 'data/raw/pulsar-sep-model-v1/nutimo.tar.bz2') as archive:
        if original_path.read_bytes() != archive.extractfile('nutimo/src/AllTheories3Bodies.cpp').read():
            raise ValueError('Source changed')
    original = original_path.read_text()
    control = ROOT / 'data/derived/pulsar-sep-dense-control-v1/guarded-bs/residuals.tsv'
    if not compare(control)['residual_bytes_identical_to_baseline']:
        raise ValueError('Require completed neutral bounds-order control')
    objects = [SRC / (n + '.o') for n in CORE + ['evaluator'] if n != 'AllTheories3Bodies']
    libraries = [TEMPO / '.libs/libtempo2.a', TEMPO / 'sofa/.libs/libsofa.a']
    OUT.mkdir()
    result = dict(status='STARTED', cases={}, input_hashes=stage['hashes'],
                  hashes={str(p.relative_to(ROOT)): digest(p) for p in
                          objects + libraries + [original_path, Path(__file__)]})
    env = dict(os.environ, TEMPO2=str(WORK / 'runtime'), OMP_NUM_THREADS='1',
               OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    start = time.monotonic()
    try:
        for name, alternate in [('legacy-semantics', True)]:
            case = OUT / name
            case.mkdir()
            source = case / 'AllTheories3Bodies.cpp'
            patched = patch_source(original, alternate)
            source.write_text(patched)
            (case / 'source.patch').write_text(''.join(difflib.unified_diff(
                original.splitlines(True), patched.splitlines(True),
                fromfile='original/AllTheories3Bodies.cpp', tofile=name + '/AllTheories3Bodies.cpp')))
            record = dict(records=[])
            result['cases'][name] = record
            commands = [
                (['g++', '-std=gnu++11', '-O2', '-I'+str(TEMPO), '-I'+str(SRC),
                  '-c', str(source), '-o', str(case / 'compute.o')], 90, 'compile.log'),
                (['g++', str(case / 'compute.o')] + list(map(str, objects + libraries)) +
                 ['-llapack', '-lblas', '-lgfortran', '-lm', '-ldl', '-o', str(case / 'evaluator')], 60, 'link.log'),
                ([str(case / 'evaluator'), 'model.par', 'selected.tim', str(case / 'residuals.tsv')], 600, 'run.log'),
            ]
            for command, timeout, logname in commands:
                then = time.monotonic()
                with (case / logname).open('xb') as stream:
                    proc = subprocess.run(command, cwd=WORK, env=env, stdout=stream,
                                          stderr=subprocess.STDOUT, timeout=timeout)
                record['records'].append(dict(command=command, returncode=proc.returncode,
                                              elapsed_seconds=time.monotonic()-then))
                if proc.returncode:
                    raise RuntimeError('Command failed: ' + logname)
                if sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file()) > 128 * 1024**2:
                    raise RuntimeError('Output budget')
            record['comparison'] = compare(case / 'residuals.tsv')
            if not alternate and not record['comparison']['residual_bytes_identical_to_baseline']:
                raise ValueError('Bounds-order control changed baseline; stop contrast')
        result['status'] = 'COMPLETED'
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result.update(elapsed_seconds=time.monotonic()-start,
                      outputs={str(p.relative_to(OUT)): digest(p) for p in OUT.rglob('*') if p.is_file()})
        with (OUT / 'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(json.dumps({n: r['comparison'] for n, r in result['cases'].items()}, indent=2))


if __name__ == '__main__':
    main()
