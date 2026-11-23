"""Far-field extension and finite-depth comparison to periodic Fourier legs."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
from scipy.fft import fft, ifft, fftfreq
from holographic_bulk_continuum_exterior import ContinuumExterior
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_metric import source_grid
from holographic_bulk_regulated_quantum_ward import cross_kernel
from holographic_bulk_heat_realspace import stress_from_jet


def periodic_point(size, length, point=(.8, .3, .4), source=16):
    z, x, y = point
    d = length/size
    q = 2*np.pi*fftfreq(size, d)
    xy = np.arange(size)*d-length/2
    bx, by, w = source_grid(source, 2*source)
    signs = np.repeat([-1, 1], len(by))
    bx, by, w = np.tile(bx, 2), np.concatenate((by, -by)), np.tile(w, 2)
    fxh = np.exp(-1j*(bx[:, None]+length/2)*q)*np.exp(-.16**2*q*q/2)/d
    gyh = np.exp(-1j*(by[:, None]+length/2)*q)*np.exp(-.16**2*q*q/2)/d
    fy = ifft(gyh, axis=-1).real*np.stack([cap_filter(xy, int(s)) for s in signs])
    fyh = fft(fy, axis=-1)
    C = fxh*np.exp(1j*q*(x+length/2))
    D = fyh*np.exp(1j*q*(y+length/2))
    P, Pz = cross_kernel(z, np.hypot(q[:, None], q[None, :]), CollarWeight(.04, .4, 36))
    product = C@P
    psi = np.sum(product*D, axis=1).real/size**2
    dz = np.sum((C@Pz)*D, axis=1).real/size**2+psi/(2*z)
    dx = np.sum(((C*(1j*q))@P)*D, axis=1).real/size**2
    dy = np.sum(product*(D*(1j*q)), axis=1).real/size**2
    tensor = np.einsum('abn,n->ab', stress_from_jet(z, np.sqrt(z)*psi, np.sqrt(z)*np.array([dz, dx, dy])), w)
    return dict(case='box', size=size, length=length, tensor=tensor.tolist())


def calculate(job):
    kind, value = job
    if kind == 'box':
        return periodic_point(value, 10*value/257)
    calc = ContinuumExterior(source=16)
    tensor, square = calc.stress(value, 0., 0.)
    prediction = calc.axis_asymptote()
    error = np.linalg.norm(value**5*tensor-prediction)/np.linalg.norm(prediction)
    return dict(case='far', z=value, tensor=tensor.tolist(), S=square, relative_asymptote=float(error))


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-continuum-exterior-supplement-v1'
    out.mkdir(parents=True, exist_ok=False)
    original_path = root/'data/derived/holographic-bulk-continuum-exterior-v1/report.json'
    original = json.loads(original_path.read_text())
    anchor = next(r for r in original['rows'] if r['case'] == 'baseline' and r['point'] == [.8, .3, .4])
    reference = np.array(anchor['tensor'])
    rows = []
    with ProcessPoolExecutor(max_workers=5) as pool:
        pending = [pool.submit(calculate, job) for job in [('far', 64.), ('far', 128.), ('box', 257), ('box', 515), ('box', 771)]]
        for future in as_completed(pending):
            row = future.result()
            if row['case'] == 'box':
                row['relative_to_continuum'] = float(np.linalg.norm(np.array(row['tensor'])-reference)/np.linalg.norm(reference))
            rows.append(row)
            name = row['case']+'-'+str(row.get('z', row.get('size')))
            with (out/(name+'.json')).open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(json.dumps(row), flush=True)
    far = sorted((r for r in rows if r['case'] == 'far'), key=lambda r: r['z'])
    boxes = sorted((r for r in rows if r['case'] == 'box'), key=lambda r: r['size'])
    gates = dict(far_limit=bool(far[-1]['relative_asymptote'] < far[0]['relative_asymptote'] < original['far_errors'][-1]
                               and far[-1]['relative_asymptote'] < .01),
                 overlap=bool(boxes[-1]['relative_to_continuum'] < 1e-3),
                 box_decrease=bool(all(b['relative_to_continuum'] < a['relative_to_continuum'] for a, b in zip(boxes[:-1], boxes[1:]))))
    scalar_changes = {}
    for name in ('source', 'x', 'y', 'radial'):
        scalar_changes[name] = max(abs(r['S']-next(b['S'] for b in original['rows'] if b['case'] == 'baseline' and b['point'] == r['point']))/max(abs(r['S']), 1e-14)
                                   for r in original['rows'] if r['case'] == name)
    gates['scalar_refinements'] = bool(max(scalar_changes.values()) < 1e-3)
    paths = [Path(__file__), root/'scripts/holographic_bulk_continuum_exterior.py', original_path]
    report = dict(rows=rows, scalar_changes=scalar_changes, gates=gates,
                  scope='Exterior overlap and deeper asymptote only; depth32 failure remains recorded.',
                  sha256={str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(report['gates']), flush=True)
    if not all(gates.values()):
        raise SystemExit('Exterior supplement gate failed; report retained.')


if __name__ == '__main__':
    main()
