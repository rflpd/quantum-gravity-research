"""Conditional comparison of frozen alpha-zero released posterior grids."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import tarfile

import numpy as np

from gw_mdr_baseline import combine, controls

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'data/derived/gw-mdr-o4-v1'
SCOPE = ROOT / 'docs/gw_mdr_o4_comparison_scope_20260924.md'


def calculate():
    membership_bytes = (DEST / 'membership.json').read_bytes()
    membership = json.loads(membership_bytes)
    archive = ROOT / 'data/raw/gw-mdr-o4-v1/MDR.tar.gz'
    with archive.open('rb') as stream:
        sha = hashlib.file_digest(stream, 'sha256').hexdigest()
    assert sha == membership['source_sha256']
    old_rows = membership['old_member_comparisons']
    old_names = [r['member'] for r in old_rows]
    new_names = membership['new_members']
    assert len(set(old_names)) == 43 and len(set(new_names)) == 40
    assert not set(old_names) & set(new_names)
    selected = set(old_names + new_names)
    grids, audit = {}, {}
    with tarfile.open(archive, 'r|gz') as tar:
        for member in tar:
            if member.name not in selected:
                continue
            assert member.name not in grids and member.isfile()
            assert member.size < 2 * 1024**2
            raw = tar.extractfile(member).read()
            data = np.loadtxt(io.BytesIO(raw))
            assert data.ndim == 2 and data.shape[0] == 2
            x, p = data
            assert np.isfinite(data).all() and np.all(np.diff(x) > 0)
            assert np.all(p >= 0) and p.max() > 0 and x[0] < 0 < x[-1]
            integral = float(np.trapezoid(p, x))
            assert integral > 0
            grids[member.name] = (x / 1e-21, p * 1e-21)
            audit[member.name] = dict(sha256=hashlib.sha256(raw).hexdigest(),
                                     integral=integral, points=len(x),
                                     endpoint_to_peak=[float(p[0]/p.max()), float(p[-1]/p.max())])
    assert set(grids) == selected
    for row in old_rows:
        assert audit[row['member']]['sha256'] == row['sha256'] == row['previous_sha256']
    results = {}
    for group, names in [('old43', old_names), ('new40', new_names), ('all83', old_names+new_names)]:
        factors = [grids[name] for name in names]
        lower = max(x[0] for x, p in factors)
        upper = min(x[-1] for x, p in factors)
        assert lower < 0 < upper
        knots = np.unique(np.concatenate([x[(x >= lower) & (x <= upper)]
                                         for x, p in factors] + [[lower, 0, upper]]))
        coarse = combine(factors, knots)
        refined = np.sort(np.concatenate([knots, (knots[1:]+knots[:-1])/2]))
        fine = combine(factors, refined)
        dq = float(np.max(np.abs(np.array(fine['q05_q50_q95'])-coarse['q05_q50_q95'])))
        dc = abs(fine['probability_negative']-coarse['probability_negative'])
        results[group] = dict(events=len(names), common_support=[float(lower), float(upper)],
                              refined_knots=len(refined), result=fine,
                              quantile_refinement_change=dq, CDF_refinement_change=dc,
                              numerical_pass=bool(dq < 1e-4 and dc < 1e-5 and
                                                  max(fine['edge_density_relative_to_peak']) < 1e-6))
    baseline = json.loads((ROOT / 'data/derived/gw-mdr-v1/baseline.json').read_text())['result']
    old = results['old43']['result']
    old_match = bool(np.max(np.abs(np.array(old['q05_q50_q95'])-baseline['q05_q50_q95'])) < 1e-4
                     and abs(old['probability_negative']-baseline['probability_negative']) < 1e-5)
    all_result = results['all83']['result']
    reference_match = bool(abs(all_result['q05_q50_q95'][0]+.96) < .02
                           and abs(all_result['q05_q50_q95'][2]-.42) < .02
                           and abs(all_result['probability_negative']-.717) < .005)
    normalization_pass = all(abs(r['integral']-1) <= .01 for r in audit.values())
    passed = old_match and reference_match and normalization_pass and all(r['numerical_pass'] for r in results.values())
    return dict(source_sha256=sha, membership_sha256=hashlib.sha256(membership_bytes).hexdigest(),
                scope_sha256=hashlib.sha256(SCOPE.read_bytes()).hexdigest(),
                A0_unit='1e-21 peV^2', groups=results, member_audit=audit,
                gaussian_control_error=controls(), old_baseline_match=old_match,
                cumulative_reference_match=reference_match, normalization_pass=normalization_pass,
                status='CONDITIONAL_RELEASE_COMPARISON_PASS' if passed else 'QUALIFICATION_FAILURE',
                independent_calibration_verification=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = calculate()
    target = DEST / 'comparison.json'
    if args.check:
        assert json.loads(target.read_text()) == result
        print('Exact comparison replay PASS')
    else:
        assert not target.exists(), 'Use --check for existing output'
        target.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'member_audit'}, indent=2))


if __name__ == '__main__':
    main()
