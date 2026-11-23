"""Test radial (m,omega) conjugation, not fixed-m waveform symmetry."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from pybhpt.radial import RadialTeukolsky


def main():
    r = np.linspace(2.2, 3.55, 51)
    values = []
    for seed in (1.8, 1.9, 2.):
        pos = RadialTeukolsky(-2, 2, -2, .7, .5, np.array([seed]))
        pos.solve(method='MST', bc='In')
        initial = np.conj([pos.radialsolutions('In')[0], pos.radialderivatives('In')[0]])
        lam = pos.eigenvalue

        def rhs(x, state):
            delta = x*x-2*x+.49
            k = -.5*(x*x+.49)-1.4
            potential = (k*k+4j*(x-1)*k)/delta+4j*x-lam
            return [state[1], (2*(x-1)*state[1]-potential*state[0])/delta]

        result = solve_ivp(rhs, (seed, 3.6), initial, method='DOP853', rtol=1e-12,
                           atol=1e-15, max_step=.02, dense_output=True)
        assert result.success
        values.append(result.sol(r))
    reference = values[0]
    changes = [float(np.max(abs(v-reference))/np.max(abs(reference))) for v in values]
    native = RadialTeukolsky(-2, 2, 2, .7, -.5, np.r_[1.8, r])
    native.solve(method='GSN')
    native_in = np.array([native.radialsolutions('In')[1:], native.radialderivatives('In')[1:]])
    error = float(np.max(abs(native_in-reference))/np.max(abs(reference)))
    up, dup = native.radialsolutions('Up')[1:], native.radialderivatives('Up')[1:]
    w = (reference[0]*dup-up*reference[1])/(r*r-2*r+.49)
    w_error = float(np.max(abs(w/w[0]-1)))
    assert max(changes+[error, w_error]) < 1e-8
    out = Path('data/derived/direct-wave-negative-symmetry-v1')
    out.mkdir(exist_ok=False)
    np.savez(out/'solutions.npz', r=r, continued=np.array(values), native_gsn=native_in, wronskian=w)
    report = dict(scope='Radial simultaneous m/omega reversal control, not fixed-m waveform reflection',
                  seed_changes=changes, native_gsn_relative_error=error, wronskian_variation=w_error,
                  eigenvalue_difference=float(abs(lam-native.eigenvalue)),
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  arrays_sha256=hashlib.sha256((out/'solutions.npz').read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
