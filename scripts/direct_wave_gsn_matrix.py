"""Bounded concurrent completion of the independent radial control matrix."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import tomllib

OUT = Path('data/derived/direct-wave-gsn-matrix-v1')
JULIA_SCRIPT = Path('scripts/direct_wave_gsn_matrix_case.jl')
MODULE = Path('data/raw/direct-wave-gsn-runtime-v1/package/src/GeneralizedSasakiNakamura.jl').resolve()


def hashes(paths):
    return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def verify_report(path):
    data = json.loads(path.read_text())
    for name, digest in data['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest
    return data


def run_case(case, env):
    omega, bc, level = case
    folder = OUT / f'{omega}_{bc}_{level}'
    folder.mkdir()
    command = ['.local-tools/orca-julia-v1/julia-1.10.10/bin/julia',
               '--startup-file=no', '--compile=min',
               '--project=.local-tools/direct-wave-gsn-env-v1', str(JULIA_SCRIPT),
               str(folder), str(omega), bc, str(level)]
    with (folder / 'runtime.log').open('w') as log:
        proc = subprocess.Popen(command, env=env, stdout=log,
                                stderr=subprocess.STDOUT, start_new_session=True)
        try:
            code = proc.wait(timeout=600)
            status = 'complete' if code == 0 else 'failed'
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            code = proc.wait()
            status = 'timeout_group_killed_and_reaped'
    paths = [JULIA_SCRIPT, folder / 'runtime.log']
    if (folder / 'radial.toml').exists():
        paths.append(folder / 'radial.toml')
    report = dict(omega=omega, bc=bc, level=level, status=status,
                  exit_code=code, command=command, timeout_seconds=600,
                  hashes=hashes(paths))
    (folder / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report), flush=True)
    return folder, report


def main():
    previous = Path('data/derived/direct-wave-gsn-extended-v1')
    comparison = Path('data/derived/direct-wave-gsn-vern9-comparison-v1/report.json')
    assert verify_report(comparison)['gate_pass']
    assert verify_report(previous / 'report.json')['status'] == 'complete'
    receipt_path = Path('data/raw/direct-wave-gsn-runtime-v1/receipts.json')
    receipts = json.loads(receipt_path.read_text())
    for row in receipts['rows']:
        assert hashlib.sha256(Path(row['path']).read_bytes()).hexdigest() == row['sha256']
    setup_path = Path('data/derived/direct-wave-gsn-setup-v1/report.json')
    setup = verify_report(setup_path)
    data = tomllib.loads((previous / 'radial.toml').read_text())
    assert data['batch_terminal'] and len(data['rows']) == 2
    assert Path(data['module_path']).resolve() == MODULE
    OUT.mkdir(exist_ok=False)
    env = {**os.environ, 'JULIA_DEPOT_PATH': setup['depot'],
           'JULIA_NUM_THREADS': '1', 'JULIA_PKG_PRECOMPILE_AUTO': '0',
           'OPENBLAS_NUM_THREADS': '1', 'OMP_NUM_THREADS': '1'}
    cases = [(omega, bc, level) for omega, bc in ((.5, 'UP'), (-.5, 'IN'), (-.5, 'UP'))
             for level in (1, 2)]
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(lambda case: run_case(case, env), cases))
    paths = [Path(__file__), JULIA_SCRIPT, comparison, receipt_path, setup_path,
             previous / 'report.json', previous / 'radial.toml',
             Path('.local-tools/direct-wave-gsn-env-v1/Manifest.toml')]
    for folder, result in results:
        paths.extend([folder / 'report.json', folder / 'runtime.log'])
        if result['status'] == 'complete':
            path = folder / 'radial.toml'
            paths.append(path)
            case_data = tomllib.loads(path.read_text())
            assert case_data['batch_terminal'] and len(case_data['rows']) == 1
            assert Path(case_data['module_path']).resolve() == MODULE
            row = case_data['rows'][0]
            assert all(row[k] == result[k] for k in ('omega', 'bc', 'level'))
            data['rows'].append(row)
    data['batch_terminal'] = all(r['status'] == 'complete' for _, r in results)
    radial_path = OUT / 'radial.json'
    radial_path.write_text(json.dumps(data, indent=2) + '\n')
    paths.append(radial_path)
    report = dict(status='complete' if data['batch_terminal'] else 'incomplete',
                  jobs=[r for _, r in results], workers=6, reused_rows=2,
                  hashes=hashes(paths),
                  scope='Two frequencies and both radial boundary conditions; comparison required.')
    (OUT / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(dict(status=report['status'], rows=len(data['rows']))), flush=True)


if __name__ == '__main__':
    main()
