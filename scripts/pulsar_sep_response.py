"""Fixed two-sided SEP response diagnostic, never a fit or new constraint."""
import json
import os
import shlex
import subprocess
from pathlib import Path
import numpy as np
from pulsar_sep_stage import ROOT, WORK, digest
from pulsar_sep_controls import compare

OUT = ROOT / 'data/derived/pulsar-sep-response-v1'
EXE = ROOT / '.tools/pulsar-nutimo-boost155-v1/evaluator'
H = 1e-6


def change_sep(text, value):
    lines = text.splitlines(keepends=True)
    matches = [i for i, line in enumerate(lines) if shlex.split(line, comments=True)[:1] == ['SEP_D']]
    if len(matches) != 1:
        raise ValueError('Ambiguous SEP entry')
    i = matches[0]
    fields = shlex.split(lines[i], comments=True)
    if len(fields) != 4 or float(fields[1]) != 0 or fields[3] != '0':
        raise ValueError('Expected fixed GR baseline')
    fields[1] = value
    lines[i] = ' '.join(fields) + '\n'
    return ''.join(lines)


def summarize(plus, minus, zero, reference, errors):
    odd = (plus-minus)/2
    even = (plus+minus)/2-zero
    mismatch = zero-reference
    norm = lambda x: float(np.linalg.norm(x/errors))
    if norm(odd) == 0:
        raise ValueError('No response')
    return dict(step=H, odd_response_norm=norm(odd), even_response_norm=norm(even),
                even_to_odd_norm_ratio=norm(even)/norm(odd),
                mismatch_norm=norm(mismatch), mismatch_to_odd_norm_ratio=norm(mismatch)/norm(odd),
                max_odd_response_ns=float(np.max(np.abs(odd))*1000),
                max_even_response_ns=float(np.max(np.abs(even))*1000),
                max_reference_mismatch_ns=float(np.max(np.abs(mismatch))*1000),
                nuisance_parameters_fixed=True, uncertainty_or_detection_claim=False,
                linearity_globally_certified=False, historical_reproduction_pass=False)


def analyze():
    paths = [OUT / 'plus/residuals.tsv', OUT / 'minus/residuals.tsv',
             ROOT / 'data/derived/pulsar-sep-boost155-control-v1/residuals.tsv']
    arrays = [np.genfromtxt(path, names=True) for path in paths]
    for array in arrays:
        if len(array) != 12474 or not np.all(np.isfinite(array['residual_us'])):
            raise ValueError('Invalid rows')
        for key in ('index', 'sat_mjd', 'frequency_MHz', 'turn', 'error_us', 'bat_minus_reference_days'):
            if not np.array_equal(array[key], arrays[2][key]):
                raise ValueError('Identity/phase/error/BAT changed: ' + key)
    with np.load(ROOT / 'data/derived/pulsar-sep-residual-v1/PL3GR-max-bestfit.npz', allow_pickle=False) as saved:
        return summarize(*(a['residual_us'] for a in arrays), saved['res'], arrays[2]['error_us'])


def main():
    if OUT.exists():
        raise FileExistsError('Preserve fixed diagnostic')
    for name, sha in json.loads((ROOT / 'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT / name) != sha:
            raise ValueError('Staged input changed')
    build = json.loads((ROOT / 'data/derived/pulsar-sep-boost155-build-v1/checks.json').read_text())
    if digest(EXE) != build['executable_sha256']:
        raise ValueError('Executable changed')
    OUT.mkdir()
    protocol = dict(step=H, reason='Existing parameter-file scale; fixed before evaluation',
                    cases={'plus': '1e-6', 'minus': '-1e-6'}, fitting=False,
                    executable_sha256=digest(EXE), input_parameter_sha256=digest(WORK / 'model.par'))
    with (OUT / 'protocol.json').open('x') as stream:
        json.dump(protocol, stream, indent=2)
        stream.write('\n')
    result = dict(status='STARTED', records=[])
    env = dict(os.environ, TEMPO2=str(WORK / 'runtime'), OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    try:
        for name, value in protocol['cases'].items():
            case = OUT / name
            case.mkdir()
            (case / 'model.par').write_text(change_sep((WORK / 'model.par').read_text(), value))
            command = [str(EXE), str(case / 'model.par'), 'selected.tim', str(case / 'residuals.tsv')]
            with (case / 'run.log').open('xb') as stream:
                proc = subprocess.run(command, cwd=WORK, env=env, stdout=stream, stderr=subprocess.STDOUT, timeout=600)
            result['records'].append(dict(command=command, returncode=proc.returncode))
            if proc.returncode:
                raise RuntimeError('Evaluation failed')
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
