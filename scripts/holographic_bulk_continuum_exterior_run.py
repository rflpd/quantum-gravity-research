"""Actual nonperiodic stress with separate quadrature and source refinements."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from math import erfc, sqrt, pi
import numpy as np
from holographic_bulk_continuum_exterior import ContinuumExterior

POINTS = ((.8, .3, .4), (2., 0., 0.), (8., 0., 0.))


def calculate(job):
    name, config, point = job
    calc = ContinuumExterior(**config)
    tensor, square = calc.stress(*point)
    z = point[0]
    tail = erfc(10/sqrt(2))
    field_bound = sqrt(z)/(sqrt(2*pi)*(z-.4)**2)*tail
    gradient_bound = sqrt(z)/(sqrt(2*pi)*(z-.4)**3)*(4+(z+.4)/(2*z))*tail
    return dict(case=name, config=config, point=point, tensor=tensor.tolist(), S=square,
                y_tail_field_bound=field_bound, y_tail_gradient_bound=gradient_bound)


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-continuum-exterior-v1'
    out.mkdir(parents=True, exist_ok=False)
    configs = dict(baseline=dict(source=16), source=dict(source=24),
                   x=dict(source=16, xorder=20), y=dict(source=16, yorder=24),
                   radial=dict(source=16, radial_order=24))
    jobs = [(name, config, point) for name, config in configs.items() for point in POINTS]
    jobs += [('far', dict(source=16), (z, 0., 0.)) for z in (16., 32.)]
    jobs += [('reflection', dict(source=16), (.8, .3, -.4))]
    rows = []
    with ProcessPoolExecutor(max_workers=8) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            row = future.result()
            rows.append(row)
            name = row['case']+'-'+'-'.join(str(v) for v in row['point'])
            with (out/(name+'.json')).open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(f"Checkpoint {len(rows)}/{len(jobs)}: {name}", flush=True)
    lookup = {(r['case'], tuple(r['point'])): r for r in rows}
    changes = {}
    for name in ('source', 'x', 'y', 'radial'):
        changes[name] = max(float(np.linalg.norm(np.array(lookup[(name, p)]['tensor'])-np.array(lookup[('baseline', p)]['tensor']))/
                                  np.linalg.norm(lookup[(name, p)]['tensor'])) for p in POINTS)
    reflection = np.diag([1., 1., -1.])
    expected = reflection@np.array(lookup[('baseline', POINTS[0])]['tensor'])@reflection
    reflected = np.array(lookup[('reflection', (.8, .3, -.4))]['tensor'])
    reflect_error = float(np.linalg.norm(expected-reflected)/np.linalg.norm(expected))
    asymptote = ContinuumExterior(source=16).axis_asymptote()
    far_errors = []
    for z in (8., 16., 32.):
        row = lookup[('baseline' if z == 8 else 'far', (z, 0., 0.))]
        scaled = z**5*np.array(row['tensor'])
        far_errors.append(float(np.linalg.norm(scaled-asymptote)/np.linalg.norm(asymptote)))
    gates = {name: bool(value < 1e-3) for name, value in changes.items()}
    gates.update(reflection=bool(reflect_error < 1e-10),
                 far_decay=bool(far_errors[2] < far_errors[1] < far_errors[0] and far_errors[2] < .01))
    paths = ['scripts/holographic_bulk_continuum_exterior.py', 'scripts/holographic_bulk_continuum_exterior_run.py',
             'scripts/holographic_bulk_heat_realspace.py', 'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_heat_preparation.py', 'scripts/holographic_bulk_metric.py',
             'tests/test_holographic_bulk_continuum_exterior.py']
    report = dict(rows=rows, changes=changes, reflection_error=reflect_error,
                  axis_asymptote=asymptote.tolist(), far_errors=far_errors, gates=gates, threshold=1e-3,
                  scope='Nonperiodic exterior scalar stress, not full tensor convolution or collar-interior solution.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(report), flush=True)
    if not all(gates.values()):
        raise SystemExit('Exterior-source gate failed; evidence retained.')


if __name__ == '__main__':
    main()
