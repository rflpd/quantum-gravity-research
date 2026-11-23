"""Relink retained GCC9.4 objects with an explicit host Fortran library."""
import json
import os
import shlex
import subprocess
from pathlib import Path
from pulsar_sep_stage import ROOT, WORK as STAGE, digest
from pulsar_sep_gcc94_build import WORK, OUT as BUILD, HEADERS, TOOLCHAIN, ISL, CORE
from pulsar_sep_controls import compare

OUT = ROOT / 'data/derived/pulsar-sep-gcc94-control-v1'


def main():
    if OUT.exists():
        raise FileExistsError('Preserve control')
    failed = json.loads((BUILD / 'checks.json').read_text())
    if len(failed['records']) != 14 or any(r['returncode'] for r in failed['records'][:13]):
        raise ValueError('Compilation not complete')
    if failed['records'][13]['returncode'] == 0:
        raise ValueError('Expected retained link failure')
    stage = json.loads((ROOT / 'data/derived/pulsar-sep-stage-v1/checks.json').read_text())
    for name, sha in stage['hashes'].items():
        if digest(ROOT / name) != sha:
            raise ValueError('Stage changed')
    dependencies = set()
    for name in CORE + ['evaluator']:
        for token in shlex.split((WORK / (name+'.d')).read_text().replace('\\\n', ' ').split(':', 1)[1]):
            path = Path(token)
            path = (WORK / path).resolve() if not path.is_absolute() else path.resolve()
            if 'boost' in path.parts and not path.is_relative_to(HEADERS):
                raise ValueError('Mixed Boost headers')
            if '/include/c++/' in str(path) and not path.is_relative_to(TOOLCHAIN):
                raise ValueError('Mixed C++ headers')
            dependencies.add(path)
    for path in (ROOT / '.tools/pulsar-nutimo-boost155-v1').iterdir():
        if path.suffix in ('.h', '.cpp') and path.read_bytes() != (WORK / path.name).read_bytes():
            raise ValueError('Core source changed')
    lib = Path(subprocess.check_output(['g++', '-print-file-name=libgfortran.so'], text=True).strip()).resolve()
    if not lib.is_file():
        raise ValueError('Host Fortran runtime missing')
    OUT.mkdir()
    command = [str(lib) if arg == '-lgfortran' else arg for arg in failed['records'][13]['command']]
    command[command.index('-o') + 1] = str(OUT / 'evaluator')
    env = dict(os.environ, LD_LIBRARY_PATH=str(ISL / 'usr/lib/x86_64-linux-gnu'),
               TEMPO2=str(STAGE / 'runtime'), OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    result = dict(status='STARTED', link_command=command, full_historical_environment=False,
                  explicit_fortran_library=str(lib), fortran_sha256=digest(lib),
                  object_hashes={n: digest(WORK / (n+'.o')) for n in CORE + ['evaluator']},
                  dependency_hashes={str(p): digest(p) for p in sorted(dependencies)}, records=[])
    try:
        commands = [(command, WORK, 'link.log', 60),
                    (['ldd', str(OUT / 'evaluator')], WORK, 'runtime.log', 30),
                    ([str(OUT / 'evaluator'), 'model.par', 'selected.tim', str(OUT / 'residuals.tsv')], STAGE, 'run.log', 600)]
        for args, cwd, logname, timeout in commands:
            with (OUT / logname).open('xb') as stream:
                proc = subprocess.run(args, cwd=cwd, env=env, stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
            result['records'].append(dict(command=args, returncode=proc.returncode))
            if proc.returncode or (logname == 'runtime.log' and 'not found' in (OUT / logname).read_text()):
                raise RuntimeError('Failed command: ' + logname)
        result['comparison'] = compare(OUT / 'residuals.tsv')
        baseline = json.loads((ROOT / 'data/derived/pulsar-sep-baseline-v1/comparison.json').read_text())
        c = result['comparison']
        result['reproduction_pass'] = (abs(c['chi2_difference_from_reference']) <= baseline['allowed_absolute_chi2_difference']
                                       and c['whitened_difference_from_reference'] <= baseline['allowed_norm'])
        result['status'] = 'EVALUATED'
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result['outputs'] = {p.name: digest(p) for p in OUT.iterdir() if p.is_file()}
        with (OUT / 'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(json.dumps(result['comparison'], indent=2))
    print('Reproduction pass:', result['reproduction_pass'])


if __name__ == '__main__':
    main()
