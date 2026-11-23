"""Adaptive outer-integral check of the preselected real predictive control."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.special import roots_hermitenorm
from scipy.stats import chi2, norm
from scripts.sparc_adaptive_stellar import adaptive_log_integral
from scripts.sparc_amplitude_quadrature import amplitude_statistics
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior
from scripts.sparc_forward_model import predict_velocity
from scripts.sparc_predictive_statistic import shape_discrepancy


def crosscheck(data, meta, limit, amplitude_order, angle_order):
    # This bounded control has full positive-force prior support; no boundary strip.
    if (np.any(data[:,5] != 0) or np.any(data[:,3:5] < 0)
            or np.any(np.sum(data[:,3:5]**2,axis=1) <= 0)):
        raise ValueError('Crosscheck requires no bulge and full positive-force support')
    prior = PhysicalAnglePrior(meta,angle_order)
    nodes,weights = roots_hermitenorm(amplitude_order)
    weights /= np.sqrt(2*np.pi)

    def terms(z):
        shape = predict_velocity(data,1.,meta[2],meta[2],disk_ml=.5*10**(.1*z))
        center,precision,peak = amplitude_statistics(shape,data[:,1],data[:,2])
        expectation = float(prior.density(center+nodes/np.sqrt(precision))@weights)
        if expectation <= 0:
            return -np.inf,-np.inf
        denominator = float(norm.logpdf(z)+peak+.5*np.log(2*np.pi/precision)+np.log(expectation))
        discrepancy = shape_discrepancy(data[:,1],shape,data[:,2])
        return denominator,denominator+float(chi2.logsf(discrepancy,len(data)-1))

    denominator = adaptive_log_integral(lambda z:terms(z)[0],-limit,limit)
    numerator = adaptive_log_integral(lambda z:terms(z)[1],-limit,limit)
    # L <= product Gaussian peaks and 0 <= survival <= 1 bounds BOTH omitted tails.
    log_upper = -.5*float(np.sum(np.log(2*np.pi*data[:,2]**2)))
    log_absolute_tail = log_upper+np.log(2.)+norm.logsf(limit)
    for result in (denominator,numerator):
        result['log_relative_tail_bound'] = float(log_absolute_tail-result['log_integral'])
    return dict(limit=limit,amplitude_order=amplitude_order,angle_order=angle_order,
                denominator=denominator,numerator=numerator,
                probability=float(np.exp(numerator['log_integral']-denominator['log_integral'])))


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/derived/sparc-real-predictive-control-v1'
    design = json.loads((source/'design.json').read_text())
    reference = json.loads((source/'results.json').read_text())['runs'][-1]
    for path,digest in design['hashes'].items():
        assert hashlib.sha256((root/path).read_bytes()).hexdigest() == digest
    out = root/'data/derived/sparc-predictive-crosscheck-v1'
    out.mkdir(exist_ok=False)
    files = [source/'design.json',source/'results.json',Path(__file__),
             root/'scripts/sparc_adaptive_stellar.py',root/'scripts/sparc_forward_model.py']
    settings = [(24,64,256),(32,128,512)]
    (out/'design.json').write_text(json.dumps(dict(galaxy=design['galaxy'],settings=settings,
        hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
        gates=dict(log_integral_difference=.01,probability_difference=.001,
                   estimated_relative_error=1e-6,relative_tail_bound=1e-6),
        independence='Adaptive stellar integration and scalar forward model; shared amplitude reduction and angle prior'),indent=2)+'\n')
    runs = [crosscheck(np.array(design['data']),design['metadata'],*s) for s in settings]
    differences = [dict(denominator=abs(r['denominator']['log_integral']-reference['log_integral']),
                        numerator=abs(r['numerator']['log_integral']-reference['log_numerator']),
                        probability=abs(r['probability']-reference['probability'])) for r in runs]
    passed = all(max(d['denominator'],d['numerator'])<.01 and d['probability']<.001 for d in differences)
    passed = passed and all(r[k]['estimated_relative_error']<1e-6 and
        r[k]['log_relative_tail_bound']<np.log(1e-6) for r in runs for k in ('denominator','numerator'))
    result = dict(galaxy=design['galaxy'],runs=runs,fixed_rule_differences=differences,passed=bool(passed))
    (out/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
