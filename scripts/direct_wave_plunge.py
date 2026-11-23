"""Fixed-spin ISCO plunge and screened waveform control in remnant units."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp


def constants(spin):
    assert 0 <= spin < 1
    z1 = 1 + np.cbrt(1-spin**2)*(np.cbrt(1+spin)+np.cbrt(1-spin))
    z2 = np.sqrt(3*spin**2+z1**2)
    ri = 3+z2-np.sqrt((3-z1)*(3+z1+2*z2))
    den = ri**.75*np.sqrt(ri**1.5-3*np.sqrt(ri)+2*spin)
    energy = (ri**1.5-2*np.sqrt(ri)+spin)/den
    angular = (ri**2-2*spin*np.sqrt(ri)+spin**2)/den
    rp = 1+np.sqrt(1-spin**2)
    return dict(spin=spin, ri=ri, energy=energy, angular=angular, rp=rp,
                omega_h=spin/(2*rp), kappa=np.sqrt(1-spin**2)/(2*rp))


def motion(r, c):
    a, e, l, ri = (c[k] for k in ('spin', 'energy', 'angular', 'ri'))
    delta = (r-c['rp'])*(r-(2-c['rp']))
    p = e*(r*r+a*a)-a*l
    tdot = (-a*(a*e-l)+(r*r+a*a)*p/delta)/(r*r)
    rdot = -np.sqrt(2/(3*ri))*(ri/r-1)**1.5
    phidot = (-(a*e-l)+a*p/delta)/(r*r)
    beta = -(r*r+a*a)/delta*rdot/tdot
    udot = tdot*(1+beta)
    omega = 2*(beta*c['omega_h']+phidot/tdot)/(1+beta)-1j*2*beta*c['kappa']/(1+beta)
    return dict(tdot=tdot, rdot=rdot, phidot=phidot, udot=udot,
                beta=beta, omega=omega, drdu=rdot/udot)


def main():
    c = constants(.672509)
    r0 = (c['ri']+c['rp'])/2

    def rhs(u, state):
        m = motion(state[0], c)
        return [m['drdu'], m['omega'].real, m['omega'].imag]

    # Origin inside the same ISCO-energy plunge; no alignment to an NR peak.
    solution = solve_ivp(rhs, (0, 40), [r0, 0, 0], method='DOP853',
                         rtol=1e-11, atol=1e-13, dense_output=True, max_step=.25)
    assert solution.success
    rows = []
    arrays = None
    wh = 2*c['omega_h']-1j*c['kappa']
    for dt in (.1, .05, .025):
        u = np.arange(0, 40+dt/2, dt)
        r, phase_real, phase_imag = solution.sol(u)
        m = motion(r, c)
        omega = m['omega']
        h = (omega-wh)*np.exp(-1j*phase_real+phase_imag)
        actual = 1j*np.gradient(h, dt, edge_order=2)/h
        expected = omega+1j*np.gradient(omega, dt, edge_order=2)/(omega-wh)
        interior = (u>=2)&(u<=38)
        error = float(np.max(np.abs(actual[interior]-expected[interior])))
        rows.append(dict(dt=dt, max_identity_absolute_error=error))
        arrays = dict(u=u, r=r, omega_g=omega, screened=h, instantaneous=actual)
    assert all(b['max_identity_absolute_error'] < a['max_identity_absolute_error']
               for a, b in zip(rows, rows[1:]))
    assert rows[-1]['max_identity_absolute_error'] < 1e-4
    limits = []
    for gap in (1e-3, 1e-5, 1e-7):
        m = motion(c['rp']+gap, c)
        limits.append(dict(gap=gap, beta=float(m['beta']),
                           frequency_ratio=float(m['omega'].real/(2*c['omega_h'])),
                           damping_ratio=float(-m['omega'].imag/c['kappa'])))
    source = Path('data/raw/direct-wave-model-gate-v1/supplement.pdf')
    report = dict(constants=c, origin_radius=r0, observer_interval=[0,40],
                  source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                  identity_controls=rows, near_horizon_limits=limits,
                  scope='Implementation control, not NR alignment or event fit')
    out = Path('data/derived/direct-wave-plunge-v1')
    out.mkdir(exist_ok=False)
    np.savez(out/'waveform.npz', **arrays)
    report['waveform_sha256'] = hashlib.sha256((out/'waveform.npz').read_bytes()).hexdigest()
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
