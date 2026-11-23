"""Zero control followed by the same two SEP perturbations with fixed turns."""
import csv
import json
import os
import subprocess
import numpy as np
from pulsar_sep_stage import ROOT, WORK, digest
from pulsar_sep_nutimo_build import CORE, TEMPO
from pulsar_sep_boost155_source import HEADERS
from pulsar_sep_response import change_sep, summarize

OUT = ROOT / 'data/derived/pulsar-sep-fixed-response-v1'
BUILD = ROOT / '.tools/pulsar-nutimo-boost155-v1'
BASE = ROOT / 'data/derived/pulsar-sep-boost155-control-v1/residuals.tsv'


def analyze():
    arrays = [np.genfromtxt(OUT / case / 'residuals.tsv', names=True) for case in ('plus', 'minus', 'zero')]
    baseline = np.genfromtxt(BASE, names=True)
    for a in arrays:
        if a.shape != baseline.shape or not np.all(np.isfinite(a['residual_us'])):
            raise ValueError('Invalid residuals')
        for key in baseline.dtype.names:
            if key != 'residual_us' and not np.array_equal(a[key], baseline[key]):
                raise ValueError('Identity/phase/error/BAT changed: ' + key)
    with np.load(ROOT / 'data/derived/pulsar-sep-residual-v1/PL3GR-max-bestfit.npz', allow_pickle=False) as data:
        result = summarize(*(a['residual_us'] for a in arrays), data['res'], baseline['error_us'])
    result['zero_matches_frozen_bytes'] = digest(OUT / 'zero/residuals.tsv') == digest(BASE)
    return result


def main():
    if OUT.exists():
        raise FileExistsError('Preserve control')
    for name, sha in json.loads((ROOT / 'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT / name) != sha:
            raise ValueError('Input changed')
    OUT.mkdir()
    with BASE.open() as stream:
        rows = list(csv.DictReader(stream, delimiter='\t'))
    if len(rows) != 12474 or any(int(row['index']) != i for i, row in enumerate(rows)):
        raise ValueError('Baseline row identity')
    (OUT / 'turns.txt').write_text(''.join(str(int(row['turn']))+'\n' for row in rows))
    (OUT / 'protocol.json').write_text(json.dumps(dict(step=1e-6, cases=['zero', 'plus', 'minus'],
        baseline_sha256=digest(BASE), turns_sha256=digest(OUT / 'turns.txt'),
        fitting=False, zero_required_identical=True), indent=2)+'\n')
    objects = [BUILD / (n+'.o') for n in CORE]
    source = ROOT / 'scripts/pulsar_sep_fixed_turns.cpp'
    result = dict(status='STARTED', records=[], hashes={str(p): digest(p) for p in objects+[source]})
    env = dict(os.environ, TEMPO2=str(WORK / 'runtime'), OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')

    def run(command, log, timeout):
        with log.open('xb') as stream:
            proc = subprocess.run(command, cwd=WORK, env=env, stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
        result['records'].append(dict(command=command, returncode=proc.returncode))
        if proc.returncode:
            raise RuntimeError('Failed command')

    try:
        run(['g++', '-std=gnu++11', '-O2', '-I'+str(HEADERS), '-I'+str(TEMPO), '-I'+str(BUILD), '-c', str(source), '-o', str(OUT / 'driver.o')], OUT / 'compile.log', 60)
        run(['g++', str(OUT / 'driver.o')] + list(map(str, objects)) + [str(TEMPO / '.libs/libtempo2.a'), str(TEMPO / 'sofa/.libs/libsofa.a'), '-llapack', '-lblas', '-lgfortran', '-lm', '-ldl', '-o', str(OUT / 'evaluator')], OUT / 'link.log', 60)
        for case, value in [('zero', None), ('plus', '1e-6'), ('minus', '-1e-6')]:
            directory = OUT / case
            directory.mkdir()
            text = (WORK / 'model.par').read_text()
            if value:
                text = change_sep(text, value)
                if text != (ROOT / 'data/derived/pulsar-sep-response-v1' / case / 'model.par').read_text():
                    raise ValueError('Perturbation differs from original attempt')
            (directory / 'model.par').write_text(text)
            run([str(OUT / 'evaluator'), str(directory / 'model.par'), 'selected.tim', str(directory / 'residuals.tsv'), str(OUT / 'turns.txt')], directory / 'run.log', 600)
            if case == 'zero' and digest(directory / 'residuals.tsv') != digest(BASE):
                raise ValueError('Fixed-turn zero control changed baseline')
        result.update(status='EVALUATED', diagnostic=analyze())
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result['outputs'] = {str(p.relative_to(OUT)): digest(p) for p in OUT.rglob('*') if p.is_file()}
        with (OUT / 'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(json.dumps(result['diagnostic'], indent=2))


if __name__ == '__main__':
    main()
