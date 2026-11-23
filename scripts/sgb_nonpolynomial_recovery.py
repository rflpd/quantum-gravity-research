"""Recover all twelve frozen fits with their correct maps and precision controls."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import numpy as np

import sgb_nonpolynomial_qr as qr
import sgb_split_design_fit_v2 as recovery
from sgb_factored_infinity import size

ROOT = qr.ROOT
OUT = ROOT/'data/derived/sgb-nonpolynomial-recovery-v1'


def recover_block(task):
    label, start, stop = task
    recovery.TRANSFORM, recovery.ALPHAS = STATES[label]
    return label, [recovery.recover(index) for index in range(start, stop)]


def main():
    global STATES
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    manifest = qr.inputs()
    manifest_path = qr.OUT/'manifest.json'
    assert json.loads(manifest_path.read_text()) == manifest
    comparison_path = qr.OUT/'comparison.json'
    compared = json.loads(comparison_path.read_text())
    assert qr.digest(manifest_path) == compared['manifest_sha256']
    paths = {Path(__file__), Path(recovery.__file__), Path(qr.__file__), qr.PROTOCOL,
             manifest_path, comparison_path, ROOT/'scripts/sgb_factored_infinity.py'}
    for name, value in compared['hashes'].items():
        assert qr.digest(ROOT/name) == value
        paths.add(ROOT/name)
    protocol = json.loads(qr.PROTOCOL.read_text())
    assert protocol['recovery']['precision_digits'] == [100, 120]
    assert protocol['recovery']['serialized_digits'] == 70
    STATES, metadata, tasks = {}, {}, []
    for level in protocol['levels']:
        name, n, lmax = level['name'], level['n'], level['L']
        directory = (ROOT/'data/derived/sgb-refined-coordinate-map-v1' if name == 'baseline'
                     else ROOT/'data/derived/sgb-native-resolution-maps-v1'/name)
        map_path, map_report = directory/'transform.npz', directory/'report.json'
        mapped = json.loads(map_report.read_text())
        assert mapped['rounded']['passed'] and mapped['extended']['passed']
        assert qr.digest(map_path) == mapped['array_sha256']
        assert mapped['shape'][0] == size(n, lmax)
        paths.update((map_path, map_report))
        for key, value in mapped['hashes'].items():
            assert qr.digest(ROOT/key) == value
            paths.add(ROOT/key)
        for arm in protocol['arms']:
            for run in range(protocol['repetitions_per_arm']):
                label = f'{name}/{arm}-{run}'
                source = qr.OUT/label/'solve.npz'
                report = compared['reports'][label]
                assert qr.digest(source) == report['array_sha256']
                with np.load(source) as saved:
                    solution, columns = saved['solution'], saved['columns']
                assert solution.shape == columns.shape == (mapped['shape'][1],)
                recovery.MAP = map_path
                recovery.initialize(solution, columns)
                assert recovery.TRANSFORM.shape == tuple(mapped['shape'])
                STATES[label] = recovery.TRANSFORM, recovery.ALPHAS
                metadata[label] = dict(level=name, n=n, lmax=lmax, arm=arm, run=run,
                                       map=str(map_path.relative_to(ROOT)), count=size(n, lmax))
                tasks += [(label, start, min(start+16, size(n, lmax))) for start in range(0, size(n, lmax), 16)]
    hashes = {str(path.relative_to(ROOT)): qr.digest(path) for path in sorted(paths)}
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    rows = {label: [] for label in STATES}
    with ProcessPoolExecutor(max_workers=32, mp_context=multiprocessing.get_context('fork')) as pool:
        for count, (label, block) in enumerate(pool.map(recover_block, tasks), 1):
            rows[label].extend(block)
            if count % 128 == 0 or count == len(tasks):
                print(f'{count}/{len(tasks)} recovery blocks complete', flush=True)
    summaries, file_hashes = {}, {}
    for label, records in rows.items():
        assert [row['index'] for row in records] == list(range(metadata[label]['count']))
        report = dict(**metadata[label], rows=records, parameters=[row['parameter'] for row in records],
                      passed=all(row['passed'] for row in records),
                      eighty_mismatches=sum(not row['eighty_equal'] for row in records),
                      scope='Recovered pre-correction field coefficients from the frozen rounded map and exact stored normalization ratios.100/120digits agree70digits;80digit differences retained. Not a new solve or physical error bound.')
        path = OUT/f'{label.replace("/", "-")}.json'
        if args.verify:
            assert json.loads(path.read_text()) == report
        else:
            with path.open('x') as stream:
                stream.write(json.dumps(report, indent=2)+'\n')
        file_hashes[path.name] = qr.digest(path)
        summaries[label] = {key: report[key] for key in ('count', 'passed', 'eighty_mismatches')}
    repeats = {f'{level["name"]}/{arm}': rows[f'{level["name"]}/{arm}-0'] == rows[f'{level["name"]}/{arm}-1']
               for level in protocol['levels'] for arm in protocol['arms']}
    assert hashes == {name: qr.digest(ROOT/name) for name in hashes}
    result = dict(passed=all(row['passed'] for row in summaries.values()), summaries=summaries,
                  repeated_recoveries_exact=repeats, hashes=hashes, file_hashes=file_hashes,
                  precision_digits=[80, 100, 120], serialized_digits=70, workers=32,
                  total_parameters=sum(row['count'] for row in summaries.values()),
                  scope='All12 fits independently recovered, no collapse of repeated fits before checking. Full reconstruction on verify; no analytic-target field diagnostics yet.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('hashes', 'file_hashes')}, indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
