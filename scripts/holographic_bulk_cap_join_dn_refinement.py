"""Independent higher-resolution checks of the frozen relative DN calculation."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_cap_join_dn import calculate
from holographic_report_replay import verify

OUT = ROOT / 'data/derived/holographic-bulk-cap-join-dn-refinement-v1/report.json'
CONFIGS = [(40,96,128,64,256), (56,96,128,64,256),
           (40,128,128,64,256), (40,96,192,64,256),
           (40,96,128,80,256), (40,96,128,64,384),
           (56,128,128,64,256)]


def make_report():
    completed = {}
    with ProcessPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(calculate, c): c for c in CONFIGS}
        for future in as_completed(futures):
            config = futures[future]
            completed[config] = future.result()
            print(json.dumps(completed[config]), flush=True)
    runs = [completed[c] for c in CONFIGS]
    base = runs[0]['response']
    changes = {name: abs(run['response']/base-1)
               for name, run in zip(('x','y','radial','source','projection','joint'), runs[1:])}
    gates = {name: value < 1e-3 for name, value in changes.items()}
    original = json.loads((ROOT / 'data/derived/holographic-bulk-cap-join-dn-v1/report.json').read_text())
    paths = list(original['provenance']) + [
        'scripts/holographic_bulk_cap_join_dn_refinement.py',
        'docs/holographic_bulk_cap_join_dn_refinement_protocol_20261014.md',
        'data/derived/holographic-bulk-cap-join-dn-v1/report.json']
    return dict(runs=runs, changes=changes, gates=gates,
                all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Empirical fixed-box relative DN convergence only; not entropy.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['changes'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
