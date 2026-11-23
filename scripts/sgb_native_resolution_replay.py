"""Logged full replay with an explicit backend and a success-only receipt."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import time
import sgb_backend_probe_run as probes

ROOT = probes.ROOT
OUT = ROOT/'data/derived/sgb-native-resolution-replay-v1'
SCRIPT = ROOT/'scripts/sgb_native_resolution_design.py'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--level', choices=('low','high'), required=True)
    parser.add_argument('--backend', choices=('python','gmpy'), required=True)
    args = parser.parse_args()
    if sys.flags.optimize:
        raise RuntimeError('Assertions must remain enabled')
    directory = ROOT/'data/derived/sgb-native-resolution-design-v1'/args.level
    receipt_path = directory/'replay.json'
    if receipt_path.exists():
        raise FileExistsError('Preserve the existing full replay receipt')
    build_report = json.loads((directory/'report.json').read_text())
    free = build_report['manifest']['shape'][1]
    assert build_report['manifest']['level'] == args.level
    assert build_report['complete_columns'] == free
    assert digest(directory/'design.npz') == build_report['array_sha256']
    executable = sys.executable if args.backend == 'python' else str(ROOT/'.venv-mp-native-2.3.1/bin/python')
    environment = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONOPTIMIZE='0')
    metadata = json.loads(subprocess.run([executable,'-c',probes.METADATA], cwd=ROOT,
                         env=environment, text=True, capture_output=True, check=True).stdout)
    assert metadata['backend'] == args.backend
    paths = [Path(__file__), Path(probes.__file__), SCRIPT, directory/'design.npz',
             directory/'manifest.json', directory/'report.json']
    if args.backend == 'gmpy':
        assert args.level == 'high', 'Native full replay is currently piloted for high resolution'
        for case in ('reference','baseline-probes','high-pilot'):
            path = probes.OUT/'gmpy'/case/'report.json'
            pilot = json.loads(path.read_text())
            assert pilot['passed'] and pilot['returncode'] == 0 and pilot['metadata'] == metadata
            for name, value in pilot['hashes'].items():
                assert digest(ROOT/name) == value
            for name, value in pilot['output_hashes'].items():
                assert digest(path.parent/name) == value
            paths.append(path)
    attempt = OUT/f'{args.level}-{args.backend}'
    attempt.mkdir(parents=True, exist_ok=False)
    before = {str(p.relative_to(ROOT)):digest(p) for p in paths}
    command = [executable, str(SCRIPT), '--level', args.level, '--verify']
    start = time.monotonic()
    with (attempt/'output.log').open('x') as log:
        with subprocess.Popen(command, cwd=ROOT, env=environment, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, bufsize=1) as process:
            for line in process.stdout:
                log.write(line)
                log.flush()
                print(line, end='', flush=True)
            returncode = process.wait()
            child_pid = process.pid
    elapsed = time.monotonic()-start
    after = {str(p.relative_to(ROOT)):digest(p) for p in paths}
    passed = returncode == 0 and before == after
    result = dict(level=args.level, backend=args.backend, metadata=metadata,
                  command=command, child_pid=child_pid, returncode=returncode,
                  wall_seconds=elapsed, passed=passed, input_hashes_before=before,
                  input_hashes_after=after, output_sha256=digest(attempt/'output.log'),
                  assertions_enabled=True,
                  scope='Actual full --verify exit and unchanged-input audit. All column pairs, normalized arrays and build report must compare exactly. Cross-backend reproducibility is not independent physical validation.')
    with (attempt/'report.json').open('x') as stream:
        stream.write(json.dumps(result, indent=2)+'\n')
    if passed:
        receipt = dict(level=args.level, passed=True, returncode=0,
                       command=shlex.join(command), backend=args.backend, metadata=metadata,
                       columns_compared=free, final_arrays_compared=True, report_compared=True,
                       array_sha256=digest(directory/'design.npz'), script_sha256=digest(SCRIPT),
                       attempt=str((attempt/'report.json').relative_to(ROOT)),
                       attempt_sha256=digest(attempt/'report.json'),
                       scope='Written only after successful full child replay and unchanged-input audit. Original build used Python arithmetic; actual replay backend is recorded. No fit or physical qualification.')
        with receipt_path.open('x') as stream:
            stream.write(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('level','backend','returncode','passed','wall_seconds')}, indent=2), flush=True)
    if not passed:
        raise SystemExit(returncode or 1)


if __name__ == '__main__':
    main()
