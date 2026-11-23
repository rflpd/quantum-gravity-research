"""Frozen BAO-shape prediction on CC measurements; no cosmology refitting."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from datetime import datetime, timezone
import io
import json
import multiprocessing as mp
import os
from pathlib import Path
import shutil
import time

import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.special import log_ndtr

from cross_probe_analysis import atomic_json, binomial_interval, expansion
from cross_probe_fetch import ROOT, sha, validate
from cross_probe_followup_sources import INDEX, RAW, payload

CONTRACT=ROOT/'docs/chronometer_prediction_contract_20260922.md'
PREVIOUS=ROOT/'data/derived/cross-probe-v1-final'
STATE=None


def log_cdf_interval(lo,hi):
    if hi<=lo:
        raise ValueError('Empty integration interval')
    if lo>0:
        a,b=log_ndtr(-lo),log_ndtr(-hi)
    else:
        a,b=log_ndtr(hi),log_ndtr(lo)
    return float(a+np.log(-np.expm1(b-a)))


class AmplitudeLikelihood:
    def __init__(self,shape,cov,bounds=(20.,120.)):
        self.shape=np.asarray(shape)
        self.bounds=bounds
        if not np.isfinite(cov).all() or not np.allclose(cov,cov.T,rtol=0,atol=1e-12):
            raise ValueError('Invalid covariance')
        self.L=cholesky(cov,lower=True)
        self.x=self.whiten(shape)
        self.fisher=float(self.x@self.x)
        self.logdet=float(2*np.log(np.diag(self.L)).sum())
        if self.fisher<=0 or bounds[1]<=bounds[0]:
            raise ValueError('Unidentified amplitude or invalid prior')

    def whiten(self,data):
        return solve_triangular(self.L,data,lower=True,check_finite=False)

    def score(self,data):
        y=self.whiten(data)
        h=float(self.x@y/self.fisher)
        r=y-h*self.x
        chi=float(r@r)
        sigma=1/np.sqrt(self.fisher)
        logmass=log_cdf_interval((self.bounds[0]-h)/sigma,(self.bounds[1]-h)/sigma)
        score=chi+self.logdet+np.log(self.fisher)+2*np.log(self.bounds[1]-self.bounds[0])-2*logmass
        return dict(score=float(score),chi2=chi,H0_unconstrained_profile=h,H0_conditional_sigma=float(sigma),
                    log_prior_interval_mass=logmass,profile_inside_prior=bool(self.bounds[0]<h<self.bounds[1]))


def systematic_covariance(z,h,err,templates):
    if not np.all(np.diff(templates[:,0])>0):
        raise ValueError('Template grid must be increasing')
    if np.any(z<templates[0,0]) or np.any(z>templates[-1,0]):
        raise ValueError('No extrapolation or endpoint clamping')
    modes={name:h*np.interp(z,templates[:,0],templates[:,col])/100
           for name,col in [('imf',1),('sps',3),('sps_ooo',4)]}
    diagonal=np.diag(err**2)
    common=diagonal+np.outer(modes['imf'],modes['imf'])
    nominal=common+np.outer(modes['sps_ooo'],modes['sps_ooo'])
    full=common+np.outer(modes['sps'],modes['sps'])
    return nominal,full,modes


def prepare():
    receipts=json.loads(INDEX.read_text())
    for r in receipts['sources']:
        data=payload(r['id'])
        assert sha(data)==r['sha256']
        assert sha((RAW/(r['id']+'.gz')).read_bytes())==r['compressed_sha256']
        if 'git_blob_sha1' in r:
            validate(data,r['bytes'],r['git_blob_sha1'])
    old=json.loads((PREVIOUS/'run.json').read_text())
    assert sha((PREVIOUS/'observed.json').read_bytes())==old['artifacts']['observed.json']
    fitted=json.loads((PREVIOUS/'observed.json').read_text())
    rows=list(csv.reader(l for l in payload('cc_data').decode().splitlines() if l.strip() and not l.startswith('#')))
    if any(len(r)!=6 for r in rows):
        raise ValueError('Expected z,H,error,stat,metallicity,reference columns')
    data=np.array([[float(v) for v in r[:5]] for r in rows])
    references=[r[5].strip() for r in rows]
    templates=np.loadtxt(io.BytesIO(payload('cc_systematics')))
    mask=(data[:,0]>=templates[0,0]) & (data[:,0]<=templates[-1,0])
    z,h,err=data[mask,:3].T
    if len(np.unique(z))<3 or np.any(err<=0) or not np.isfinite(data).all():
        raise ValueError('Unusable CC data')
    nominal,full,modes=systematic_covariance(z,h,err,templates)
    # Independent literal-loop reconstruction of the released covariance recipe.
    manual=np.zeros_like(nominal)
    for i in range(len(z)):
        for j in range(len(z)):
            manual[i,j]=(err[i]**2 if i==j else 0)+modes['imf'][i]*modes['imf'][j]+modes['sps_ooo'][i]*modes['sps_ooo'][j]
    assert np.max(abs(manual-nominal))<1e-10
    shapes={key:expansion(z,fitted[key]['om'],fitted[key]['w']) for key in ['baseline','extension']}
    likelihoods=dict(baseline=AmplitudeLikelihood(shapes['baseline'],nominal),
        extension=AmplitudeLikelihood(shapes['extension'],nominal),
        calibration=AmplitudeLikelihood(shapes['baseline'],full))
    selections=[dict(original_index=i,z=float(r[0]),H=float(r[1]),error_H=float(r[2]),reference=references[i],
        selected=bool(mask[i]),reason='within template support' if mask[i] else 'outside template support')
        for i,r in enumerate(data)]
    return dict(z=z,h=h,nominal=nominal,full=full,modes=modes,shapes=shapes,
        likelihoods=likelihoods,models={k:{p:fitted[k][p] for p in ['om','w']} for k in shapes},
        selections=selections,template_support=[float(templates[0,0]),float(templates[-1,0])],
        covariance_loop_max_difference=float(np.max(abs(manual-nominal))))


def scores(state,y):
    result={name:like.score(y) for name,like in state['likelihoods'].items()}
    result['T']=result['baseline']['score']-result['extension']['score']
    result['T_calibration']=result['calibration']['score']-result['extension']['score']
    return result


def tasks():
    cases=[]
    children=np.random.SeedSequence(2026092202).spawn(4096)
    for covariance in ['nominal','full']:
        for h0 in [60,70,80]:
            for _ in range(512):
                i=len(cases)
                cases.append(dict(index=i,group=f'null_{covariance}_{h0}',model='baseline',covariance=covariance,H0=h0,
                    seed=[int(x) for x in children[i].generate_state(4)]))
    for _ in range(1024):
        i=len(cases)
        cases.append(dict(index=i,group='injection',model='extension',covariance='nominal',H0=70,
            seed=[int(x) for x in children[i].generate_state(4)]))
    return cases


def simulate(case):
    rng=np.random.default_rng(case['seed'])
    L=STATE['likelihoods']['calibration' if case['covariance']=='full' else 'baseline'].L
    y=case['H0']*STATE['shapes'][case['model']]+L@rng.standard_normal(len(L))
    return dict(**case,**scores(STATE,y))


def summary(trials,observed):
    names=sorted(set(r['group'] for r in trials if r['group'].startswith('null')))
    if len(trials)!=4096 or len(names)!=6 or len(set(r['index'] for r in trials))!=4096:
        raise ValueError('Incomplete or duplicated trials')
    groups={}
    nulls=[]
    for name in names:
        values=np.array([r['T'] for r in trials if r['group']==name])
        if len(values)!=512:
            raise ValueError('Wrong group size')
        count=int(np.sum(values>=observed['T']))
        groups[name]=dict(n=512,exceedances=count,p_plus_one=(1+count)/513,
            tail_probability_95_interval=binomial_interval(count,512))
        nulls.append(values)
    primary=0
    calibration=0
    for trial in (r for r in trials if r['group']=='injection'):
        passed=trial['T']>0 and max((1+np.sum(v>=trial['T']))/513 for v in nulls)<.01
        primary+=int(passed)
        calibration+=int(passed and trial['T_calibration']>0)
    return dict(nulls=groups,worst_grid_p=max(g['p_plus_one'] for g in groups.values()),
        injection_n=1024,primary_power_count=primary,primary_power=primary/1024,
        primary_power_95_interval=binomial_interval(primary,1024),
        power_with_CC_calibration_count=calibration,power_with_CC_calibration=calibration/1024,
        qualification='Conditional on fixed trained curves and released Gaussian covariance. SN gate not included.')


def main():
    global STATE
    parser=argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=32)
    parser.add_argument('--output',type=Path,default=ROOT/'data/derived/chronometer-prediction-v1')
    args=parser.parse_args()
    if not 1<=args.workers<=32:
        raise ValueError('Worker bounds')
    if any(os.environ.get(x)!='1' for x in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS']):
        raise RuntimeError('Set native numerical threads to1')
    if args.output.exists():
        raise RuntimeError('Preserve existing outputs')
    if shutil.disk_usage(ROOT).free<100*1024**3+100*1024**2:
        raise RuntimeError('Disk floor')
    started=time.monotonic()
    args.output.mkdir(parents=True)
    meta=dict(status='STARTED',started_utc=datetime.now(timezone.utc).isoformat(),workers=args.workers,
        contract_sha256=sha(CONTRACT.read_bytes()),code_sha256=sha(Path(__file__).read_bytes()),
        source_receipt_sha256=sha(INDEX.read_bytes()),training_prediction_sha256=sha((PREVIOUS/'observed.json').read_bytes()))
    atomic_json(args.output/'run.json',meta)
    try:
        STATE=prepare()
        atomic_json(args.output/'selection.json',STATE['selections'])
        forecast={}
        for cov,key in [('nominal','baseline'),('full','calibration')]:
            noncentrality=STATE['likelihoods'][key].score(70*STATE['shapes']['extension'])['chi2']
            forecast[cov]=dict(profiled_shape_distance_squared=noncentrality,
                profiled_shape_distance=float(np.sqrt(noncentrality)),
                uniform_error_reduction_for_distance_3=float(3/np.sqrt(noncentrality)))
        atomic_json(args.output/'sensitivity_before_scoring.json',forecast)
        print('Sensitivity',json.dumps(forecast),flush=True)
        observed=scores(STATE,STATE['h'])
        atomic_json(args.output/'observed.json',observed)
        print('Observed',json.dumps(observed),flush=True)
        np.savez_compressed(args.output/'inputs_predictions.npz',z=STATE['z'],H=STATE['h'],
            covariance_nominal=STATE['nominal'],covariance_full_sps=STATE['full'],
            E_baseline=STATE['shapes']['baseline'],E_extension=STATE['shapes']['extension'],**STATE['modes'])
        cases=tasks()
        atomic_json(args.output/'tasks.json',cases)
        records=[]
        with ProcessPoolExecutor(max_workers=args.workers,mp_context=mp.get_context('fork')) as pool:
            with (args.output/'trials.jsonl').open('w') as f:
                for r in pool.map(simulate,cases,chunksize=64):
                    records.append(r)
                    f.write(json.dumps(r,allow_nan=False)+'\n')
                    if len(records)%1024==0:
                        f.flush()
                        print('Cases',len(records),'/4096',flush=True)
                    if time.monotonic()-started>3600:
                        raise RuntimeError('Computation time limit')
        calibration=summary(records,observed)
        cc_pass=bool(observed['T']>0 and calibration['worst_grid_p']<.01 and observed['T_calibration']>0)
        result=dict(status='NOT_PROMOTED_UNRESOLVED_SN_GATE' if cc_pass else 'RETIRE_THIS_DISCOVERY_CANDIDATE',
            interpretation='No new physics. Not an exclusion of quintessence.',CC_test_pass=cc_pass,
            SN_calibration_gate='UNRESOLVED',selected_rows=len(STATE['z']),models=STATE['models'],
            observed=observed,simulations=calibration,forecast=forecast,
            covariance_loop_max_difference=STATE['covariance_loop_max_difference'],
            template_support=STATE['template_support'],
            provenance_limit='Distinct observable, not certified object-disjoint or fully cross-covariance-independent.')
        atomic_json(args.output/'result.json',result)
        (args.output/'analysis_executed.py').write_bytes(Path(__file__).read_bytes())
        (args.output/'sources_at_execution.json').write_bytes(INDEX.read_bytes())
        meta.update(status=result['status'],elapsed_seconds=time.monotonic()-started,
            artifacts={p.name:sha(p.read_bytes()) for p in sorted(args.output.iterdir()) if p.is_file() and p.name!='run.json'})
        atomic_json(args.output/'run.json',meta)
        print(json.dumps(result,indent=2),flush=True)
    except Exception as exc:
        meta.update(status='FAILED_RETAINED',error=repr(exc))
        atomic_json(args.output/'run.json',meta)
        raise


if __name__=='__main__':
    main()
