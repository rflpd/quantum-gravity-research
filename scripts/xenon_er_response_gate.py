"""Check the released measured-space background normalization; no new-signal fit."""
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request

import numpy as np
from scipy.integrate import simpson


def main():
    out = Path('data/derived/xenon-er-response-gate-v1')
    out.mkdir(exist_ok=False)
    url = 'https://arxiv.org/pdf/2207.11330v2'
    with urllib.request.urlopen(url, timeout=40) as response:
        payload = response.read(8000001)
    assert len(payload) <= 8000000 and payload.startswith(b'%PDF-')
    paper = out/'methods2022v2.pdf'
    paper.write_bytes(payload)
    subprocess.run(['pdftotext', '-layout', str(paper), str(out/'methods.txt')],
                   check=True, timeout=30)
    root = Path('data/raw/xenon-er-release-v1')
    inventory = json.loads((root/'inventory.json').read_text())
    for item in inventory['files']:
        assert hashlib.sha256((root/'extracted'/item['name']).read_bytes()).hexdigest() == item['sha256']
    base = root/'extracted/zenodo'
    events = np.loadtxt(base/'data_unbinned_1to30kev.txt')
    background = np.loadtxt(base/'bkg_model.txt')
    efficiency = np.loadtxt(base/'efficiency.txt')
    # Fixed diagnostic window avoids extending either released energy grid.
    low, high, exposure = 1., 29.8, 1.16
    assert background[0, 0] <= low < high <= background[-1, 0]
    assert efficiency[0, 0] <= low < high <= efficiency[-1, 0]
    grid = np.unique(np.concatenate(([low, high],
        background[(background[:, 0] > low) & (background[:, 0] < high), 0],
        efficiency[(efficiency[:, 0] > low) & (efficiency[:, 0] < high), 0])))
    b = np.interp(grid, background[:, 0], background[:, 1])
    e = np.interp(grid, efficiency[:, 0], efficiency[:, 1])
    nominal = exposure * np.trapezoid(b, grid)
    # Exact segment integration of the product of two piecewise-linear curves.
    mids = (grid[:-1]+grid[1:])/2
    midpoint_product = np.interp(mids, grid, b)*np.interp(mids, grid, e)
    doubled = exposure*np.sum(np.diff(grid)*(b[:-1]*e[:-1]+4*midpoint_product+b[1:]*e[1:])/6)
    dense = np.linspace(low, high, 100001)
    crosscheck = exposure*simpson(np.interp(dense, grid, b), x=dense)
    assert abs(nominal-crosscheck) < .001
    assert 0 < doubled < nominal
    report = dict(scope='Measured-space normalization diagnostic, not fitted significance',
        source_url=url, source_sha256=hashlib.sha256(payload).hexdigest(),
        exposure_tonne_year=exposure, window_kev=[low, high],
        window_reason='Round upper endpoint inside both published grids; no optimization',
        observed_events=int(((events >= low) & (events <= high)).sum()),
        nominal_background_events=float(nominal),
        dense_integration_crosscheck=float(crosscheck),
        incorrectly_efficiency_multiplied_events=float(doubled),
        status='Do not multiply released measured-space background by efficiency again',
        missing=['Energy-dependent skew-Gaussian response parameters and uncertainties',
                 'Numerical efficiency uncertainty model', 'Component background templates and covariance'],
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
