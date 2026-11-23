"""Inspect cached author templates as data, without executing author code."""
import hashlib
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.io import loadmat

from scripts.direct_wave_plunge import constants


def main():
    archive_path = Path('data/raw/direct-wave-author-release-v1/GW250114_horizon_signatures.zip')
    receipt = json.loads(archive_path.with_name('receipt.json').read_text())
    assert hashlib.sha256(archive_path.read_bytes()).hexdigest() == receipt['sha256']
    prefix = 'GW250114_horizon_signatures/fig_3_10_11/'
    names = ('time.dat', 'phase.mat', 'phase_noscreening.mat', 'omegaG.mat')
    with ZipFile(archive_path) as archive:
        payloads = {n: archive.read(prefix+n) for n in names}
    t = np.loadtxt(BytesIO(payloads['time.dat']))
    h, h0, w = [loadmat(BytesIO(payloads[n]))['Expression1'][0, 0]['arr']
                for n in names[1:]]
    assert all(a.shape == t.shape and np.all(np.isfinite(a)) for a in (t,h,h0,w))
    assert np.all(np.diff(t)>0)
    # h = A*(omega_G-omega_H)*h0, so the intercept/slope ratio isolates omega_H.
    design = np.column_stack([w*h0, h0])
    slope, intercept = np.linalg.lstsq(design, h, rcond=None)[0]
    inferred = -intercept/slope
    spin = 2*inferred.real/(1+inferred.real**2)
    implied = constants(spin)
    claimed = constants(.6725092294422927)
    expected = 2*claimed['omega_h']-1j*claimed['kappa']
    pred = (w-expected)*h0
    amplitude = np.vdot(pred,h)/np.vdot(pred,pred)
    windows = []
    inst = 1j*np.gradient(h0,t,edge_order=2)/h0
    for lo,hi in ((-100,-20),(-20,0),(0,20)):
        m = (t>lo)&(t<hi)
        local_slope, local_intercept = np.linalg.lstsq(design[m],h[m],rcond=None)[0]
        windows.append(dict(start=lo, stop=hi, samples=int(m.sum()),
                            max_unscreened_derivative_error=float(np.max(abs(inst[m]-w[m]))),
                            inferred_horizon=[float((-local_intercept/local_slope).real),
                                              float((-local_intercept/local_slope).imag)]))
    report = dict(samples=len(t), time_range=[float(t[0]),float(t[-1])],
                  step_range=[float(np.min(np.diff(t))),float(np.max(np.diff(t)))],
                  members={n: dict(bytes=len(p),sha256=hashlib.sha256(p).hexdigest())
                           for n,p in payloads.items()},
                  archive_sha256=receipt['sha256'],
                  inferred_horizon=[float(inferred.real),float(inferred.imag)],
                  inferred_unit_mass_spin=float(spin),
                  kerr_imaginary_consistency=float(inferred.imag+implied['kappa']),
                  free_horizon_relative_residual=float(np.linalg.norm(h-design@np.array([slope,intercept]))/np.linalg.norm(h)),
                  notebook_spin=.6725092294422927,
                  notebook_horizon=[float(expected.real),float(expected.imag)],
                  notebook_fixed_horizon_relative_residual=float(np.linalg.norm(h-amplitude*pred)/np.linalg.norm(h)),
                  windows=windows,
                  scope='Cached-template consistency/provenance, not a new physics measurement')
    out = Path('data/derived/direct-wave-template-audit-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
