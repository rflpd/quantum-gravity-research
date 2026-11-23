"""Local signal information after freely varying per-station Jones matrices."""
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import warnings
import numpy as np
import ehtim
try:
    from scripts.eht_spatial_injection_gate import sky, matrices
except ModuleNotFoundError:
    from eht_spatial_injection_gate import sky, matrices


def whiten(x, sigma):
    z = (x/sigma).ravel()
    return np.concatenate([z.real,z.imag])


def design(means, sigma, first, second):
    stations = sorted(set(first)|set(second))
    cols = []
    for station in stations:
        for i in range(2):
            for j in range(2):
                for value in (1.,1j):
                    e = np.zeros((2,2),complex)
                    e[i,j] = value
                    delta = np.zeros_like(means)
                    left = first==station
                    right = second==station
                    delta[left] += e@means[left]
                    delta[right] += means[right]@e.conj().T
                    cols.append(whiten(delta,sigma))
    return np.column_stack(cols)


def project(signal, jacobian, rtol=1e-10):
    u,s,_ = np.linalg.svd(jacobian,full_matrices=False)
    rank = int((s>rtol*s[0]).sum())
    residual = signal-u[:,:rank]@(u[:,:rank].T@signal)
    return residual,rank


def main():
    out = Path('data/derived/eht-calibration-tangent-v1')
    out.mkdir(exist_ok=False)
    src = Path('data/raw/eht-visibilities-v1/05.uvfits')
    reference = json.loads(Path('data/derived/eht-spatial-injection-v2/report.json').read_text())
    assert hashlib.sha256(src.read_bytes()).hexdigest()==reference['raw_sha256']
    with redirect_stdout(io.StringIO()),warnings.catch_warnings(record=True):
        obs = ehtim.obsdata.load_uvfits(str(src),polrep='circ')
    results = []
    for geometry in reference['geometry']:
        rows = obs.data[obs.data['time']==geometry['utc_hours_since_mjd']]
        sigma = np.stack([rows[p+'sigma'] for p in ('rr','rl','lr','ll')],axis=-1).reshape(-1,2,2)
        good = np.isfinite(sigma).all(axis=(1,2)) & (sigma>0).all(axis=(1,2))
        rows,sigma = rows[good],sigma[good]
        mean = matrices(sky(0),rows['u'],rows['v'])
        jac = design(mean,sigma,rows['t1'],rows['t2'])
        phase = geometry['phase_radians']
        row = dict(time=geometry['utc_hours_since_mjd'],baselines=len(rows),derivatives={})
        for label,p in [('oscillating',phase),('stationary',0.)]:
            checks = []
            for step in (1e-3,1e-4,1e-5):
                derivative = (matrices(sky(p,step),rows['u'],rows['v'])-
                              matrices(sky(p,-step),rows['u'],rows['v']))/(2*step)
                signal = whiten(derivative,sigma)
                residual,rank = project(signal,jac)
                checks.append(dict(step=step,known_calibration_information=float(signal@signal),
                                   free_jones_information=float(residual@residual),rank=rank))
            row['derivatives'][label] = checks
        step=1e-4
        uniform = (matrices(sky(0,0,step),rows['u'],rows['v'])-
                   matrices(sky(0,0,-step),rows['u'],rows['v']))/(2*step)
        signal = whiten(uniform,sigma)
        residual,_ = project(signal,jac)
        row['uniform_rotation_residual_fraction'] = float(np.linalg.norm(residual)/np.linalg.norm(signal))
        # Temporal modulation must also be distinguished from a static spatial change.
        def derivative(p):
            return whiten((matrices(sky(p,step),rows['u'],rows['v'])-
                            matrices(sky(p,-step),rows['u'],rows['v']))/(2*step),sigma)
        a,_ = project(derivative(phase),jac)
        b,_ = project(derivative(0),jac)
        row['projected_temporal_static_inner_products'] = [float(a@a),float(a@b),float(b@b)]
        results.append(row)
    totals = {}
    for label in ('oscillating','stationary'):
        known = sum(r['derivatives'][label][1]['known_calibration_information'] for r in results)
        free = sum(r['derivatives'][label][1]['free_jones_information'] for r in results)
        totals[label] = dict(known_calibration_information=known,free_jones_information=free,
                            fraction_retained=free/known,
                            local_distance_at_point3rad=float(.3*np.sqrt(free)))
    aa,ab,bb = np.sum([r['projected_temporal_static_inner_products'] for r in results],axis=0)
    report = dict(time_groups=results,totals=totals,
        information_after_fitting_one_static_amplitude=float(aa-ab*ab/bb),
        assumptions=['Linearization at unmodulated synthetic sky, not a finite-amplitude fit.',
                     'Arbitrary complex 2x2 Jones nuisance per station per timestamp.',
                     'Supplied diagonal thermal covariance held fixed.',
                     'Sky geometry fixed; only one static spatial-amplitude nuisance profiled.',
                     'No observed amplitude residuals fitted; no physical parameter limit.'],
        raw_sha256=reference['raw_sha256'],runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='time_groups'},indent=2))


if __name__=='__main__':
    main()
