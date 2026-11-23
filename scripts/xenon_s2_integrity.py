"""Validate response orientation, units, and a fixed published ROI; no physics fit."""
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import gamma


def numeric(path):
    with path.open() as stream:
        reader = csv.DictReader(stream)
        names = reader.fieldnames
        rows = list(reader)
    return names, np.array([[float(row[name]) for name in names] for row in rows])


def main():
    root = Path('data/raw/xenon-s2-release-v1')
    for receipt in json.loads((root/'receipts.json').read_text()):
        assert hashlib.sha256((root/receipt['name']).read_bytes()).hexdigest() == receipt['sha256']
    names, response = numeric(root/'s2_response_er.csv')
    bin_names, bins = numeric(root/'s2_binning_info.csv')
    assert names[:3] == ['energy_kev', 'energy_bin_start_kev', 'energy_bin_end_kev']
    assert bin_names[:3] == ['s2_bin_number', 'start_pe', 'end_pe']
    matrix = response[:, 3:]
    assert names[3:] == [f's2_bin_{int(i):03d}' for i in bins[:, 0]]
    assert np.isfinite(response).all() and np.isfinite(bins).all()
    assert (matrix >= 0).all() and (matrix.sum(axis=1) <= 1.00001).all()
    assert (np.diff(response[:, 0]) > 0).all()
    assert (response[:, 1] < response[:, 0]).all() and (response[:, 0] < response[:, 2]).all()
    assert np.allclose(bins[:-1, 2], bins[1:, 1], atol=1e-6, rtol=0)
    widths = response[:, 2]-response[:, 1]
    # Unit input rate, solely to check exposure and matrix orientation.
    folded = 356770.*(widths @ matrix)
    loop = sum(356770.*widths[i]*matrix[i] for i in range(len(matrix)))
    assert np.allclose(folded, loop, rtol=1e-12, atol=1e-9)
    events = {}
    for name in ('events_after_cuts.csv', 'events_after_cuts_training.csv'):
        with (root/name).open() as stream:
            records = list(csv.DictReader(stream))
        areas = np.array([float(row['s2_area_pe']) for row in records])
        assert np.isfinite(areas).all() and ((areas >= 90) & (areas <= 3000)).all()
        events[name] = dict(total=len(areas),
            published_roi_count=int(((areas >= 165.3) & (areas < 271.7)).sum()))
    count = events['events_after_cuts.csv']['published_roi_count']
    out = Path('data/derived/xenon-s2-integrity-v1')
    out.mkdir(exist_ok=False)
    report = dict(scope='Release integrity and counts, not a calibrated physical exclusion',
        matrix_shape=list(matrix.shape), energy_nodes_kev=[float(response[0, 0]), float(response[-1, 0])],
        maximum_selection_probability=float(matrix.sum(axis=1).max()),
        synthetic_unit_rate_selected_events=float(folded.sum()),
        events=events, fixed_published_roi_pe=[165.3, 271.7],
        no_background_subtraction_90_upper_selected_mean=float(gamma.ppf(.9, count+1)),
        caveat='Selected-count bound only; signal normalization uncertainty not propagated',
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
