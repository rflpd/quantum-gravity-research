"""Frozen BAO-trained, SN-held-out constant-w test; see dated contract."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
import gzip
import io
import json
import multiprocessing as mp
import os
from pathlib import Path
import platform
import shutil
import time

import numpy as np
import scipy
from scipy.linalg import cholesky, eigh, solve_triangular
from scipy.optimize import brentq, minimize, minimize_scalar
from scipy.stats import beta

from cross_probe_fetch import INDEX, RAW, ROOT, SOURCES, sha, validate

NODES, WEIGHTS = np.polynomial.legendre.leggauss(48)
STATE = None


def expansion(z, om, w=-1.0, radiation=0.0):
    a = 1 + np.asarray(z)
    return np.sqrt(om*a**3 + radiation*a**4 + (1-om-radiation)*a**(3*(1+w)))


def distance(z, om, w=-1.0, radiation=0.0, order=48):
    z = np.atleast_1d(z)
    nodes, weights = (NODES, WEIGHTS) if order == 48 else np.polynomial.legendre.leggauss(order)
    sample = z[:, None]*(nodes+1)/2
    return z/2 * ((1/expansion(sample, om, w, radiation)) @ weights)


def bao_shape(z, kinds, om, w=-1.0, radiation=0.0):
    dm = distance(z, om, w, radiation)
    dh = 1/expansion(z, om, w, radiation)
    choices = {'DM_over_rs': dm, 'DH_over_rs': dh, 'DV_over_rs': (z*dm*dm*dh)**(1/3)}
    if not set(kinds) <= choices.keys():
        raise ValueError('Unknown BAO observable')
    return np.array([choices[k][i] for i, k in enumerate(kinds)])


def sn_shape(z, zhel, om, w=-1.0, radiation=0.0, order=48):
    return 5*np.log10((1+zhel)*distance(z, om, w, radiation, order))


class OffsetGaussian:
    """Gaussian with one shared unrestricted additive offset integrated out."""
    def __init__(self, cov):
        cov = np.asarray(cov)
        if not np.all(np.isfinite(cov)) or not np.allclose(cov, cov.T, atol=1e-12, rtol=0):
            raise ValueError('Invalid/asymmetric covariance')
        self.L = cholesky(cov, lower=True)
        self.ones = self.whiten(np.ones(len(cov)))
        self.fisher = float(self.ones @ self.ones)
        self.normalization = float(2*np.log(np.diag(self.L)).sum()+np.log(self.fisher))

    def whiten(self, x):
        return solve_triangular(self.L, x, lower=True, check_finite=False)

    def score(self, residual):
        white = self.whiten(residual)
        offset = float(self.ones @ white / self.fisher)
        white = white-offset*self.ones
        chi = float(white @ white)
        return {'chi2': chi, 'offset': offset, 'normalized_score': chi+self.normalization}


class BAO:
    def __init__(self, z, kinds, cov):
        self.z, self.kinds = np.asarray(z), np.asarray(kinds)
        if not np.allclose(cov, cov.T, atol=1e-12, rtol=0):
            raise ValueError('BAO covariance asymmetric')
        self.L = cholesky(cov, lower=True)

    def profile(self, data, om, w=-1.0, radiation=0.0):
        shape = bao_shape(self.z, self.kinds, om, w, radiation)
        x = solve_triangular(self.L, shape, lower=True, check_finite=False)
        y = solve_triangular(self.L, data, lower=True, check_finite=False)
        amp = max(float(x@y/(x@x)), 0.0)
        r = y-amp*x
        return float(r@r), amp

    def fit(self, data, extended=False, radiation=0.0):
        base = minimize_scalar(lambda om: self.profile(data, om, radiation=radiation)[0],
            bounds=(0.1, 0.5), method='bounded', options={'xatol': 1e-11})
        if not base.success:
            raise RuntimeError('Baseline optimizer failure')
        trials = [dict(om=float(base.x), w=-1.0, chi2=float(base.fun), success=True,
                       message=str(base.message), start='nested_baseline')]
        if extended:
            for start in ((base.x, -0.95), (0.2, -0.6), (0.4, -0.8)):
                fit = minimize(lambda p: self.profile(data, *p, radiation=radiation)[0], start,
                    method='L-BFGS-B', bounds=((0.1, 0.5), (-1.0, -1/3)),
                    options={'ftol': 1e-12, 'gtol': 1e-7, 'maxiter': 500})
                trials.append(dict(om=float(fit.x[0]), w=float(fit.x[1]), chi2=float(fit.fun),
                    success=bool(fit.success), message=str(fit.message), start=list(start)))
            # A failed start cannot silently disappear from the audit or win selection.
            if not any(t['success'] for t in trials[1:]):
                start = min(trials[1:],key=lambda t:t['chi2'])
                fit = minimize(lambda p:self.profile(data,*p,radiation=radiation)[0],
                    [start['om'],start['w']],method='Powell',
                    bounds=((.1,.5),(-1.,-1/3)),
                    options={'xtol':1e-10,'ftol':1e-12,'maxiter':1000})
                trials.append(dict(om=float(fit.x[0]),w=float(fit.x[1]),chi2=float(fit.fun),
                    success=bool(fit.success),message=str(fit.message),
                    start=[start['om'],start['w']],method='Powell_fallback'))
                if not fit.success:
                    raise RuntimeError('All extended starts failed: '+json.dumps(trials))
        best = min((t for t in trials if t['success']), key=lambda t: t['chi2'])
        chi, amp = self.profile(data, best['om'], best['w'], radiation)
        return dict(om=best['om'], w=best['w'], A=amp, hr_d_Mpc=299792.458/(100*amp),
                    chi2=chi, boundary=bool(abs(best['w']+1)<1e-6 or abs(best['w']+1/3)<1e-6
                    or min(abs(best['om']-.1), abs(best['om']-.5))<1e-6), trials=trials)


def covariance(name):
    values = np.loadtxt(io.BytesIO(gzip.decompress((RAW/(name+'.gz')).read_bytes())))
    n = int(values[0])
    if values[0] != n or len(values) != n*n+1:
        raise ValueError('Covariance header/length mismatch')
    return values[1:].reshape(n, n)


def verify_sources():
    receipts = json.loads(INDEX.read_text())
    records = {r['id']: r for r in receipts['sources']}
    for name, _, size, blob in SOURCES:
        packed = (RAW/(name+'.gz')).read_bytes()
        payload = gzip.decompress(packed)
        validate(payload, size, blob)
        if sha(payload) != records[name]['sha256'] or sha(packed) != records[name]['compressed_sha256']:
            raise ValueError('Receipt hash mismatch')
    if receipts['contract_sha256'] != sha((ROOT/'docs/cross_probe_contract_20260922.md').read_bytes()):
        raise ValueError('Frozen contract changed')
    return receipts


def load_data():
    receipts = verify_sources()
    means = np.genfromtxt(gzip.open(RAW/'bao_mean.gz'), dtype=None, encoding='utf-8')
    z = np.array([row[0] for row in means])
    y = np.array([row[1] for row in means])
    kinds = np.array([row[2] for row in means])
    cov_b = np.loadtxt(gzip.open(RAW/'bao_cov.gz'))
    table = np.genfromtxt(gzip.open(RAW/'sn_table.gz'), names=True, dtype=None, encoding='utf-8')
    mask = table['zHD'] > 0.01
    full = covariance('sn_full')[np.ix_(mask, mask)]
    stat = covariance('sn_stat')[np.ix_(mask, mask)]
    calib = covariance('sn_calib')[np.ix_(mask, mask)]
    sn = table[mask]
    assert len(y) == 13 and len(table) == 1701
    diagnostics = dict(n_bao=len(y), n_original_sn_rows=len(table), n_sn_rows=len(sn),
        n_unique_sn=len(set(sn['CID'])), z_min=float(sn['zHD'].min()), z_max=float(sn['zHD'].max()),
        covariance_diagonal_medians={k: float(np.median(np.diag(v))) for k,v in
                                    [('full',full),('stat',stat),('calib',calib)]})
    # These are checks of release representation, not fits to magnitude residuals.
    k = (calib-stat)
    eig = eigh((k+k.T)/2, check_finite=True, eigvals_only=True)
    diagnostics['calib_minus_stat_eigen_min'] = float(eig[0])
    diagnostics['calib_minus_stat_eigen_max'] = float(eig[-1])
    diagnostics['calib_raw_eigen_min'] = float(eigh(calib, eigvals_only=True, subset_by_index=(0,0))[0])
    diagnostics['calib_representation'] = 'UNRESOLVED'
    alt = None
    # Do not repair or reinterpret a negative covariance without a documented rule.
    if eig[0] >= -1e-12 and np.median(np.diag(calib)) > .5*np.median(np.diag(stat)):
        diagnostics['calib_representation'] = 'CONSISTENT_WITH_STAT_PLUS_CALIB_NOT_DOCUMENTED'
        # Numerical compatibility alone does not establish semantic provenance.
    diagnostics['calibration_gate'] = 'INCOMPLETE_UNLESS_RELEASE_CONVENTION_VERIFIED'
    return dict(bao=BAO(z,kinds,cov_b), bao_data=y, sn=OffsetGaussian(full),
                sn_data=sn['m_b_corr'], z=sn['zHD'], zhel=sn['zHEL'], table=sn,
                full_cov=full, stat_cov=stat, calib_cov=calib, alt=alt,
                diagnostics=diagnostics, receipts=receipts)


def prediction(s, fit, radiation=0.0, order=48):
    return sn_shape(s['z'],s['zhel'],fit['om'],fit['w'],radiation,order)


def compare(s, bao_data, sn_data, radiation=0.0):
    base = s['bao'].fit(bao_data, radiation=radiation)
    ext = s['bao'].fit(bao_data, True, radiation)
    bscore = s['sn'].score(sn_data-prediction(s,base,radiation))
    escore = s['sn'].score(sn_data-prediction(s,ext,radiation))
    alt = None if s['alt'] is None else s['alt'].score(sn_data-prediction(s,base,radiation))
    return dict(baseline=base, extension=ext, sn_baseline=bscore, sn_extension=escore,
                calibration_alternative=alt, T=bscore['chi2']-escore['chi2'],
                T_calibration=None if alt is None else alt['normalized_score']-escore['normalized_score'])


def profile_interval(fun, x, lo=.1, hi=.5):
    target = fun(x)+1
    left = brentq(lambda p: fun(p)-target,lo,x) if fun(lo)>target else None
    right = brentq(lambda p: fun(p)-target,x,hi) if fun(hi)>target else None
    return [left, right]


def validate_baselines(s):
    base = s['bao'].fit(s['bao_data'])
    fun = lambda om: s['sn'].score(s['sn_data']-sn_shape(s['z'],s['zhel'],om))['chi2']
    sn = minimize_scalar(fun, bounds=(.1,.5), method='bounded', options={'xatol':1e-10})
    result = dict(bao=base, sn_om=float(sn.x), sn_chi2=float(sn.fun),
        sn_om_profile_delta_chi2_1=profile_interval(fun,sn.x),
        bao_om_profile_delta_chi2_1=profile_interval(lambda om:s['bao'].profile(s['bao_data'],om)[0],base['om']),
        published_bao_om=.2975, published_bao_hr_d_Mpc=101.54, published_sn_om=.334)
    result['pass'] = bool(sn.success and abs(base['om']-.2975)<.002 and
                         abs(base['hr_d_Mpc']-101.54)<.2 and abs(sn.x-.334)<.003)
    return result


def simulate(task):
    index, group, om, w, seed = task
    try:
        s = STATE
        rng = np.random.default_rng(seed)
        mean_b = 29.5*bao_shape(s['bao'].z,s['bao'].kinds,om,w)
        yb = mean_b+s['bao'].L@rng.standard_normal(len(mean_b))
        mean_s = sn_shape(s['z'],s['zhel'],om,w)
        ys = mean_s+s['sn'].L@rng.standard_normal(len(mean_s))
        result = compare(s,yb,ys)
        return dict(index=index, group=group, truth_om=om, truth_w=w, seed=seed,
                    success=True, **result)
    except Exception as exc:
        return dict(index=index,group=group,seed=seed,success=False,error=repr(exc))


def binomial_interval(count, total):
    return [0.0 if count == 0 else float(beta.ppf(.025,count,total-count+1)),
            1.0 if count == total else float(beta.ppf(.975,count+1,total-count))]


def summarize_toys(trials, observed):
    groups = {}
    null_scores = []
    for name in ['null_028','null_030','null_032']:
        rows = [t for t in trials if t['group']==name and t['success']]
        if len(rows) != 256:
            return {'complete':False,'reason':'simulation failure or incomplete run'}
        ts = np.array([t['T'] for t in rows])
        count = int(np.sum(ts >= observed['T']))
        threshold = float(np.quantile(ts,.99,method='higher'))
        null_scores.append(ts)
        groups[name] = dict(n=256, exceedances=count, p_plus_one=(count+1)/257,
            tail_probability_95_interval=binomial_interval(count,256),
            T_99_percentile=threshold, T_min=float(ts.min()),T_max=float(ts.max()),
            boundary_fraction=float(np.mean([t['extension']['boundary'] for t in rows])))
    injections = [t for t in trials if t['group']=='injection' and t['success']]
    if len(injections)!=256:
        return {'complete':False,'reason':'injection failure or incomplete run','null_groups':groups}
    # Use the declared finite-sample plus-one test, not an approximate percentile.
    successes = sum(t['T']>0 and max((1+int(np.sum(ts>=t['T'])))/257
                                    for ts in null_scores)<.01 for t in injections)
    return dict(complete=True,null_groups=groups,worst_grid_p=max(v['p_plus_one'] for v in groups.values()),
        injection_n=256,injection_primary_pass_count=successes,
        injection_primary_power=successes/256,
        injection_primary_power_95_interval=binomial_interval(successes,256),
        injection_note='Exact primary plus-one p<0.01 rule only; excludes unfinished calibration gate. Not global-null proof.')


def atomic_json(path, value):
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
    temp.replace(path)


def main():
    global STATE
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=32)
    parser.add_argument('--output',type=Path,default=ROOT/'data/derived/cross-probe-v1')
    args = parser.parse_args()
    if not 1<=args.workers<=32:
        raise ValueError('Worker cap32')
    if any(os.environ.get(v)!='1' for v in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS']):
        raise RuntimeError('Set OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1')
    if args.output.exists():
        raise RuntimeError('Output already exists; preserve it and explicitly choose a replay directory')
    if shutil.disk_usage(ROOT).free < 100*1024**3+200*1024**2:
        raise RuntimeError('Disk floor')
    args.output.mkdir(parents=True)
    started=time.monotonic()
    meta=dict(started_utc=datetime.now(timezone.utc).isoformat(), workers=args.workers,
        python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
        contract_sha256=sha((ROOT/'docs/cross_probe_contract_20260922.md').read_bytes()),
        code_sha256=sha(Path(__file__).read_bytes()),
        source_receipt_sha256=sha(INDEX.read_bytes()),status='STARTED')
    atomic_json(args.output/'run.json',meta)
    (args.output/'analysis_executed.py').write_bytes(Path(__file__).read_bytes())
    (args.output/'fetch_executed.py').write_bytes((ROOT/'scripts/cross_probe_fetch.py').read_bytes())
    try:
        STATE=load_data()
        atomic_json(args.output/'data_checks.json',STATE['diagnostics'])
        validation=validate_baselines(STATE)
        atomic_json(args.output/'baseline_validation.json',validation)
        print('Baseline validation',json.dumps(validation),flush=True)
        if not validation['pass']:
            raise RuntimeError('Published baseline gate failed; interpretation blocked')
        observed=compare(STATE,STATE['bao_data'],STATE['sn_data'])
        atomic_json(args.output/'observed.json',observed)
        print('Held-out T',observed['T'],flush=True)
        np.savez_compressed(args.output/'predictions.npz',cid=STATE['table']['CID'],
            survey=STATE['table']['IDSURVEY'],zHD=STATE['z'],zHEL=STATE['zhel'],
            mag=STATE['sn_data'],baseline=prediction(STATE,observed['baseline']),
            extension=prediction(STATE,observed['extension']))
        radiation=compare(STATE,STATE['bao_data'],STATE['sn_data'],radiation=.00009)
        quadrature=max(float(np.max(np.abs(prediction(STATE,observed[m],order=96)-
                                   prediction(STATE,observed[m])))) for m in ['baseline','extension'])
        numeric=dict(radiation_om_r=.00009,radiation_comparison=radiation,
            max_48_vs_96_magnitude_difference=quadrature,
            conclusion_sign_stable=bool((radiation['T']>0)==(observed['T']>0)))
        atomic_json(args.output/'numerics.json',numeric)
        groups=[('null_028',.28,-1),('null_030',.30,-1),('null_032',.32,-1),('injection',.30,-.8)]
        seeds=np.random.SeedSequence(20260922).spawn(1024)
        tasks=[]
        for group,om,w in groups:
            for _ in range(256):
                i=len(tasks)
                tasks.append((i,group,om,w,[int(x) for x in seeds[i].generate_state(4)]))
        atomic_json(args.output/'tasks.json',tasks)
        trials=[]
        # Fork shares read-only covariance factors; each process has native threads=1.
        with ProcessPoolExecutor(max_workers=args.workers,mp_context=mp.get_context('fork')) as pool:
            with (args.output/'trials.jsonl').open('w') as out:
                for result in pool.map(simulate,tasks,chunksize=4):
                    trials.append(result)
                    out.write(json.dumps(result,allow_nan=False)+'\n')
                    out.flush()
                    if len(trials)%128==0:
                        print('Simulations',len(trials),'/1024',flush=True)
                    if time.monotonic()-started>3600:
                        raise RuntimeError('Wall-time budget exceeded')
        summary=summarize_toys(trials,observed)
        primary_pass=bool(summary.get('complete') and observed['T']>0 and summary['worst_grid_p']<.01)
        calibration_pass=bool(observed['T_calibration'] is not None and observed['T_calibration']>0)
        survivor=bool(primary_pass and calibration_pass and numeric['conclusion_sign_stable'] and quadrature<1e-6)
        if not summary.get('complete'):
            status='INCOMPLETE_SIMULATION_VALIDATION'
        elif survivor:
            status='FOLLOWUP_LEAD_NOT_DISCOVERY'
        elif primary_pass:
            status='INCOMPLETE_CALIBRATION_OR_NUMERICAL_GATE'
        else:
            status='CANDIDATE_FAILS_PRIMARY_TEST'
        result=dict(status=status,observed=observed,validation=validation,simulation_summary=summary,
                    primary_pass=primary_pass,calibration_pass=calibration_pass,
                    calibration_gate=STATE['diagnostics']['calibration_gate'],numerics=numeric,
                    caution='Known restricted extension. No claim of new physics or unification.')
        atomic_json(args.output/'result.json',result)
        meta.update(status=status,elapsed_seconds=time.monotonic()-started,
            finished_utc=datetime.now(timezone.utc).isoformat(),artifacts={
                p.name:sha(p.read_bytes()) for p in sorted(args.output.iterdir()) if p.is_file() and p.name!='run.json'})
        atomic_json(args.output/'run.json',meta)
        print(json.dumps(dict(status=status,primary_pass=primary_pass,simulation_summary=summary)),flush=True)
    except Exception as exc:
        meta.update(status='FAILED_RETAINED',error=repr(exc),elapsed_seconds=time.monotonic()-started)
        atomic_json(args.output/'run.json',meta)
        raise


if __name__=='__main__':
    main()
