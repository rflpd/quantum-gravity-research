"""Certify all cached algebraic source conversions against exact float midpoints."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np

import sgb_nonzero_boundary_source_cache as cache
import sgb_quadratic_rounding as rounding

ROOT = cache.ROOT
OUT = ROOT/'data/derived/sgb-nonzero-boundary-rounding-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    source_path, report_path = cache.OUT/'sources.npz', cache.OUT/'report.json'
    metadata = json.loads(report_path.read_text())
    assert metadata['passed'] and cache.pilot.digest(source_path) == metadata['array_sha256']
    with np.load(source_path) as saved:
        pairs, decimals, points = saved['exact_source_pairs'], saved['targets'], saved['points']
        d = Fraction(str(saved['radicand'].item()))
    assert d > 0 and (math.isqrt(d.numerator)**2 != d.numerator or math.isqrt(d.denominator)**2 != d.denominator)
    assert pairs.shape == (2313, 8, 2)
    controls = rounding.controls()
    flat = [(Fraction(a), Fraction(b)) for a, b in pairs.reshape(-1, 2)]
    converted = {}
    for digits in (100, 120):
        with mp.workdps(digits):
            root = mp.sqrt(mp.mpf(d.numerator)/d.denominator)
            converted[digits] = np.array([float(mp.mpf(a.numerator)/a.denominator+root*mp.mpf(b.numerator)/b.denominator)
                                          for a, b in flat]).reshape(2313, 8)
    cached = decimals.astype(float)
    assert np.array_equal(converted[100], converted[120]) and np.array_equal(cached, converted[120])
    failed = [index for index, ((a, b), value) in enumerate(zip(flat, cached.ravel()))
              if not rounding.certifies(a, b, d, float(value))]
    arrays = dict(points=points, sources=cached)
    paths = [Path(__file__), Path(rounding.__file__), source_path, report_path]
    hashes = {str(path.relative_to(ROOT)): cache.pilot.digest(path) for path in paths}
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    archive = OUT/'sources_binary64.npz'
    if not failed:
        if args.verify:
            with np.load(archive) as saved:
                assert set(saved.files) == set(arrays)
                assert all(np.array_equal(saved[key], value) for key, value in arrays.items())
        else:
            with archive.open('xb') as stream:
                np.savez_compressed(stream, **arrays)
    result = dict(passed=not failed, entries=len(flat), controls=controls,
                  source_precision_digits=[100, 120], precision_and_cached_agree=True,
                  exact_midpoint_failures=failed, radicand=str(d), positive_nonsquare_radicand=True,
                  hashes=hashes, array_sha256=cache.pilot.digest(archive) if not failed else None,
                  scope='Every raw algebraic source certified nearest-even binary64 using exact rational signs at adjacent-float midpoints; two high-precision evaluations and60digit cache agree. Not a certification of subsequent weighting arithmetic, a fit or physical accuracy.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
