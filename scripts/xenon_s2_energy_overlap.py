"""Fixed-ROI response overlap with the published atomic calculation's energy range."""
import hashlib
import json
from pathlib import Path

import numpy as np

from xenon_s2_integrity import numeric


def main():
    root = Path('data/raw/xenon-s2-release-v1')
    for item in json.loads((root/'receipts.json').read_text()):
        assert hashlib.sha256((root/item['name']).read_bytes()).hexdigest() == item['sha256']
    _, response = numeric(root/'s2_response_er.csv')
    _, bins = numeric(root/'s2_binning_info.csv')
    energy, start, end = response[:, :3].T
    matrix = response[:, 3:]
    low, high = 165.3, 271.7
    # Both are explicitly approximate ways to handle the published S2 bins.
    fractions = np.maximum(0, np.minimum(high, bins[:, 2])-np.maximum(low, bins[:, 1]))/(bins[:, 2]-bins[:, 1])
    centers = (bins[:, 4] >= low) & (bins[:, 4] <= high)
    acceptance = matrix @ fractions
    center_acceptance = matrix[:, centers].sum(axis=1)
    assert (acceptance >= 0).all() and (acceptance <= matrix.sum(axis=1)+1e-12).all()
    rows = []
    for spectrum in ('flat_diagnostic', 'inverse_energy_diagnostic'):
        rates = np.ones_like(energy) if spectrum.startswith('flat') else 1/energy
        # Clip endpoint bins to the actual energy-node support, not an extrapolation.
        width = np.maximum(0, np.minimum(end, 10)-np.maximum(start, .05))
        supported_width = np.maximum(0, np.minimum(end, 10)-np.maximum(start, 1.))
        weight = rates*width*acceptance
        supported = rates*supported_width*acceptance
        total = weight.sum()
        rows.append(dict(spectrum=spectrum, fraction_from_1_to_10_kev=float(supported.sum()/total),
            integrated_response=float(total),
            center_mask_fraction_from_1_to_10_kev=float((rates*supported_width*center_acceptance).sum()/(rates*width*center_acceptance).sum())))
    out = Path('data/derived/xenon-s2-energy-overlap-v1')
    out.mkdir(exist_ok=False)
    table = np.column_stack((energy, acceptance, center_acceptance, matrix.sum(axis=1)))
    np.savetxt(out/'acceptance.csv', table, delimiter=',',
        header='energy_kev,roi_overlap_acceptance,roi_center_acceptance,full_s2_acceptance', comments='')
    report = dict(scope='Response/domain gate; diagnostic spectra are not physical collapse models',
        roi_pe=[low, high], peak_roi_energy_kev=float(energy[np.argmax(acceptance)]),
        maximum_roi_acceptance=float(acceptance.max()), diagnostics=rows,
        atomic_source='https://arxiv.org/abs/2608.07205v1',
        caveats=['No energy-interpolated response; coarse released nodes only.',
                 'Fractional S2 edge weights assume locally uniform within-bin density.',
                 '1-100keV is the evaluated regime, not a proven strict mathematical cutoff.',
                 'An ER response assumes deposited energy; photon containment remains to be checked.'],
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
