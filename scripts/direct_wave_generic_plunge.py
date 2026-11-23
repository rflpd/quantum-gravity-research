"""Generic-energy equatorial plunge with explicit horizon gap; M=1."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from direct_wave_plunge import constants
from direct_wave_release_gate import radial_potential


def setup(spin):
    c = constants(spin)
    c['energy'] *= 1+1e-5
    a, e, l = c['spin'], c['energy'], c['angular']
    rt = brentq(radial_potential, c['ri'], 2*c['ri'], args=(a, e, l), xtol=1e-12)
    polynomial = np.array([e*e-1, 2., a*a*(e*e-1)-l*l, 2*(l-a*e)**2])
    quotient, remainder = np.polydiv(polynomial, [1., -rt])
    if np.max(np.abs(remainder)) > 1e-10:
        raise ValueError('Turning-point polynomial division failed')
    c.update(rt=rt, distance=rt-c['rp'], quotient=quotient)
    return c


def geometry(y, c):
    gap = c['distance']*np.exp(-np.asarray(y)**2)
    r = c['rp']+gap
    rm = 2-c['rp']
    root = np.sqrt(1-c['spin']**2)
    rstar = r+c['rp']/root*np.log(gap/2)-rm/root*np.log((r-rm)/2)
    return r, gap, rstar


def rhs(y, state, c):
    r, gap, _ = geometry(y, c)
    a, e, l = c['spin'], c['energy'], c['angular']
    b = l-a*e
    p = e*(r*r+a*a)-a*l
    q = np.polyval(c['quotient'], r)
    # R = r * distance * (1-exp(-y^2)) * (-q). The ratio has a finite y=0 limit.
    regular = 1. if y == 0 else np.sqrt(-np.expm1(-y*y))/y
    prefactor = 2/(np.sqrt(-r*c['distance']*q)*regular)
    outer = r-(2-c['rp'])
    return prefactor*np.array([gap*a*b+(r*r+a*a)*p/outer,
                               gap*b+a*p/outer, gap*r*r])


def trajectory(c, method='DOP853', rtol=1e-11, endpoint=-110.):
    end = brentq(lambda y: geometry(y, c)[2]-endpoint, 0., 20.)
    result = solve_ivp(lambda y, state: rhs(y, state, c), (0., end), [0., 0., 0.],
                       method=method, rtol=rtol, atol=rtol*.01, max_step=.025,
                       dense_output=True)
    if not result.success:
        raise RuntimeError(result.message)
    return end, result


def proper_time_check(c, trajectory_result, target=2.2):
    a, e, l = c['spin'], c['energy'], c['angular']

    def acceleration(tau, state):
        r, velocity, _, _ = state
        delta = r*r-2*r+a*a
        p = e*(r*r+a*a)-a*l
        radial = radial_potential(r, a, e, l)
        derivative = 4*e*r*p-2*(r-1)*(r*r+(l-a*e)**2)-2*r*delta
        return [velocity, derivative/(2*r**4)-2*radial/r**5,
                (a*(l-a*e)+(r*r+a*a)*p/delta)/r**2,
                ((l-a*e)+a*p/delta)/r**2]

    def stop(tau, state):
        return state[0]-target

    stop.terminal, stop.direction = True, -1
    sol = solve_ivp(acceleration, (0., 2000.), [c['rt'], 0., 0., 0.], events=stop,
                    method='DOP853', rtol=1e-12, atol=1e-13, max_step=.1)
    assert sol.success and len(sol.t_events[0]) == 1
    y = np.sqrt(np.log(c['distance']/(target-c['rp'])))
    t, phi, tau = trajectory_result.sol(y)
    event = sol.y_events[0][0]
    return dict(time_difference=float(t-event[2]), phase_difference=float(phi-event[3]),
                proper_time_difference=float(tau-sol.t_events[0][0]))


def main():
    rows, arrays = [], {}
    for spin in (.5, .6, .7, .8, .9):
        c = setup(spin)
        end, reference = trajectory(c)
        _, alternate = trajectory(c, 'RK45', 1e-12)
        y = np.linspace(0, end, 4001)
        r, gap, rstar = geometry(y, c)
        state = reference.sol(y)
        differences = np.max(np.abs(state-alternate.sol(y)), axis=1)
        assert np.max(differences) < 1e-6
        assert np.all(np.diff(state[0]) > 0) and np.all(np.diff(state[1]) > 0)
        assert np.all(np.diff(rstar) < 0) and abs(rstar[-1]+110) < 1e-9
        # Check metric invariants away from catastrophic BL-coordinate cancellation.
        mask = (gap > .01) & (y > .01)
        rr = r[mask]
        rates = np.array([rhs(z, None, c) for z in y[mask]]).T
        ut, up = rates[:2]/rates[2]
        ur = -2*y[mask]*gap[mask]/rates[2]
        delta = rr*rr-2*rr+spin*spin
        gtt, gtp = -(1-2/rr), -2*spin/rr
        gpp = rr*rr+spin*spin+2*spin*spin/rr
        energy = -(gtt*ut+gtp*up)
        angular = gtp*ut+gpp*up
        norm = gtt*ut*ut+2*gtp*ut*up+gpp*up*up+rr*rr/delta*ur*ur
        errors = dict(energy=float(np.max(abs(energy-c['energy']))),
                      angular=float(np.max(abs(angular-c['angular']))),
                      timelike_norm=float(np.max(abs(norm+1))))
        assert max(errors.values()) < 1e-7
        check = proper_time_check(c, reference)
        assert max(abs(v) for v in check.values()) < 1e-5
        rows.append(dict(spin=spin, release_radius=c['rt'], endpoint_horizon_gap=float(gap[-1]),
                         endpoint_state=state[:, -1].tolist(), method_difference=differences.tolist(),
                         invariant_errors=errors, proper_time_crosscheck=check))
        prefix = str(spin).replace('.', 'p')
        arrays.update({prefix+'_'+key: value for key, value in
                       dict(y=y, radius=r, horizon_gap=gap, rstar=rstar, state=state).items()})
    out = Path('data/derived/direct-wave-generic-plunge-v1')
    out.mkdir(exist_ok=False)
    np.savez(out/'trajectories.npz', **arrays)
    report = dict(scope='Geodesic validation only; no source integral or waveform',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  arrays_sha256=hashlib.sha256((out/'trajectories.npz').read_bytes()).hexdigest(),
                  state_order=['coordinate_time', 'azimuth', 'proper_time'], rows=rows)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
