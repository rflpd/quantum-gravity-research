"""Fixed-ratio orientation sensitivity and scalar calibration degeneracy."""
import argparse
import json
from pathlib import Path

import h5py
import numpy as np
from scipy.integrate import quad

from gw170817_distance_audit import RAW
from gw170817_ratio_pilot import calculate, em_density

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/gw170817-distance-v1/sensitivity.json'


def calculate_sensitivity():
    pilot = calculate()
    with h5py.File(RAW / 'gw_and_skyloc_posteriors.hdf', 'r') as f:
        d = f['samples/distance'][:]
        inc = f['samples/inclination'][:]
    em, _, _ = em_density()
    prior_ratio = 2/(np.pi*np.sin(inc))
    assert np.isfinite(prior_ratio).all()
    assert abs(quad(lambda i: np.sin(i)/2, 0, np.pi)[0]-1) < 1e-12
    assert abs(quad(lambda i: (np.sin(i)/2)*2/(np.pi*np.sin(i)),
                    0, np.pi)[0]-1) < 1e-12
    output = {}
    for name, orientation in [('isotropic', np.ones_like(d)),
                              ('uniform_angle', prior_ratio)]:
        rows = []
        weights = []
        for r in [.6, .8, 1., 1.2]:
            w = em(d/r)/r/d**2 * orientation
            assert np.isfinite(w).all() and np.all(w >= 0)
            weights.append(w)
            sorted_w = np.sort(w)
            rows.append(dict(R=r, mean_weight=float(w.mean()),
                             concentration_count=float(w.sum()**2/(w@w)),
                             largest_weight_fraction=float(w.max()/w.sum()),
                             top100_weight_fraction=float(sorted_w[-100:].sum()/w.sum())))
        reference = rows[2]['mean_weight']
        for j,row in enumerate(rows):
            row['relative_to_R1'] = row.pop('mean_weight')/reference
            if name == 'isotropic':
                assert abs(row['relative_to_R1']-pilot['rows'][j]['relative_to_R1']) < 1e-14
        output[name] = rows

    # h_model = c*A/(R*d): only R/c appears in the nominal distance likelihood.
    def effective_ratio(R, c):
        return R/c

    calibration_errors = []
    for R,c,scale in [(.6,.9,2.), (1.,1.,.3), (1.2,1.1,5.)]:
        a, b = effective_ratio(R,c), effective_ratio(scale*R,scale*c)
        w1 = em(d/a)/a/d**2
        w2 = em(d/b)/b/d**2
        calibration_errors.append(float(np.max(np.abs(w1-w2))/np.max(w1)))
    assert max(calibration_errors) < 1e-12
    jacobian = np.array([[1.,-1.]])
    assert np.linalg.matrix_rank(jacobian) == 1
    assert np.array_equal(jacobian@np.ones(2), np.zeros(1))
    return dict(source_sha256=pilot['source_sha256'], results=output,
                calibration=dict(convention='h_model=c*A/(R*d)',
                                 measurable_combination='R/c',
                                 log_distance_jacobian_logR_logc=jacobian.tolist(),
                                 rank=1, null_direction=[1,1],
                                 maximum_weight_invariance_relative_error=max(calibration_errors),
                                 scope='Common scalar amplitude factor only; not frequency-dependent detector calibration'),
                warnings=['Sensitivity exercise, not a calibrated detection test',
                          'Uniform angle prior is a deliberate alternative, not astrophysical evidence',
                          'Concentration counts do not measure independent MCMC ESS',
                          'Flat-angle reweighting is singular at endpoints; finite-sample tails remain uncertain',
                          'Figure mismatch and missing calibration model remain unresolved'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = calculate_sensitivity()
    if args.check:
        assert json.loads(OUT.read_text()) == result
        print('Exact sensitivity replay PASS')
    else:
        OUT.write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
