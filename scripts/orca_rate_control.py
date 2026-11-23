"""No-oscillation ORCA rate diagnostic with pinned Honda interpolation."""
import hashlib
import io
import json
from pathlib import Path
import re

import numpy as np
from scipy.interpolate import RegularGridInterpolator
import scipy
import uproot


class HondaFlux:
    def __init__(self, text):
        blocks = re.split(r'(?=average flux)', text.strip())
        rows = []
        for block in filter(str.strip, blocks):
            lines = block.splitlines()
            match = re.fullmatch(r'average flux in \[cosZ =\s*([-\d.]+) --\s*([-\d.]+), phi_Az =\s*0 -- 360\]', lines[0])
            if not match or 'NuMu       NuMubar    NuE        NuEbar' not in lines[1]:
                raise ValueError('Unsupported Honda header')
            lo, hi = map(float, match.groups())
            values = np.loadtxt(io.StringIO('\n'.join(lines[2:])))
            if values.ndim != 2 or values.shape[1] != 5 or not np.all(np.isfinite(values)) or np.any(values <= 0):
                raise ValueError('Invalid flux values')
            rows.append((lo, hi, values))
        rows.sort(key=lambda r: r[0])
        assert len(rows) == 20
        edges = np.array([[r[0], r[1]] for r in rows])
        np.testing.assert_allclose(edges[:, 0], np.linspace(-1, .9, 20), atol=1e-14)
        np.testing.assert_allclose(edges[:, 1], np.linspace(-.9, 1, 20), atol=1e-14)
        self.centers = edges.mean(axis=1)
        self.energies = rows[0][2][:, 0]
        assert np.all(np.diff(self.energies) > 0)
        for row in rows:
            np.testing.assert_array_equal(row[2][:, 0], self.energies)
        self.values = np.stack([r[2][:, 1:] for r in rows])
        # NuFlux _makerange regularizes rounded printed log-energy coordinates.
        self.log_energy = np.linspace(np.log10(self.energies[0]), np.log10(self.energies[-1]), len(self.energies))
        self.interpolators = {pdg: RegularGridInterpolator((self.centers, self.log_energy),
            np.log10(self.values[:, :, j])) for j, pdg in enumerate([14, -14, 12, -12])}

    def flux(self, pdg, energy, cosine):
        energy, cosine = np.broadcast_arrays(energy, cosine)
        if np.any(~np.isfinite(energy)) or np.any(energy <= 0) or np.any(~np.isfinite(cosine)) or np.any(np.abs(cosine) > 1):
            raise ValueError('Invalid physical coordinates')
        points = np.column_stack([np.clip(cosine.ravel(), self.centers[0], self.centers[-1]),
                                  np.clip(np.log10(energy.ravel()), self.log_energy[0], self.log_energy[-1])])
        return (10 ** self.interpolators[pdg](points)).reshape(energy.shape)


def main():
    flux_path = Path('data/raw/orca-flux-mirror-v1/frj-nu-20-01-000.d')
    root = Path('data/raw/orca-release-v1/ORCA6_433kt-y_opendata_v0.5.root')
    inputs = {str(flux_path): 'e9397af19d58514600e646b14c6449ac2bdea972476dda6d288db375b52131fa',
              str(root): '79453657367c8b8582f6ec384837e6d0ac3ce62fc45378984d4d6d33c58441c3'}
    for name, expected in inputs.items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == expected
    flux = HondaFlux(flux_path.read_text())
    with uproot.open(root) as f:
        a = f['binned_nu_response'].arrays(library='np')
        mu = f['binned_muon'].arrays(library='np')
        data = f['binned_data'].arrays(library='np')
    weights = np.zeros(len(a['W']))
    for sign in [1, -1]:
        same_sign = np.sign(a['Pdg']) == sign
        eflux = flux.flux(12 * sign, a['E_true_bin_center'], a['Ct_true_bin_center'])
        mflux = flux.flux(14 * sign, a['E_true_bin_center'], a['Ct_true_bin_center'])
        weights[same_sign & ~a['IsCC']] = (eflux + mflux)[same_sign & ~a['IsCC']]
        for pdg, values in [(12, eflux), (14, mflux)]:
            mask = (a['Pdg'] == pdg * sign) & a['IsCC']
            weights[mask] = values[mask]
    assert np.all(weights[a['IsCC'] & (np.abs(a['Pdg']) == 16)] == 0)
    prediction = np.zeros((3, 15, 20))
    variance = np.zeros_like(prediction)
    np.add.at(prediction, (a['AnaClass'] - 1, a['E_reco_bin'] - 1, a['Ct_reco_bin'] - 1), a['W'] * weights)
    np.add.at(variance, (a['AnaClass'] - 1, a['E_reco_bin'] - 1, a['Ct_reco_bin'] - 1), a['WE'] * weights ** 2)
    np.add.at(prediction, (mu['AnaClass'] - 1, mu['E_reco_bin'] - 1, mu['Ct_reco_bin'] - 1), mu['W'])
    np.add.at(variance, (mu['AnaClass'] - 1, mu['E_reco_bin'] - 1, mu['Ct_reco_bin'] - 1), mu['WE'])
    observed = np.zeros_like(prediction)
    np.add.at(observed, (data['AnaClass'] - 1, data['E_reco_bin'] - 1, data['Ct_reco_bin'] - 1), data['W'])
    selection = np.zeros_like(prediction, dtype=bool)
    selection[:, :, :10] = True
    selection[[0, 2], 14, :] = False
    assert observed[~selection].sum() == 0
    assert np.all(np.isfinite(prediction)) and np.all(prediction >= 0)
    report = dict(inputs=inputs, runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        versions=dict(numpy=np.__version__, scipy=scipy.__version__, uproot=uproot.__version__),
        scope='Nominal no-oscillation control; no fit, likelihood, significance or standard-oscillation reproduction',
        extra_time_factor=1, free_normalization_fit=False,
        flux_shape=list(flux.values.shape), selected_bins=int(selection.sum()),
        prediction_by_class=[float(prediction[i][selection[i]].sum()) for i in range(3)],
        observed_by_class=[float(observed[i][selection[i]].sum()) for i in range(3)],
        mc_variance_sum_by_class=[float(variance[i][selection[i]].sum()) for i in range(3)])
    out = Path('data/derived/orca-rate-control-v1')
    out.mkdir(exist_ok=False)
    np.savez_compressed(out / 'bins.npz', prediction=prediction, mc_variance=variance, observed=observed, selection=selection)
    report['bins_sha256'] = hashlib.sha256((out / 'bins.npz').read_bytes()).hexdigest()
    (out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
