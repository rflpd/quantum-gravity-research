"""Separate refinement gates for the nonperiodic collar scalar stress."""
import hashlib
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from holographic_bulk_continuum_collar import ContinuumCollar
from holographic_bulk_continuum_exterior import ContinuumExterior

POINTS = ((.03, .3, .4), (.16, .3, .4), (.28, .3, .4), (.8, .3, .4))


def calculate(job):
    name, config = job
    calc = ContinuumCollar(**config)
    rows = []
    for point in POINTS:
        tensor, square = calc.stress(*point)
        rows.append(dict(point=point, tensor=tensor.tolist(), S=square))
    return dict(case=name, config=config, rows=rows)


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-continuum-collar-v1'
    out.mkdir(parents=True, exist_ok=False)
    configs = dict(baseline={}, source=dict(source=24), quadrature=dict(order=16),
                   cutoff=dict(cutoff=256.), radial=dict(radial_order=52),
                   transition=dict(transition=96))
    results = {}
    with ProcessPoolExecutor(max_workers=6) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in configs.items()]):
            result = future.result()
            results[result['case']] = result
            with (out/(result['case']+'.json')).open('x') as stream:
                json.dump(result, stream, indent=2, allow_nan=False)
            print('Completed '+result['case'], flush=True)
    changes = {}
    for name in configs:
        if name == 'baseline':
            continue
        pairs = list(zip(results['baseline']['rows'], results[name]['rows']))
        changes[name] = dict(tensor=max(float(np.linalg.norm(np.array(a['tensor'])-b['tensor'])/np.linalg.norm(b['tensor'])) for a, b in pairs),
                             S=max(abs(a['S']/b['S']-1) for a, b in pairs))
    exterior = ContinuumExterior(source=16, xorder=20, yorder=24, radial_order=24)
    tensor, square = exterior.stress(*POINTS[-1])
    row = results['baseline']['rows'][-1]
    changes['exterior_overlap'] = dict(tensor=float(np.linalg.norm(np.array(row['tensor'])-tensor)/np.linalg.norm(tensor)),
                                       S=abs(row['S']/square-1))
    gates = {name: all(v < 1e-3 for v in change.values()) for name, change in changes.items()}
    paths = ['scripts/'+name+'.py' for name in (
        'holographic_bulk_continuum_collar', 'holographic_bulk_continuum_collar_run',
        'holographic_bulk_continuum_exterior', 'holographic_bulk_radial_source_contraction',
        'holographic_bulk_heat_preparation', 'holographic_bulk_heat_realspace',
        'holographic_bulk_metric', 'holographic_bulk_regulated_quantum_ward',
        'holographic_bulk_collar_smear_transport')]
    paths += ['tests/test_holographic_bulk_continuum_collar.py']
    report = dict(results=results, changes=changes, gates=gates, threshold=1e-3,
                  scope='Scalar stress only at four points; no preparation stress, complete conserved source, global bound or full metric.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(dict(changes=changes, gates=gates)), flush=True)
    if not all(gates.values()):
        raise SystemExit('Collar scalar gate failed; evidence retained.')


if __name__ == '__main__':
    main()
