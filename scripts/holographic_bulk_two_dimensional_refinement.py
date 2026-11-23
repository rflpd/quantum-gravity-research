"""Preserved refinement evidence for the fixed 2D Weyl probe."""
import json
from concurrent.futures import ProcessPoolExecutor

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_two_dimensional_probe import calculate

OUT = ROOT/'data/derived/holographic-bulk-two-dimensional-refinement-v1/report.json'
BASE = ROOT/'data/derived/holographic-bulk-two-dimensional-probe-v1/spatial257.json'


def run(config):
    return calculate(**config)


if __name__ == '__main__':
    if OUT.exists():
        raise SystemExit('Existing report retained; do not overwrite')
    configs = [dict(source=16, size=257, length=10., order=16),
               dict(source=12, size=257, length=10., order=24),
               dict(source=12, size=385, length=15., order=16)]
    baseline = json.loads(BASE.read_text())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    runs = []
    with ProcessPoolExecutor(max_workers=3) as pool:
        for index, row in enumerate(pool.map(run, configs)):
            with (OUT.parent/f'case{index}.json').open('x') as handle:
                json.dump(row, handle, indent=2)
                handle.write('\n')
            runs.append(row)
    fields = ('heat', 'covariance', 'curvature_reference', 'identity_W1', 'curvature_W1')
    changes = [{key: abs(row[key]/baseline[key]-1) for key in fields} for row in runs]
    paths = ['scripts/holographic_bulk_two_dimensional_refinement.py',
             'scripts/holographic_bulk_two_dimensional_probe.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_two_dimensional_refinement_protocol_20261014.md']
    gates = {name: bool(max(row.values()) < 1e-3)
             for name, row in zip(('source', 'time', 'domain'), changes)}
    result = dict(baseline_sha256=sha(BASE), configs=configs, runs=runs,
                  relative_changes=changes, gates=gates, all_gates_pass=all(gates.values()),
                  provenance={p: sha(ROOT/p) for p in paths},
                  scope='Refinement comparisons only, not certified total errors or physical reference selection')
    payload = json.dumps(result, indent=2)+'\n'
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open('x') as handle:
        handle.write(payload)
    print(payload, flush=True)
    if not result['all_gates_pass']:
        raise SystemExit('Refinement gate failed; full evidence retained')
