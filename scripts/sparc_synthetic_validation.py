"""Compare reduced and direct integration on seeded synthetic velocities."""
import json
from pathlib import Path
import numpy as np
from scripts.sparc_amplitude_quadrature import integrate_order
from scripts.sparc_forward_model import predict_velocity
from scripts.sparc_nuisance_pilot import integrate


def main():
    root = Path(__file__).resolve().parents[1]
    audit = json.loads((root/'data/derived/sparc-amplitude-axis-v1/results.json').read_text())
    if not all(r['refinement_gate'] for r in audit['galaxies']):
        raise ValueError('Real-data axis gate has not passed')
    results = []
    for seed, inc, ei, true_inc in ((9301,60.,5.,57.),(9302,90.,1.,89.)):
        radius = np.array([.5,1.,2.,4.,7.,10.])
        data = np.zeros((len(radius),8))
        data[:,0], data[:,2] = radius, 10.
        data[:,3] = np.array([5.,10.,15.,20.,25.,30.])
        data[:,4] = np.array([25.,40.,50.,45.,35.,25.])
        data[:,5] = np.array([20.,18.,12.,8.,5.,3.])
        truth = dict(distance_ratio=1.1, inclination_deg=true_inc,
                     reference_inclination_deg=inc, disk_ml=.55, bulge_ml=.75)
        noiseless = predict_velocity(data,**truth)
        noise = np.random.default_rng(seed).normal(size=len(radius))*data[:,2]
        data[:,1] = noiseless+noise
        meta = [20.,4.,inc,ei]
        direct = integrate(('synthetic-'+str(seed),data,meta))
        reduced = [integrate_order(data,meta,*orders) for orders in
                   ((64,48,64),(128,64,128))]
        direct_values = [r['log_integral'] for r in direct['runs'][3:]]
        difference = abs(float(np.mean(direct_values))-reduced[-1]['log_integral'])
        refinement = abs(reduced[1]['log_integral']-reduced[0]['log_integral'])
        passed = bool(direct['numerical_gate'] and np.ptp(direct_values)<.01
                      and difference<.01 and refinement<.01)
        results.append(dict(seed=seed,truth=truth,metadata=meta,data=data.tolist(),
                            noiseless=noiseless.tolist(),noise=noise.tolist(),
                            direct=direct,reduced=reduced,cross_method_difference=difference,
                            reduced_refinement=refinement,passed=passed))
    out = root/'data/derived/sparc-synthetic-validation-v1'
    out.mkdir(exist_ok=False)
    (out/'results.json').write_text(json.dumps(dict(
        scope='Numerical agreement on two generated datasets; not posterior coverage or physical validation',
        cases=results),indent=2,allow_nan=False)+'\n')
    for r in results:
        print(json.dumps({k:r[k] for k in ('seed','cross_method_difference','reduced_refinement','passed')}))


if __name__ == '__main__':
    main()
