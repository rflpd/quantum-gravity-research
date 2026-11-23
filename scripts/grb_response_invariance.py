"""Finite-band check of an analytic invariance, not a detector simulation."""
import json
from pathlib import Path
import numpy as np


def source(energy, time):
    return energy**-1.4 * (np.exp(-.5*((time-.2*np.log(energy))/.45)**2)
                          + .4*np.exp(-.5*((time-1.3)/.7)**2))


def main():
    energy = np.geomspace(.2, 8, 301)
    time = np.linspace(-5, 7, 401)
    e, t = energy[None, :], time[:, None]
    exposure = .65+.25*np.cos(t/2)
    response = np.stack([np.exp(-.5*(np.log(energy/center)/.45)**2)
                         for center in (.4, 1., 2.5, 6.)])
    reports = []
    for order in (1, 2):
        for distance_factor in (.5, 2., 5.):
            a, da = .03, .04
            q = distance_factor*(e/8)**order
            original = source(e, t-a*q)
            # S_new(E,u)=S_old(E,u+da*q) cancels the added propagation delay.
            compensated = source(e, t-(a+da)*q+da*q)
            fixed_source = source(e, t-(a+da)*q)
            def folded(intensity):
                return np.trapezoid(intensity[:, None, :]*exposure[:, None, :]
                                    *response[None, :, :], energy, axis=2)
            base, shifted, control = map(folded, (original, compensated, fixed_source))
            same_error = np.max(np.abs(base-shifted))/np.max(base)
            control_change = np.max(np.abs(base-control))/np.max(base)
            assert same_error < 1e-12 and control_change > 1e-5
            reports.append(dict(order=order, distance_factor=distance_factor,
                                compensated_relative_error=float(same_error),
                                fixed_source_relative_change=float(control_change)))
    out = Path('data/derived/grb-response-invariance-v1')
    out.mkdir(exist_ok=False)
    report = dict(controls=reports, scope='synthetic analytic control; not Fermi response or measured data')
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
