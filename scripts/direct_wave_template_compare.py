"""Two declared spin hypotheses compared to cached model, not event data."""
import hashlib
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.integrate import solve_ivp
from scipy.io import loadmat
from scipy.optimize import minimize_scalar

from scripts.direct_wave_plunge import constants, motion


def trajectory(spin, method, tol, end=60):
    c = constants(spin)
    initial = [(c['ri']+c['rp'])/2, 0, 0]

    def rhs(u, y):
        m = motion(y[0], c)
        return [m['drdu'], m['omega'].real, m['omega'].imag]

    solutions = [solve_ivp(rhs, (0,end), initial, method=method, rtol=tol,
                           atol=tol*.01, max_step=.25, dense_output=True)
                 for end in (-60,end)]
    assert all(s.success for s in solutions)

    def evaluate(u):
        assert np.all((u>=-60)&(u<=end))
        y = np.empty((3,len(u)))
        negative = u<0
        for mask, solution in ((negative,solutions[0]),(~negative,solutions[1])):
            if np.any(mask):
                y[:,mask] = solution.sol(u[mask])
        w = motion(y[0],c)['omega']
        h0 = np.exp(-1j*y[1]+y[2])
        return w, h0, (w-2*c['omega_h']+1j*c['kappa'])*h0

    return evaluate


def main():
    audit_path = Path('data/derived/direct-wave-template-audit-v1/report.json')
    audit = json.loads(audit_path.read_text())
    path = Path('data/raw/direct-wave-author-release-v1/GW250114_horizon_signatures.zip')
    assert hashlib.sha256(path.read_bytes()).hexdigest() == audit['archive_sha256']
    prefix = 'GW250114_horizon_signatures/fig_3_10_11/'
    with ZipFile(path) as z:
        payloads = {name:z.read(prefix+name) for name in audit['members']}
    for name,payload in payloads.items():
        assert hashlib.sha256(payload).hexdigest() == audit['members'][name]['sha256']
    t = np.loadtxt(BytesIO(payloads['time.dat']))
    h,h0,w = [loadmat(BytesIO(payloads[name]))['Expression1'][0,0]['arr']
              for name in ('phase.mat','phase_noscreening.mat','omegaG.mat')]
    calibration = (t>=-20)&(t<=10)
    holdout = (t>10)&(t<=20)
    rows = []
    for label,spin in (('notebook',audit['notebook_spin']),
                       ('cache_implied',audit['inferred_unit_mass_spin'])):
        for method,tol in (('DOP853',1e-11),('RK45',1e-12)):
            evaluate = trajectory(spin,method,tol)
            fit = minimize_scalar(lambda shift: float(np.mean(abs(evaluate(t[calibration]+shift)[0]-w[calibration])**2)),
                                  bounds=(-20,40),method='bounded',options={'xatol':1e-10})
            assert fit.success and -19.99 < fit.x <39.99
            values = {}
            amplitude = {}
            prediction = evaluate(t[calibration]+fit.x)
            for key,model,target in (('unscreened',prediction[1],h0[calibration]),
                                     ('screened',prediction[2],h[calibration])):
                amplitude[key] = np.vdot(model,target)/np.vdot(model,model)
            for interval,mask in (('calibration',calibration),('holdout',holdout)):
                pw,ph0,ph = evaluate(t[mask]+fit.x)
                values[interval] = dict(samples=int(mask.sum()),
                    omega_rms=float(np.sqrt(np.mean(abs(pw-w[mask])**2))),
                    omega_max=float(np.max(abs(pw-w[mask]))),
                    unscreened_relative_error=float(np.linalg.norm(amplitude['unscreened']*ph0-h0[mask])/np.linalg.norm(h0[mask])),
                    screened_relative_error=float(np.linalg.norm(amplitude['screened']*ph-h[mask])/np.linalg.norm(h[mask])))
            rows.append(dict(label=label,spin=spin,method=method,rtol=tol,time_shift=float(fit.x),
                             amplitudes={k:[float(v.real),float(v.imag)] for k,v in amplitude.items()},**values))
    out = Path('data/derived/direct-wave-template-comparison-v1')
    out.mkdir(exist_ok=False)
    report = dict(results=rows, audit_sha256=hashlib.sha256(audit_path.read_bytes()).hexdigest(),
                  calibration=[-20,10],holdout=[10,20],weighting='Equal weight per native sample; not detector likelihood',
                  scope='Cache provenance comparison, not observational evidence')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
