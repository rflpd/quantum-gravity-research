"""Essick2021 Eq13 transcription diagnostic, not certified campaign variance."""
import argparse
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np

from gw_population_control import ROOT, RAW, PARAMS, DRAW, density
from gw_selection_audit import detection


def moment(w, ratio, generated):
    w, ratio = np.asarray(w, dtype=np.longdouble), np.asarray(ratio, dtype=np.longdouble)
    m = len(w)
    assert m > 1 and generated >= m and np.all(w >= 0) and np.all(ratio >= 0)
    mean = np.sum(w*ratio)/generated
    variance = np.sum(w*(m/generated*ratio-mean)**2)/(m*(m-1))
    return mean, variance


def run(verify=False):
    for w, r in [([1,1,1],[2,3,4]), ([.5,2,1],[2,0,4]), ([1,1,1],[2,2,2])]:
        mean, var = moment(w, r, 100)
        w, r = np.array(w), np.array(r)
        m = len(w)
        expanded = ((m/100)**2*np.sum(w*r*r)-2*m/100*mean*np.sum(w*r)+mean**2*np.sum(w))/(m*(m-1))
        assert np.isclose(var, expanded, rtol=1e-12, atol=1e-18)
    out = ROOT/'data/derived/gw-mixture-moment-v1/result.json'
    if out.exists() and not verify:
        raise RuntimeError('Immutable result exists')
    receipt = json.loads((ROOT/'data/derived/gw-selection-v1/receipt.json').read_text())
    baseline = json.loads((ROOT/'data/derived/gw-population-control-v1/result.json').read_text())
    path = RAW/receipt['source']['key']
    with path.open('rb') as f:
        sha = hashlib.file_digest(f, 'sha256').hexdigest()
    assert sha == receipt['sha256']
    weights, ratios = [], []
    with h5py.File(path, 'r') as h:
        ds = h['events']
        searches = [s.decode() if isinstance(s, bytes) else str(s) for s in h.attrs['searches']]
        fars = [s+'_far' for s in searches]
        snr = 'semianalytic_observed_phase_maximized_snr_net'
        for start in range(0, len(ds), 32768):
            rows = ds.fields(PARAMS+[DRAW, 'weights', snr]+fars)[start:start+32768]
            selected = detection(rows[snr], np.array([rows[n] for n in fars]))
            p, support, _ = density(rows)
            r = np.zeros(len(rows), dtype=np.longdouble)
            r[support] = p[support].astype(np.longdouble)*np.exp(-rows[DRAW][support].astype(np.longdouble))
            weights.append(rows['weights'][selected])
            ratios.append(r[selected])
        generated = float(h.attrs['total_generated'])
    w, r = np.concatenate(weights), np.concatenate(ratios)
    mean, var = moment(w, r, generated)
    m = len(w)
    w = w.astype(np.longdouble)
    expanded = ((m/generated)**2*np.sum(w*r*r)-2*m/generated*mean*np.sum(w*r)+mean**2*np.sum(w))/(m*(m-1))
    assert np.isclose(var, expanded, rtol=1e-12)
    assert np.isclose(mean, baseline['selection_estimate'], rtol=1e-12)
    result = dict(status='EQ13_TRANSCRIPTION_DIAGNOSTIC_NOT_CALIBRATED_VARIANCE',
                  all_selected_rows=m, zero_target_selected_rows=int(np.sum(r == 0)),
                  mean=float(mean), variance_expression=float(var),
                  expression_relative_sigma=float(np.sqrt(var)/mean),
                  expression_neff=float(mean**2/var),
                  squared_weight_concentration_ess=baseline['concentration_ess_not_calibrated_variance'],
                  expanded_expression_relative_error=float(abs(expanded/var-1)),
                  source_sha256=sha,
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  release_applicability_verified=False, empirical_coverage_verified=False)
    if verify:
        assert json.loads(out.read_text()) == result
        print('Exact mixture-moment replay passed; three algebra fixtures passed.')
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps(result, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    run(parser.parse_args().verify)
