#!/usr/bin/env python3
"""Frozen moderate-charge RN reproduction pilot; no observations or theory scan."""

import argparse
from datetime import datetime, timezone
import fcntl
import hashlib
import importlib.metadata
import itertools
import json
import multiprocessing as multiprocessing
import os
from pathlib import Path
import resource
import shutil
import time
import traceback

for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[key] = '1'

import mpmath as mp
from rn_equations import (axial_identity, chebyshev, environment, frequency_identity,
    norm_residual, offgrid_residual, pencil, read_equations, refine, sampled, seed_mode)

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT/'config/discovery_rn_response_pilot_v1.json'
CONTRACT = ROOT/'docs/rn_response_pilot_contract_20260918.md'
CONFIG_HASH = 'e6c79966e3d92b68d97026daa48a5e3cc167c70c2c8a023ed7899dff2f684be0'
CONTRACT_HASH = '5fbacab7a1ed05578d3a4223107ed2b6d1384c977f0c171b4d1d264a09d60209'
ZIP = ROOT/'data/raw/physics-bridge-references/dirac-response-audit-v1/boyce_santos_13130_2025_27719_MOESM1_ESM.zip'
ZIP_HASH = '23bf4c2ba8705f3b2989f73ed5f3fd83b9791d587b5d8b4186b6d03eabc2e35b'
OUTPUT = ROOT/'data/derived/rn-response-pilot-v1'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path,value):
    with Path(path).open('x') as stream:
        json.dump(value,stream,indent=2,allow_nan=False)
        stream.write('\n')


def load_configuration():
    if digest(CONFIG)!=CONFIG_HASH or digest(CONTRACT)!=CONTRACT_HASH:
        raise ValueError('Frozen pilot manifest/contract changed')
    config = json.loads(CONFIG.read_text())
    for path,expected in config['dependencies'].items():
        if digest(ROOT/path)!=expected:
            raise ValueError(f'Frozen dependency changed: {path}')
    if shutil.disk_usage(ROOT).free < config['resources']['free_disk_bytes_min']:
        raise ValueError('Free-space reserve violated')
    if importlib.metadata.version('mpmath') != '1.3.0':
        raise ValueError('Unexpected arithmetic dependency version')
    wheel = ROOT/'data/raw/physics-bridge-references/rn-pilot-dependency-v1/mpmath-1.3.0-py3-none-any.whl'
    if digest(wheel)!=config['resources']['dependency_wheel_sha256']:
        raise ValueError('Dependency wheel hash mismatch')
    if wheel.stat().st_size!=config['resources']['dependency_wheel_bytes']:
        raise ValueError('Dependency wheel size mismatch')
    return config


def pair(z):
    return [mp.nstr(mp.re(z),mp.mp.dps),mp.nstr(mp.im(z),mp.mp.dps)]


def unpair(value):
    return mp.mpc(*value)


def baseline_chain(job,config,directory):
    parity,degree,dps = job['parity'],job['degree'],job['dps']
    mp.mp.dps = dps
    eq = read_equations(ZIP,ZIP_HASH)
    freq = read_equations(ZIP,ZIP_HASH,response=True,parity=parity,coefficients=())
    ys,D,D2 = chebyshev(degree)
    target = unpair(config['baseline']['reference_omega'])
    cases = []
    for Q in config['background']['Q']:
        started = time.monotonic()
        K,scale = pencil(eq,parity,Q,ys,D,D2)
        omega,Y = seed_mode(K,target)
        seed_distance = abs(omega-target)
        if seed_distance > mp.mpf(config['baseline']['continuation_step_max']):
            raise ValueError('Seed jumped outside continuation radius')
        omega,Y,residual,iterations = refine(K,omega,Y,
            mp.mpf(config['baseline']['newton_residual_max']),config['baseline']['max_newton_iterations'])
        case = {**job,'Q':Q,'omega':pair(omega),'Y':[pair(v) for v in Y],
            'collocation_relative_residual':str(residual),'newton_iterations':iterations,
            'continuation_distance':str(abs(omega-target)),'seed_distance':str(seed_distance),
            'offgrid_relative_residual':str(offgrid_residual(eq,parity,Q,omega,ys,Y)),
            'axial_coefficient_identity':str(axial_identity(eq,Q,omega)),
            'frequency_identity':str(frequency_identity(eq,freq,parity,Q,omega)),
            'elapsed_seconds':time.monotonic()-started}
        filename = f'baseline_{parity}_n{degree}_p{dps}_Q{Q}.json'
        write_json(directory/filename,case)
        cases.append(filename)
        target = omega
    return {'cases':cases,'expression_hashes':{k:v.sha256 for k,v in {**eq,**freq}.items()}}


