"""Retain outcomes of isolated arithmetic-backend compatibility probes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-backend-probe-v1'
CASES = {
    'reference': ['scripts/sgb_native_resolution_reference_control.py'],
    'baseline-probes': ['scripts/sgb_native_resolution_fresh_control.py', '--verify'],
    'high-pilot': ['scripts/sgb_native_resolution_design.py', '--level', 'high', '--pilot', '--verify'],
}
METADATA = '''import importlib.util,json,sys,mpmath,numpy,scipy,sympy
from mpmath.libmp import BACKEND
r=dict(python=sys.version,executable=sys.executable,backend=BACKEND,
       mpmath=mpmath.__version__,numpy=numpy.__version__,scipy=scipy.__version__,sympy=sympy.__version__)
if importlib.util.find_spec('gmpy2') is not None:
    import gmpy2
    r.update(gmpy2=gmpy2.version(),gmp=gmpy2.mp_version(),mpfr=gmpy2.mpfr_version(),mpc=gmpy2.mpc_version())
print(json.dumps(r))
'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--backend', choices=('python','gmpy'), required=True)
    parser.add_argument('--case', choices=tuple(CASES), required=True)
    args = parser.parse_args()
    executable = sys.executable if args.backend == 'python' else str(ROOT/'.venv-mp-native-2.3.1/bin/python')
    environment = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
    metadata = json.loads(subprocess.run([executable,'-c',METADATA], cwd=ROOT,
                         env=environment, text=True, capture_output=True, check=True).stdout)
    assert metadata['backend'] == args.backend
    directory = OUT/args.backend/args.case
    directory.mkdir(parents=True, exist_ok=False)
    command = [executable, *CASES[args.case]]
    paths = [Path(__file__), ROOT/CASES[args.case][0]]
    if args.backend == 'gmpy':
        paths += [ROOT/'data/software/gmpy2-2.3.1/install-report.json',
                  ROOT/'data/software/gmpy2-2.3.1/requirements.txt']
    hashes = {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    start = time.monotonic()
    result = subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True)
    elapsed = time.monotonic()-start
    for name, content in (('stdout.txt',result.stdout), ('stderr.txt',result.stderr)):
        with (directory/name).open('x') as stream:
            stream.write(content)
    report = dict(backend=args.backend, case=args.case, command=command,
                  metadata=metadata, wall_seconds=elapsed, returncode=result.returncode,
                  passed=result.returncode == 0, hashes=hashes,
                  output_hashes={name:hashlib.sha256((directory/name).read_bytes()).hexdigest()
                                 for name in ('stdout.txt','stderr.txt')},
                  environment={k:environment.get(k) for k in
                               ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MPMATH_NOGMPY','MPMATH_NOSAGE')},
                  scope='Retained compatibility probe, not backend qualification for all calculations. Timing is a single run with possible competing work; no general speedup claim.')
    with (directory/'report.json').open('x') as stream:
        stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2), flush=True)
    print(result.stdout, end='', flush=True)
    print(result.stderr, end='', file=sys.stderr, flush=True)
    raise SystemExit(result.returncode)


if __name__ == '__main__':
    main()
