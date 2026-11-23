"""Trace frozen-control importance weights without trimming or refitting."""
import argparse
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np
from scipy.special import logsumexp

from gw_population_control import ROOT, RAW, PARAMS, DRAW, density
from gw_selection_audit import detection


def run(verify=False):
    out = ROOT/'data/derived/gw-population-leverage-v1/result.json'
    if out.exists() and not verify:
        raise RuntimeError('Immutable result exists')
    baseline_path = ROOT/'data/derived/gw-population-control-v1/result.json'
    baseline = json.loads(baseline_path.read_text())
    receipt = json.loads((ROOT/'data/derived/gw-selection-v1/receipt.json').read_text())
    path = RAW/receipt['source']['key']
    with path.open('rb') as f:
        sha = hashlib.file_digest(f, 'sha256').hexdigest()
    assert sha == baseline['source_sha256'] == receipt['sha256']
    parts = []
    snr = 'semianalytic_observed_phase_maximized_snr_net'
    with h5py.File(path, 'r') as h:
        ds = h['events']
        searches = [s.decode() if isinstance(s, bytes) else str(s) for s in h.attrs['searches']]
        fars = [s+'_far' for s in searches]
        fields = PARAMS+[DRAW, 'weights', snr, 'time_geocenter']+fars
        for start in range(0, len(ds), 32768):
            r = ds.fields(fields)[start:start+32768]
            p, support, _ = density(r)
            fa = np.array([r[n] for n in fars])
            mask = support & detection(r[snr], fa) & (r['weights'] > 0)
            ids = np.flatnonzero(mask)
            rows = r[mask]
            lr = np.log(p[mask])-rows[DRAW]
            # Branch labels are detection criteria, not an inferred GPS run mapping.
            branch = (rows[snr] > 10).astype(int) + 2*np.any(fa[:, mask] < .25, axis=0)
            parts.append((ids+start, rows, lr, branch))
        idx = np.concatenate([v[0] for v in parts])
        rows = np.concatenate([v[1] for v in parts])
        ratio = np.concatenate([v[2] for v in parts])
        branch = np.concatenate([v[3] for v in parts])
        lw = ratio + np.log(rows['weights'])
        total = logsumexp(lw)
        frac = np.exp(lw-total)
        order = np.argsort(-lw, kind='stable')
        assert len(rows) == baseline['counts']['selected_support']
        assert np.isclose(np.exp(total)/h.attrs['total_generated'], baseline['selection_estimate'], rtol=1e-12)
        assert np.isclose(frac[order[0]], baseline['largest_selected_weight_fraction'], rtol=1e-12)
        tops = []
        for i in order[:20]:
            raw = ds[int(idx[i])]
            # Independent scalar target formula and raw-row lookup, long-double ratio.
            p = np.longdouble(2)/70**2/np.longdouble('.49')
            for s in (1, 2):
                p *= np.sin(np.longdouble(raw[f'spin{s}_polar_angle']))/(4*np.longdouble(np.pi)*np.longdouble('.8'))
            value = np.longdouble(raw['weights'])*p*np.exp(-np.longdouble(raw[DRAW]))
            assert abs(float(np.log(value))-lw[i]) < 1e-12
            tops.append(dict(row_index_zero_based=int(idx[i]), fraction=float(frac[i]),
                             mixture_weight=float(raw['weights']), log_target_over_draw=float(ratio[i]),
                             detection_branch=int(branch[i]), gps_time=float(raw['time_geocenter']),
                             passing_far_searches=[n for n in fars if raw[n] < .25],
                             parameters={n:float(raw[n]) for n in PARAMS}))
    def group(mask):
        return dict(count=int(mask.sum()), contribution_fraction=float(frac[mask].sum()),
                    squared_weight_fraction=float(np.sum(frac[mask]**2)/np.sum(frac**2)))
    edges = [.01, .02, .05, .1, .2, .5]
    bins = {}
    for j, (lo, hi) in enumerate(zip(edges[:-1], edges[1:])):
        m = (rows['redshift'] >= lo) & (rows['redshift'] < hi if j < len(edges)-2 else rows['redshift'] <= hi)
        bins[f'{lo}:{hi}'] = group(m)
    assert np.isclose(sum(v['contribution_fraction'] for v in bins.values()), 1.)
    result = dict(status='FROZEN_CONTROL_LEVERAGE_DIAGNOSTIC_NOT_DISCOVERY',
                  source_sha256=sha, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  baseline_sha256=hashlib.sha256(baseline_path.read_bytes()).hexdigest(),
                  selected_count=len(rows),
                  top_fraction={str(n):float(frac[order[:n]].sum()) for n in (1, 10, 100, 1000)},
                  detection_branches={name:group(branch == value) for name, value in [('snr_only',1), ('far_only',2), ('both',3)]},
                  redshift_bins=bins,
                  mixture_weight_quantiles=np.quantile(rows['weights'], [0,.5,.9,.99,1]).tolist(),
                  log_density_ratio_quantiles=np.quantile(ratio, [0,.5,.9,.99,1]).tolist(),
                  top_rows=tops, top20_independent_scalar_raw_row_checks_passed=True,
                  weights_clipped=False, calibrated_variance_estimated=False)
    if verify:
        assert json.loads(out.read_text()) == result
        print('Exact leverage replay passed; top20 raw-row scalar checks passed.')
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k != 'top_rows'}, indent=2))
        print('TOP_ROW', json.dumps(tops[0]))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--verify', action='store_true')
    run(p.parse_args().verify)
