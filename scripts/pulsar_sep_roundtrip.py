"""One parameter export/reload with unchanged core objects and inputs."""
import json
import os
import subprocess
from pathlib import Path
from pulsar_sep_stage import ROOT, WORK, digest
from pulsar_sep_nutimo_build import CORE, TEMPO
from pulsar_sep_boost155_source import HEADERS
from pulsar_sep_controls import compare

OUT = ROOT / 'data/derived/pulsar-sep-roundtrip-v1'
BUILD = ROOT / '.tools/pulsar-nutimo-boost155-v1'


def main():
    if OUT.exists():
        raise FileExistsError('Preserve roundtrip')
    stage = json.loads((ROOT / 'data/derived/pulsar-sep-stage-v1/checks.json').read_text())
    for path, sha in stage['hashes'].items():
        if digest(ROOT / path) != sha:
            raise ValueError('Staged input changed')
    OUT.mkdir()
    source = ROOT / 'scripts/pulsar_sep_roundtrip.cpp'
    objects = [BUILD / (n + '.o') for n in CORE]
    result = dict(status='STARTED', records=[], hashes={str(p): digest(p) for p in objects + [source]})
    env = dict(os.environ, TEMPO2=str(WORK / 'runtime'), OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    commands = [
        (['g++', '-std=gnu++11', '-O2', '-I'+str(HEADERS), '-I'+str(TEMPO), '-I'+str(BUILD), '-c', str(source), '-o', str(OUT / 'driver.o')], 60),
        (['g++', str(OUT / 'driver.o')] + list(map(str, objects)) + [str(TEMPO / '.libs/libtempo2.a'), str(TEMPO / 'sofa/.libs/libsofa.a'), '-llapack', '-lblas', '-lgfortran', '-lm', '-ldl', '-o', str(OUT / 'evaluator')], 60),
        ([str(OUT / 'evaluator'), 'model.par', 'selected.tim', str(OUT / 'before.tsv'), str(OUT / 'native-before.tsv'), str(OUT / 'export.par')], 600),
        ([str(OUT / 'evaluator'), str(OUT / 'export.par'), 'selected.tim', str(OUT / 'after.tsv'), str(OUT / 'native-after.tsv'), '-'], 600),
    ]
    try:
        for command, timeout in commands:
            with (OUT / f'{len(result["records"]):02d}.log').open('xb') as stream:
                proc = subprocess.run(command, env=env, cwd=WORK, stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
            result['records'].append(dict(command=command, returncode=proc.returncode))
            if proc.returncode:
                raise RuntimeError('Command failed')
            if len(result['records']) == 3 and digest(OUT / 'before.tsv') != digest(ROOT / 'data/derived/pulsar-sep-boost155-control-v1/residuals.tsv'):
                raise ValueError('Driver changed baseline')
        result.update(status='EVALUATED', before=compare(OUT / 'before.tsv'), after=compare(OUT / 'after.tsv'),
                      residual_bytes_equal=digest(OUT / 'before.tsv') == digest(OUT / 'after.tsv'),
                      native_parameter_bytes_equal=digest(OUT / 'native-before.tsv') == digest(OUT / 'native-after.tsv'))
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result['outputs'] = {p.name: digest(p) for p in OUT.iterdir() if p.is_file()}
        with (OUT / 'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('outputs', 'hashes', 'records')}, indent=2))


if __name__ == '__main__':
    main()
