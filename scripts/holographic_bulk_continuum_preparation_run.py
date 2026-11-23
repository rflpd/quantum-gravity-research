"""Direct nonperiodic preparation-stress refinement and divergence checks."""
import hashlib
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from holographic_bulk_continuum_preparation import ContinuumPreparation


def calculate(job):
    name, config, point, moment_order, ward = job
    calc = ContinuumPreparation(**config)
    center, source_trace = calc.preparation(*point, order=moment_order)
    result = dict(case=name, config=config, point=point, moment_order=moment_order,
                  tensor=center.tolist(), source_trace=source_trace,
                  inversion_error=calc.inversion_error(*point[1:]))
    if ward:
        point = np.array(point)
        z = point[0]
        expected = calc.expected_preparation_divergence(*point)
        rows = []
        for step in (1e-5, 5e-6):
            derivative = np.zeros(3)
            for axis in range(3):
                delta = np.eye(3)[axis]*step
                plus = calc.preparation(*(point+delta), order=moment_order)[0]
                minus = calc.preparation(*(point-delta), order=moment_order)[0]
                derivative += (plus[axis]-minus[axis])/(2*step)
            measured = z**4*derivative-z**3*center[0]
            measured[0] += z**3*np.trace(center)
            rows.append(dict(step=step, measured=measured.tolist(),
                             relative=float(np.linalg.norm(measured-expected)/np.linalg.norm(expected))))
        result.update(expected_divergence=expected.tolist(), ward=rows)
    return result


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-continuum-preparation-v1'
    out.mkdir(parents=True, exist_ok=False)
    baseline = dict(source=8, cutoff=256.)
    points = ((.03, .3, .4), (.16, .3, .4), (.28, .3, .4), (.16, .3, .18))
    jobs = [('base'+str(i), baseline, p, 24, True) for i, p in enumerate(points)]
    jobs += [('source', dict(source=16, cutoff=256.), points[-1], 24, False),
             ('cutoff', dict(source=8, cutoff=384.), points[-1], 24, True),
             ('moments', baseline, points[-1], 32, False)]
    results = {}
    with ProcessPoolExecutor(max_workers=4) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            result = future.result()
            results[result['case']] = result
            with (out/(result['case']+'.json')).open('x') as stream:
                json.dump(result, stream, indent=2, allow_nan=False)
            print(json.dumps(result), flush=True)
    base = results['base3']
    changes = {}
    for name in ('source', 'cutoff', 'moments'):
        refined = results[name]
        changes[name] = dict(tensor=float(np.linalg.norm(np.array(base['tensor'])-refined['tensor'])/np.linalg.norm(refined['tensor'])),
                             source_trace=abs(base['source_trace']/refined['source_trace']-1))
    ward_max = max(r['relative'] for case in results.values() for r in case.get('ward', []))
    inversion_max = max(case['inversion_error'] for case in results.values())
    gates = {name: all(v < 1e-3 for v in change.values()) for name, change in changes.items()}
    gates.update(ward=bool(ward_max < 1e-3), inversion=bool(inversion_max < 1e-4))
    paths = ['scripts/'+name+'.py' for name in (
        'holographic_bulk_continuum_preparation', 'holographic_bulk_continuum_preparation_run',
        'holographic_bulk_continuum_collar', 'holographic_bulk_preparation_tail',
        'holographic_bulk_regulated_quantum_ward', 'holographic_bulk_source_functional_derivatives',
        'holographic_bulk_collar_smear_transport', 'holographic_bulk_radial_source_contraction',
        'holographic_bulk_metric', 'holographic_bulk_heat_preparation')]
    paths += ['tests/test_holographic_bulk_continuum_preparation.py']
    report = dict(results=results, changes=changes, ward_max=ward_max, inversion_max=inversion_max,
                  gates=gates, thresholds=dict(refinement=1e-3, ward=1e-3, inversion=1e-4),
                  scope='Pointwise preparation stress and divergence; not global source accuracy, full metric or entropy.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(dict(changes=changes, ward_max=ward_max, inversion_max=inversion_max, gates=gates)), flush=True)
    if not all(gates.values()):
        raise SystemExit('Preparation gate failed; evidence retained.')


if __name__ == '__main__':
    main()
