"""Validate released ER arrays without fitting a new physics model."""
import hashlib
import json
from pathlib import Path

import numpy as np


def main():
    root = Path('data/raw/xenon-er-release-v1')
    inventory = json.loads((root/'inventory.json').read_text())
    for item in inventory['files']:
        payload = (root/'extracted'/item['name']).read_bytes()
        assert len(payload) == item['bytes']
        assert hashlib.sha256(payload).hexdigest() == item['sha256']
    base = root/'extracted/zenodo'
    events = np.loadtxt(base/'data_unbinned_1to30kev.txt')
    assert events.shape == (433,) and np.isfinite(events).all()
    assert ((events >= 1) & (events <= 30)).all()
    arrays = {}
    for name in ('efficiency', 'bkg_model'):
        data = np.loadtxt(base/(name+'.txt'))
        assert data.ndim == 2 and data.shape[1] == 2
        assert np.isfinite(data).all() and (np.diff(data[:, 0]) > 0).all()
        assert (data[:, 1] >= 0).all()
        if name == 'efficiency':
            assert (data[:, 1] <= 1).all()
        arrays[name] = dict(rows=len(data), energy_min_kev=float(data[0, 0]),
                            energy_max_kev=float(data[-1, 0]),
                            value_min=float(data[:, 1].min()), value_max=float(data[:, 1].max()))
    out = Path('data/derived/xenon-er-integrity-v1')
    out.mkdir(exist_ok=False)
    report = dict(events=len(events), minimum_kev=float(events.min()), maximum_kev=float(events.max()),
                  arrays=arrays, all_inventory_hashes_match=True,
                  scope='2022 release integrity only; no likelihood or 2026 calibration reproduction',
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
