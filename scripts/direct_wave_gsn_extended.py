"""Extend only the wall-clock allowance of the verified two-level probe."""
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess


def main():
    parent = Path('data/derived/direct-wave-gsn-lowcompile-v1')
    previous = json.loads((parent / 'report.json').read_text())
    for path, value in previous['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == value
    setup_path = Path('data/derived/direct-wave-gsn-setup-v1/report.json')
    setup = json.loads(setup_path.read_text())
    out = Path('data/derived/direct-wave-gsn-extended-v1')
    out.mkdir(exist_ok=False)
    env = {**os.environ, 'JULIA_DEPOT_PATH': setup['depot'],
           'JULIA_NUM_THREADS': '8', 'JULIA_PKG_PRECOMPILE_AUTO': '0',
           'OPENBLAS_NUM_THREADS': '1', 'OMP_NUM_THREADS': '1'}
    command = previous['command'][:-1] + [str(out)]
    with (out / 'runtime.log').open('w') as log:
        proc = subprocess.Popen(command, env=env, stdout=log,
                                stderr=subprocess.STDOUT, start_new_session=True)
        try:
            code = proc.wait(timeout=480)
            status = 'complete' if code == 0 else 'failed'
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            code = proc.wait()
            status = 'timeout_group_killed_and_reaped'
    paths = [Path(__file__), Path(command[-2]), setup_path,
             parent / 'report.json', out / 'runtime.log',
             Path('.local-tools/direct-wave-gsn-env-v1/Manifest.toml')]
    if (out / 'radial.toml').exists():
        paths.append(out / 'radial.toml')
    report = dict(status=status, exit_code=code, command=command,
                  timeout_seconds=480,
                  hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Unchanged two-level IN probe; extended runtime only. Comparison required.')
    (out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
