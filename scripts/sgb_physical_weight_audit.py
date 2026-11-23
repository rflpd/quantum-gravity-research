"""Pre-fit component scales for the frozen actual physical-source pilot."""
import argparse
import json
from pathlib import Path

import numpy as np
import sgb_physical_source_cache as cache
import sgb_factored_fit_probes as physics

ROOT = cache.ROOT
OUT = ROOT/'data/derived/sgb-physical-weight-audit-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    source_path, report_path = cache.OUT/'sources.npz', cache.OUT/'report.json'
    report = json.loads(report_path.read_text())
    assert report['passed'] and not report['pilot'] and report['points'] == 2313
    assert cache.digest(source_path) == report['array_sha256']
    for name, value in report['manifest']['hashes'].items():
        assert cache.digest(ROOT/name) == value
    with np.load(source_path) as source, np.load(cache.GRID) as design:
        points, values = source['points'], source['binary64_targets']
        assert np.array_equal(values, source['targets'].astype(float))
        assert np.array_equal(points, design['points'])
        norms = design['norms'].astype(np.longdouble)
        previous_rhs = design['rhs']
    p = float(1+np.sqrt(1-.85**2))
    scale = physics.frame_scale(points, 4, p).astype(np.longdouble)
    weighted = values.astype(np.longdouble)*scale/norms
    rhs = np.asarray(weighted.ravel(), dtype=float)
    assert np.isfinite(rhs).all() and rhs.shape == (18504,)
    result = dict(passed=True, raw_component_max=[str(v) for v in np.max(abs(values.astype(np.longdouble)), axis=0)],
                  weighted_component_max=[str(v) for v in np.max(abs(weighted), axis=0)],
                  weighted_component_l2=[str(v) for v in np.sqrt(np.sum(weighted**2, axis=0, dtype=np.longdouble))],
                  components=[list(value) for value in physics.COMPONENTS],
                  rhs_differs_from_manufactured=not np.array_equal(rhs, previous_rhs),
                  max_rhs_difference_from_manufactured=float(np.max(abs(rhs-previous_rhs))),
                  hashes={str(path.relative_to(ROOT)): cache.digest(path) for path in
                          (Path(__file__), cache.PROTOCOL, source_path, report_path, cache.GRID,
                           Path(physics.__file__), ROOT/'scripts/sgb_rotating_decay_weights.py')},
                  scope='Actual physical-source pre-fit scales and explicitly reconstructed weighted RHS. Inherited weights unchanged; source must not equal old manufactured RHS. Not a noise model, invariant norm, fit acceptance or exact weighting-rounding certificate.')
    assert result['rhs_differs_from_manufactured']
    path = OUT/'report.json'
    archive = OUT/'rhs.npz'
    if args.verify:
        with np.load(archive) as saved:
            assert np.array_equal(saved['rhs'], rhs)
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with archive.open('xb') as stream:
            np.savez_compressed(stream, rhs=rhs)
    result['rhs_sha256'] = cache.digest(archive)
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: value for key, value in result.items() if key != 'hashes'}, indent=2), flush=True)


if __name__ == '__main__':
    main()