def response_case(job,config,directory):
    parity,degree,dps,Q = (job[k] for k in ('parity','degree','dps','Q'))
    mp.mp.dps = dps
    base = json.loads((directory/f'baseline_{parity}_n{degree}_p{dps}_Q{Q}.json').read_text())
    omega,Y = unpair(base['omega']),mp.matrix([unpair(v) for v in base['Y']])
    eq = read_equations(ZIP,ZIP_HASH,parity=parity)
    forcing = read_equations(ZIP,ZIP_HASH,response=True,parity=parity)
    ys,D,D2 = chebyshev(degree)
    K,scale = pencil(eq,parity,Q,ys,D,D2)
    L = K[0]+omega*K[1]+omega**2*K[2]
    DY = D*Y
    env = environment(Q,omega,None)
    a = sampled(forcing[rf'a\[Omega]2{parity}'],env,ys)
    b = sampled(forcing[rf'b\[Omega]2{parity}'],env,ys)
    h = mp.matrix([(a[i]*Y[i]+b[i]*DY[i])/scale[i] for i in range(len(ys))])
    n = len(ys)
    J = mp.matrix(n+1)
    J[:n,:n] = L
    J[:n,n] = -h
    J[n,0] = 1
    responses = {}
    for c in config['response']['coefficients']:
        a = sampled(forcing[f'a0microcan2{parity}c{c}'],env,ys)
        b = sampled(forcing[f'b0microcan2{parity}c{c}'],env,ys)
        rhs = mp.matrix([(a[i]*Y[i]+b[i]*DY[i])/scale[i] for i in range(n)]+[0])
        solution = mp.lu_solve(J,rhs)
        responses[str(c)] = {'delta_omega':pair(solution[n]),
            'linear_relative_residual':str(norm_residual(J,solution,rhs)),
            'zeta':[pair(v) for v in solution[:n,0]]}
    result = {**job,'omega':pair(omega),'responses':responses,
        'frequency_identity':str(frequency_identity(eq,forcing,parity,Q,omega)),
        'expression_hashes':{k:v.sha256 for k,v in forcing.items()}}
    filename = f'response_{parity}_n{degree}_p{dps}_Q{Q}.json'
    write_json(directory/filename,result)
    return {'cases':[filename]}


def worker(stage,job,config,directory,record):
    started = time.monotonic()
    try:
        result = (baseline_chain if stage=='baseline' else response_case)(job,config,directory)
        result['status'] = 'COMPLETE'
    except Exception as error:
        result = {'status':'FAILED_PRESERVED','error':f'{type(error).__name__}: {error}',
                  'traceback':traceback.format_exc()}
    result.update(job=job,stage=stage,elapsed_seconds=time.monotonic()-started,
                  peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024)
    write_json(record,result)


def run_jobs(stage,jobs,config,directory,deadline,used):
    ctx = multiprocessing.get_context('spawn')
    pending = list(enumerate(jobs))
    active,results = {},[]
    limits = config['resources']
    try:
        while pending or active:
            while pending and len(active)<limits['workers_max']:
                index,job = pending.pop(0)
                record = directory/f'{stage}_job_{index:02d}.json'
                proc = ctx.Process(target=worker,args=(stage,job,config,directory,record))
                proc.start()
                active[index] = (proc,time.monotonic(),record)
            now = time.monotonic()
            if now>deadline or used+sum(now-v[1] for v in active.values())>limits['aggregate_worker_seconds_max']:
                raise TimeoutError('Frozen aggregate/batch time ceiling exceeded')
            if any(now-v[1]>limits['worker_wall_seconds_max'] for v in active.values()):
                raise TimeoutError('Frozen worker time ceiling exceeded')
            if sum(p.stat().st_size for p in directory.glob('*') if p.is_file())>limits['output_bytes_max']:
                raise ValueError('Pilot output ceiling exceeded')
            for index,(proc,started,record) in list(active.items()):
                if proc.is_alive():
                    continue
                proc.join()
                used += now-started
                result = json.loads(record.read_text()) if record.exists() else {'status':'FAILED_PRESERVED','error':f'Worker exit {proc.exitcode}'}
                if proc.exitcode != 0:
                    result = {**result,'status':'FAILED_PRESERVED','process_exitcode':proc.exitcode}
                results.append(result)
                del active[index]
                print(f'{stage} job {index+1}/{len(jobs)}: {result["status"]}',flush=True)
            time.sleep(.1)
    finally:
        for proc,_,_ in active.values():
            if proc.is_alive():
                proc.terminate()
            proc.join()
    return results,used


