"""Single-frequency radial normalization/control, not a plunge waveform."""
import hashlib
from importlib.metadata import version
import json
from pathlib import Path

import numpy as np
from pybhpt.radial import RadialTeukolsky

from direct_wave_plunge import constants
from direct_wave_source_operator import coefficients, apply_reduced


def pair(z):
    return [float(np.real(z)), float(np.imag(z))]


def tortoise(r, a):
    gap = np.sqrt(1-a*a)
    rp, rm = 1+gap, 1-gap
    return r+rp/gap*np.log((r-rp)/2)-rm/gap*np.log((r-rm)/2)


def main():
    a, omega = .7, .5
    orbit = constants(a)
    source_path = Path('data/derived/direct-wave-angular-gate-v1/report.json')
    angular_report = json.loads(source_path.read_text())
    angular = next(row['runs'][-1] for row in angular_report['rows'] if row['c'] == .35)
    r = np.array([2.2, 2.5, 3., 4., 6., 10.])
    delta = r*r-2*r+a*a
    src = coefficients(r[0], a, orbit['energy'], orbit['angular'], omega, 2,
                       angular['lam'], angular['s0'], angular['s1'])
    runs, raw = [], {}
    for method in ('MST', 'GSN', 'TEUK', 'AUTO'):
        solver = RadialTeukolsky(-2, 2, 2, a, omega, r)
        solver.solve(method=method)
        rin, rup = solver.radialsolutions('In'), solver.radialsolutions('Up')
        din, dup = solver.radialderivatives('In'), solver.radialderivatives('Up')
        w = (rin*dup-rup*din)/delta
        relative = float(np.max(np.abs(w/w[0]-1)))
        local_source = apply_reduced(src, rin[0], din[0])
        raw[method] = dict(rin=rin, din=din, rup=rup, dup=dup, w=w, source=local_source)
        assert abs(solver.eigenvalue-angular['lam']) < 1e-12
        if method != 'MST':
            assert relative < 1e-8
        runs.append(dict(method=method, eigenvalue=float(solver.eigenvalue),
                         wronskian=[pair(z) for z in w], max_relative_wronskian_change=relative,
                         rin_at_2p2=pair(rin[0]), rin_derivative_at_2p2=pair(din[0]),
                         source_operator_at_2p2=pair(local_source),
                         source_divided_by_wronskian=pair(local_source/w[0])))
    agreement = {}
    for method in ('GSN', 'AUTO'):
        agreement[method] = {key: float(np.max(np.abs(raw[method][key]-raw['TEUK'][key])) /
                                        np.max(np.abs(raw['TEUK'][key])))
                             for key in ('rin', 'din', 'rup', 'dup', 'w')}
        assert max(agreement[method].values()) < 1e-8
    near = orbit['rp']+np.array([1e-3, 1e-4, 1e-5])
    near.sort()
    far = np.array([100., 1000., 10000.])
    boundaries = {}
    for bc, points in (('In', near), ('Up', far)):
        solver = RadialTeukolsky(-2, 2, 2, a, omega, points)
        solver.solve(method='MST', bc=bc)
        if bc == 'In':
            leading = (points*points-2*points+a*a)**2*np.exp(-1j*(omega-a/orbit['rp'])*tortoise(points, a))
        else:
            leading = points**3*np.exp(1j*omega*tortoise(points, a))
        ratios = solver.radialsolutions(bc)/leading
        errors = np.abs(ratios-1)
        assert (errors[0] < errors[1] < errors[2]) if bc == 'In' else (errors[0] > errors[1] > errors[2])
        assert (errors[0] < 2e-5) if bc == 'In' else (errors[-1] < 4e-4)
        boundaries[bc] = dict(radii=points.tolist(), ratios=[pair(z) for z in ratios],
                              absolute_errors=errors.tolist())
    incident = raw['TEUK']['w'][0]/(2j*omega)
    report = dict(scope='Single real frequency, spin .7, l=m=2; not a source integral or waveform',
                  versions={name: version(name) for name in ('pybhpt', 'numpy', 'scipy')},
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  angular_report_sha256=hashlib.sha256(source_path.read_bytes()).hexdigest(),
                  radii=r.tolist(), runs=runs, method_agreement=agreement, boundary_controls=boundaries,
                  inferred_incident_amplitude_unit_transmission=pair(incident),
                  limitations=['Boundary ratios support but do not prove exact unit transmission',
                               'Same package methods may share boundary data; not independent codes',
                               'MST full-domain Wronskian failure retained, not silently dropped'])
    out = Path('data/derived/direct-wave-radial-gate-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    np.savez(out/'solutions.npz', r=r, **{method+'_'+key: value for method, results in raw.items()
                                       for key, value in results.items()})
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
