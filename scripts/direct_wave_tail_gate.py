"""Extend the existing one-frequency worker without overwriting its run."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


def main():
    out = Path('data/derived/direct-wave-tail-gate-v1')
    out.mkdir(exist_ok=False)
    worker = Path('scripts/direct_wave_overlap_integral.py')
    rows = []
    for endpoint in (-50., -60., -70., -75.):
        for samples in (4097, 8193):
            path = out/f'case_{int(-endpoint)}_{samples}.json'
            row = dict(endpoint=endpoint, samples=samples)
            try:
                result = subprocess.run([sys.executable, str(worker), '--endpoint', str(endpoint),
                                         '--samples', str(samples), '--output', str(path)],
                                        capture_output=True, text=True, timeout=30,
                                        env={**os.environ, 'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1'})
                row.update(status='complete' if result.returncode == 0 else 'failed',
                           exit_code=result.returncode, stdout=result.stdout, stderr=result.stderr)
                if result.returncode == 0:
                    row.update(json.loads(path.read_text()))
            except subprocess.TimeoutExpired:
                row['status'] = 'timeout_child_killed_and_reaped'
            rows.append(row)
            report = dict(scope='One-frequency endpoint extension, not a rigorous tail bound',
                          worker_sha256=hashlib.sha256(worker.read_bytes()).hexdigest(),
                          script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                          cases_attempted=len(rows), rows=rows)
            (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
            print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