def baseline_gate(config,directory,reference):
    mp.mp.dps = 65
    records = [json.loads(p.read_text()) for p in directory.glob('baseline_*_n*_p*_Q*.json')]
    index = {(r['parity'],r['degree'],r['dps'],r['Q']):r for r in records}
    b = config['baseline']
    checks = []
    def check(name,value,limit):
        checks.append({'name':name,'value':str(value),'limit':str(limit),'pass':bool(value<=mp.mpf(limit))})
    expected = len(config['background']['Q'])*len(config['background']['parities'])*len(b['degrees'])*len(b['decimal_precisions'])
    check('missing_case_count',abs(expected-len(records)),0)
    if len(records)!=expected:
        return {'pass':False,'checks':checks}
    for r in records:
        tag = f"{r['parity']}_n{r['degree']}_p{r['dps']}_Q{r['Q']}"
        for key,limit in [('collocation_relative_residual','newton_residual_max'),
                          ('offgrid_relative_residual','offgrid_relative_residual_max'),
                          ('continuation_distance','continuation_step_max'),
                          ('axial_coefficient_identity','coefficient_identity_relative_max'),
                          ('frequency_identity','coefficient_identity_relative_max')]:
            check(tag+':'+key,mp.mpf(r[key]),b[limit])
    nlo,nhi = b['degrees'][-2:]
    plo,phi = b['decimal_precisions']
    for parity,Q in itertools.product(config['background']['parities'],config['background']['Q']):
        top = index[parity,nhi,phi,Q]
        w = unpair(top['omega'])
        check(f'{parity}_Q{Q}:grid_drift',abs(w-unpair(index[parity,nlo,phi,Q]['omega'])),b['grid_drift_max'])
        check(f'{parity}_Q{Q}:precision_drift',abs(w-unpair(index[parity,nhi,plo,Q]['omega'])),b['precision_drift_max'])
        check(f'{parity}_Q{Q}:parity_difference',abs(w-unpair(index['plus' if parity=='minus' else 'minus',nhi,phi,Q]['omega'])),b['parity_difference_max'])
        if Q=='0':
            check(f'{parity}:reference_difference',abs(w-unpair(reference['omega'])),b['reference_difference_max'])
    return {'pass':all(c['pass'] for c in checks),'checks':checks}


def response_gate(config,directory):
    mp.mp.dps = 65
    records = [json.loads(p.read_text()) for p in directory.glob('response_*_n*_p*_Q*.json')]
    index = {(r['parity'],r['degree'],r['dps'],r['Q']):r for r in records}
    b = config['response']
    checks = []
    def check(name,value,limit):
        checks.append({'name':name,'value':str(value),'limit':str(limit),'pass':bool(value<=limit)})
    check('missing_case_count',abs(16-len(records)),mp.mpf(0))
    if len(records)!=16:
        return {'pass':False,'checks':checks}
    for r in records:
        tag = f"{r['parity']}_n{r['degree']}_p{r['dps']}_Q{r['Q']}"
        d = {c:unpair(v['delta_omega']) for c,v in r['responses'].items()}
        scale = max(abs(v) for v in d.values())
        limit = mp.mpf(b['null_absolute_max'])+mp.mpf(b['null_relative_max'])*scale
        check(tag+':c4_null',abs(d['4']),limit)
        check(tag+':field_redefinition_null',abs(d['5']+d['7']/2-2*d['8']),limit)
        if r['parity']=='plus':
            check(tag+':axion_null',abs(d['7']-2*d['8']),limit)
        for c,v in r['responses'].items():
            check(tag+':linear_residual_c'+c,mp.mpf(v['linear_relative_residual']),mp.mpf(b['linear_relative_residual_max']))
        check(tag+':frequency_identity',mp.mpf(r['frequency_identity']),mp.mpf(config['baseline']['coefficient_identity_relative_max']))
    for parity,Q,c in itertools.product(config['background']['parities'],b['Q'],map(str,b['coefficients'])):
        high = unpair(index[parity,48,55,Q]['responses'][c]['delta_omega'])
        for kind,n,p in (('grid',36,55),('precision',48,35)):
            low = unpair(index[parity,n,p,Q]['responses'][c]['delta_omega'])
            limit = mp.mpf(b[kind+'_absolute_max'])+mp.mpf(b[kind+'_relative_max'])*max(abs(high),abs(low))
            check(f'{parity}_Q{Q}_c{c}:{kind}_drift',abs(high-low),limit)
    return {'pass':all(c['pass'] for c in checks),'checks':checks}


