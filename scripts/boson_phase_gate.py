"""One fixed author-model example; software consistency, not a detection."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import zipfile

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[1]


def project_phase(grid, target, scale):
    """Fit phase offset, carrier and logarithmic chirp amplitude at fixed scale."""
    design = np.column_stack((np.ones(len(grid)), grid, np.log1p(grid/scale)))
    coeff = np.linalg.lstsq(design, target, rcond=None)[0]
    return target-design@coeff, coeff


def main():
    wheel = ROOT/'data/raw/boson-chirp-sources-v1/superrad-0.3.0-py3-none-any.whl'
    digest = hashlib.sha256(wheel.read_bytes()).hexdigest()
    if digest != 'be93cc8d31d9784741e7a8857ddca456d9b09c715ed14a52f4877fb5268be962':
        raise ValueError('Source hash mismatch')
    with tempfile.TemporaryDirectory(prefix='boson-phase-') as tmp:
        with zipfile.ZipFile(wheel) as archive:
            for name in archive.namelist():
                if not name.startswith('superrad/') or name.endswith('/'):
                    continue
                target = Path(tmp)/name
                if not target.resolve().is_relative_to(Path(tmp).resolve()):
                    raise ValueError('Unsafe archive path')
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(archive.read(name))
        sys.path.insert(0, tmp)
        from superrad.ultralight_boson import UltralightBoson
        w = UltralightBoson(spin=1).make_waveform(60., 0.7, 0.15,
                                                units='physical+alpha')
        tau = float(w.gw_time())
        times = np.array([0., 1., 3.])*tau
        u = 1+times/tau
        f0, a, b = np.linalg.solve(np.column_stack((np.ones(3), 1/u, 1/u**2)),
                                    w.freq_gw(times))
        x = np.linspace(0, 1, 1001)
        phase = w.phase_gw(x*tau)
        analytic = 2*np.pi*tau*(f0*x+a*np.log1p(x)+b*x/(1+x))
        residual = phase-analytic
        freq_residual = w.freq_gw(x*tau)-(f0+a/(1+x)+b/(1+x)**2)
        quadrature = []
        for end in (0.1, 0.5, 1.):
            value, err = quad(lambda y: float(w.freq_gw(y*tau))-f0, 0, end,
                              epsabs=1e-10, epsrel=1e-10)
            actual = float(w.phase_gw(end*tau))-2*np.pi*tau*f0*end
            quadrature.append(dict(x=end, phase_minus_integral_rad=
                                   actual-2*np.pi*tau*value,
                                   quadrature_error_rad=2*np.pi*tau*err))
        # Remove the common carrier before projecting onto nuisance parameters.
        target = 2*np.pi*tau*(a*np.log1p(x)+b*x/(1+x))

        def fit(scale, grid=x, y=target):
            return project_phase(grid, y, scale)

        opt = minimize_scalar(lambda s: np.mean(fit(s)[0]**2),
                              bounds=(0.5, 1.5), method='bounded',
                              options={'xatol': 1e-12})
        rem, coeff = fit(opt.x)
        held_x = (np.arange(1000)+0.5)/1000
        held_target = 2*np.pi*tau*(a*np.log1p(held_x)+b*held_x/(1+held_x))
        held_rem = held_target-np.column_stack((np.ones(1000), held_x,
                                                np.log1p(held_x/opt.x)))@coeff
        result = dict(wheel_sha256=digest, input=dict(M_solar=60, spin=0.7, alpha=0.15),
                      tau_seconds=tau, azimuthal_mode=int(w.azimuthal_num()),
                      final_mass_solar=float(w.mass_bh_final()),
                      cloud_mass_solar=float(w.mass_cloud(0)),
                      f0_Hz=float(f0), a_Hz=float(a), b_Hz=float(b),
                      max_frequency_residual_Hz=float(np.max(abs(freq_residual))),
                      max_phase_residual_rad=float(np.max(abs(residual))),
                      quadrature=quadrature,
                      unfitted_quadratic_phase_at_tau_rad=float(np.pi*tau*b),
                      nuisance_fit=dict(success=bool(opt.success), scale=float(opt.x),
                                        rms_rad=float(np.sqrt(np.mean(rem**2))),
                                        max_abs_rad=float(np.max(abs(rem))),
                                        interleaved_rms_rad=float(np.sqrt(np.mean(held_rem**2)))),
                      scope='Uniform phase residual, not detector-weighted likelihood or detectability')
    out = ROOT/'data/derived/boson-phase-gate-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
