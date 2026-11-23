"""Describe fixed inherited weights for the certified nonzero-boundary sources."""
import argparse
import json
from pathlib import Path
import numpy as np

import sgb_nonzero_boundary_rounding as rounding
import sgb_factored_fit_probes as physics

ROOT = rounding.ROOT
OUT = ROOT/'data/derived/sgb-nonzero-boundary-weight-audit-v1'
PROTOCOL = ROOT/'docs/sgb_nonzero_boundary_fit_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report_path = rounding.OUT/'report.json'
    archive = rounding.OUT/'sources_binary64.npz'
    metadata = json.loads(report_path.read_text())
    digest = rounding.cache.pilot.digest
    assert metadata['passed'] and metadata['entries'] == 18504 and digest(archive) == metadata['array_sha256']
    for name, value in metadata['hashes'].items():
        assert digest(ROOT/name) == value
    grid = rounding.cache.pilot.GRID
    with np.load(archive) as source, np.load(grid) as old:
        points = source['points']
        assert np.array_equal(points, old['points'])
        arrays = dict(new=source['sources'].astype(np.longdouble), old=old['targets'].astype(float).astype(np.longdouble))
        norms = old['norms'].astype(np.longdouble)
    p = float(1+np.sqrt(1-.85**2))
    scale = physics.frame_scale(points, 4, p).astype(np.longdouble)
    summaries = {}
    for label, values in arrays.items():
        weighted = values*scale/norms
        assert np.isfinite(values).all() and np.isfinite(weighted).all()
        summaries[label] = dict(raw_max=[str(v) for v in np.max(abs(values), axis=0)],
                               weighted_max=[str(v) for v in np.max(abs(weighted), axis=0)],
                               weighted_l2=[str(v) for v in np.sqrt(np.sum(weighted**2, axis=0, dtype=np.longdouble))])
    ratios = {key: [str(np.longdouble(a)/np.longdouble(b)) if np.longdouble(b) else None
                    for a, b in zip(summaries['new'][key], summaries['old'][key])] for key in summaries['new']}
    paths = [Path(__file__), Path(physics.__file__), ROOT/'scripts/sgb_rotating_decay_weights.py',
             PROTOCOL, report_path, archive, grid]
    result = dict(passed=True, summaries=summaries, new_over_old=ratios,
                  components=[list(value) for value in physics.COMPONENTS],
                  hashes={str(path.relative_to(ROOT)): digest(path) for path in paths},
                  scope='Pre-fit descriptive scales of unchanged inherited weights. Old source is prior polynomial source. No post-result tuning, source-equivalence assumption, invariant norm, noise model or fit acceptance.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
