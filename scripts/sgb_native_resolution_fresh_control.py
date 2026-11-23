"""Reproduce all saved baseline probes using the resolution-aware evaluator."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path
import sgb_native_resolution_fresh as fresh
import sgb_native_fresh_probes_v2 as legacy

ROOT = fresh.ROOT
OUT = ROOT/'data/derived/sgb-native-resolution-fresh-control-v1'


def initialize():
    fresh.benchmark.OUT = legacy.benchmark.OUT
    fresh.benchmark.N, fresh.benchmark.LMAX = 26, 30
    fresh.benchmark.initialize()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    source_path = legacy.OUT/'report.json'
    source = legacy.benchmark.check(source_path)
    assert source['passed'] and len(source['rows']) == 30
    paths = [Path(__file__), Path(fresh.__file__), Path(fresh.benchmark.__file__),
             source_path, fresh.PROTOCOL]
    for label in legacy.benchmark.LABELS:
        path = legacy.benchmark.OUT/f'recovery-{label}.json'
        assert legacy.benchmark.check(path)['passed']
        paths.append(path)
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    tasks = [(r['mode'], r['coordinate'], r['u']) for r in source['rows']]
    with ProcessPoolExecutor(max_workers=30, mp_context=multiprocessing.get_context('fork'),
                             initializer=initialize) as pool:
        rows = list(pool.map(fresh.evaluate, tasks))
    equal = [new == old for new, old in zip(rows, source['rows'])]
    result = dict(passed=all(equal) and all(r['passed'] for r in rows),
                  points_compared=len(rows), exact_point_matches=equal,
                  failed_points=[i for i,v in enumerate(equal) if not v],
                  observed_failures=[r for r,v in zip(rows,equal) if not v],
                  hashes={str(p.relative_to(ROOT)):fresh.benchmark.digest(p) for p in paths},
                  scope='All30baseline points, all4fits, both100/120digit outputs and geometry checks exactly compared with saved v2 result. Software regression control, not independent physical validation.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('hashes','observed_failures')}, indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
