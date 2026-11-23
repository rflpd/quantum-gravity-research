"""Describe inherited weighting before fitting the independent new target."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

import numpy as np
import sgb_nonpolynomial_source_cache as cache
import sgb_factored_fit_probes as physics

ROOT = cache.ROOT
OUT = ROOT/'data/derived/sgb-nonpolynomial-weight-audit-v1'
PROTOCOL = ROOT/'docs/sgb_nonpolynomial_fit_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report_path = cache.OUT/'report.json'
    metadata = json.loads(report_path.read_text())
    source_path = cache.OUT/'sources.npz'
    assert metadata['passed'] and cache.pilot.digest(source_path) == metadata['array_sha256']
    with np.load(source_path) as source, np.load(cache.pilot.GRID) as old:
        points = source['points']
        assert np.array_equal(points, old['points'])
        arrays = {}
        for name, data in (('new', source), ('old', old)):
            values = np.array([[float(Fraction(v)) for v in row] for row in data['exact_targets']])
            assert np.array_equal(values, data['targets'].astype(float))
            arrays[name] = values.astype(np.longdouble)
        norms = old['norms'].astype(np.longdouble)
    p = float(1+np.sqrt(1-.85**2))
    scale = physics.frame_scale(points, 4, p).astype(np.longdouble)
    summary = {}
    for name, values in arrays.items():
        weighted = values*scale/norms
        assert np.isfinite(values).all() and np.isfinite(weighted).all()
        summary[name] = dict(raw_max=[str(v) for v in np.max(abs(values), axis=0)],
                             weighted_max=[str(v) for v in np.max(abs(weighted), axis=0)],
                             weighted_l2=[str(v) for v in np.sqrt(np.sum(weighted**2, axis=0, dtype=np.longdouble))])
    ratio = {key: [str(np.longdouble(a)/np.longdouble(b)) if np.longdouble(b) else None
                   for a, b in zip(summary['new'][key], summary['old'][key])]
             for key in summary['new']}
    paths = [Path(__file__), Path(physics.__file__), PROTOCOL, report_path, source_path, cache.pilot.GRID,
             ROOT/'scripts/sgb_rotating_decay_weights.py']
    result = dict(passed=True, summary=summary, new_over_old=ratio,
                  components=[list(pair) for pair in physics.COMPONENTS],
                  norms=[str(v) for v in norms], longdouble_bits=int(np.finfo(np.longdouble).nmant+1),
                  hashes={str(path.relative_to(ROOT)): cache.pilot.digest(path) for path in paths},
                  scope='Descriptive component maxima and L2 scales of inherited fixed weighting, no retuning. Not an invariant norm, statistical noise model, fit or accuracy criterion. Ratios compare magnitudes, not approximation difficulty.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(summary=summary, ratios=ratio), indent=2), flush=True)


if __name__ == '__main__':
    main()