def matching_report(config,directory):
    result = []
    for parity,Q in itertools.product(config['background']['parities'],config['response']['Q']):
        r = json.loads((directory/f'response_{parity}_n48_p55_Q{Q}.json').read_text())
        w = unpair(r['omega'])
        d = {c:unpair(v['delta_omega']) for c,v in r['responses'].items()}
        # At kappa4^2=2: c7 -> (d0,d6,d9)=(2,0,0); c8 -> (1,0,1/2).
        w0,w9 = d['7']/2,2*d['8']-d['7']
        w6 = d['6']-w0-2*w9
        factor = abs(mp.re(w))/mp.im(w)**2
        R0,R6,R9 = [factor*mp.im(v) for v in (w0,w6,w9)]
        result.append({'parity':parity,'Q':Q,'R0_R6_R9':[str(v) for v in (R0,R6,R9)],
            'dirac_H_A_B':[str(v) for v in (R0+R9,-24*R0+2*R6-22*R9,16*R0+28*R9)],
            'scalar_H_A_B':[str(v) for v in (R0+R9,-3*R0-R6-4*R9,7*R0+R9)],
            'definition':'rho = H*H_coefficient + A*A_coefficient + B*B_coefficient at M=1; no H,m,e specified'})
    return {'rows':result,'limitation':'Numerical leading-order response coefficients at four unblinded development settings; not EFT error bounds or discovery'}


def run():
    config = load_configuration()
    OUTPUT.mkdir(parents=True,exist_ok=True)
    with (OUTPUT/'.pilot.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        now = datetime.now(timezone.utc)
        directory = OUTPUT/f'run_{now.strftime("%Y%m%dT%H%M%S%fZ")}'
        directory.mkdir()
        report = {'created_utc':now.isoformat(),'config_sha256':CONFIG_HASH,'contract_sha256':CONTRACT_HASH,
                  'code_sha256':{str(p.relative_to(ROOT)):digest(p) for p in (Path(__file__),ROOT/'scripts/rn_equations.py')},
                  'versions':{name:importlib.metadata.version(name) for name in ('numpy','scipy','mpmath','qnm')},
                  'status':'STARTED','workers_max':config['resources']['workers_max'],'inner_threads':1}
        write_json(directory/'inputs.json',report)
        started,used = time.monotonic(),0.
        deadline = started+config['resources']['batch_wall_seconds_max']
        try:
            from qnm.schwarzschild.overtonesequence import SchwOvertoneSeq
            seq = SchwOvertoneSeq(s=-2,l=2,n_max=0,tol=1e-12)
            seq.find_sequence()
            mp.mp.dps = 55
            reference = {'omega':pair(seq.omega[0]),'cf_error':float(seq.cf_err[0]),'cf_depth':int(seq.n_frac[0]),
                         'method':'qnm.SchwOvertoneSeq, fresh continued-fraction solve, not our collocation'}
            write_json(directory/'reference.json',reference)
            jobs = [dict(parity=p,degree=n,dps=d) for p,n,d in itertools.product(config['background']['parities'],config['baseline']['degrees'],config['baseline']['decimal_precisions'])]
            report['baseline_jobs'],used = run_jobs('baseline',jobs,config,directory,deadline,used)
            gate = baseline_gate(config,directory,reference)
            write_json(directory/'baseline_gate.json',gate)
            if not gate['pass'] or any(r['status']!='COMPLETE' for r in report['baseline_jobs']):
                report['status'] = 'STOP_BASELINE_GATE_FAILED'
            else:
                jobs = [dict(parity=p,degree=n,dps=d,Q=q) for p,n,d,q in itertools.product(config['background']['parities'],config['response']['degrees'],config['response']['decimal_precisions'],config['response']['Q'])]
                report['response_jobs'],used = run_jobs('response',jobs,config,directory,deadline,used)
                gate = response_gate(config,directory)
                write_json(directory/'response_gate.json',gate)
                if not gate['pass'] or any(r['status']!='COMPLETE' for r in report['response_jobs']):
                    report['status'] = 'STOP_RESPONSE_GATE_FAILED'
                else:
                    write_json(directory/'matching.json',matching_report(config,directory))
                    report['status'] = 'BOUNDED_BASELINE_AND_RESPONSE_CONTROLS_PASS'
        except Exception as error:
            report.update(status='FAILED_PRESERVED',error=f'{type(error).__name__}: {error}',traceback=traceback.format_exc())
        finally:
            report.update(wall_seconds=time.monotonic()-started,aggregate_worker_seconds=used,
                          free_disk_bytes=shutil.disk_usage(ROOT).free)
            write_json(directory/'summary.json',report)
            files = {p.name:{'bytes':p.stat().st_size,'sha256':digest(p)} for p in directory.iterdir() if p.is_file()}
            write_json(directory/'artifacts.json',{'files':files,'output_bytes_before_manifest':sum(v['bytes'] for v in files.values())})
            print(json.dumps({'directory':str(directory),'status':report['status'],'wall_seconds':report['wall_seconds']},indent=2),flush=True)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run',action='store_true',help='Execute only the frozen bounded pilot')
    args = parser.parse_args()
    if not args.run:
        parser.error('Use --run for the approved frozen pilot')
    run()
