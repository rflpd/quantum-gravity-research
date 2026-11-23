#!/usr/bin/env python3
"""Reuse the complete primary tree correlator at the bulk benchmark angle."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import time
import traceback

import numpy as np

import holographic_mellin_inverse as mellin
import holographic_mellin_error_budget as budget

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-primary-matching-v1'
THREAD_KEYS = ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
               'NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','BLIS_NUM_THREADS')
CONFIGS = [('x32',32,512,.04,10.,.25),('x64',64,512,.04,10.,.25),
           ('x96',96,512,.04,10.,.25),('refined',96,1024,.03,12.,.25),
           ('contour',64,512,.04,10.,.30),('poles256',64,256,.04,10.,.25),
           ('window12',64,512,.04,12.,.25),('old_angle',64,512,.04,10.,.25),
           ('modular',96,512,.04,10.,.25)]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, data):
    with path.open('x') as f:
        json.dump(data, f, indent=2, allow_nan=False)
        f.write('\n')


def inputs():
    paths=['scripts/holographic_primary_matching.py',
           'docs/holographic_primary_matching_protocol_20261024.md',
           'scripts/holographic_mellin_inverse.py',
           'scripts/holographic_mellin_error_budget.py',
           'scripts/holographic_fourpoint_entropy.py',
           'docs/holographic_mellin_inverse_argument_20261001.md',
           'docs/holographic_mellin_inverse_review_20261001.md',
           'docs/holographic_replica_interaction_source_audit_20261001.md',
           'data/derived/holographic-mellin-inverse-v1/report.json',
           'data/derived/holographic-moving-interaction-v2/report.json',
           'data/derived/holographic-entropy-finite-v1/report.json',
           'data/derived/holographic-mixed-qes-v2/report.json',
           'data/raw/holographic-exchange-audit-v1/1404.5625v1.pdf']
    for name in ('holographic-moving-interaction-v2','holographic-entropy-finite-v1'):
        old=json.loads((ROOT/f'data/derived/{name}/report.json').read_text())
        for k,v in old['hashes'].items():
            if sha(ROOT/k)!=v:
                raise ValueError(f'Historical implementation changed: {k}')
    old=json.loads((ROOT/'data/derived/holographic-mellin-inverse-v1/report.json').read_text())
    if not old['full_three_pairing_correlator_evaluated'] or not old['combined_replica_Q1_evaluated']:
        raise ValueError('Required historical complete correlator evidence absent')
    if sha(ROOT/paths[-1])!=old['source_sha256']:
        raise ValueError('Archived primary amplitude source changed')
    return {name:sha(ROOT/name) for name in paths}


def case(config):
    label,nodes,count,step,cutoff,contour=config
    angle=.3 if label=='old_angle' else math.pi/4
    A=math.sin(angle)**2
    xx,ww=np.polynomial.legendre.leggauss(nodes)
    if label=='modular':
        variable=4*(xx+1)
        z=A/np.cosh(variable)**2
        weights=2*ww/np.cosh(variable)**2
        measure='tau=pi*modular_time, [0,8]'
    else:
        variable=(xx+1)/2
        z=A*(1-variable**2)
        weights=ww/4
        measure='x=tanh(tau), [0,1]'
    settings=dict(count=count,step=step,cutoff=cutoff,contour=contour)
    values=[mellin.full_exchange(float(zi),**settings) for zi in z]
    arrays={'coordinate':variable,'weights':weights,'z':z}
    for key in ('direct','crossed','third_pairing','total'):
        arrays[key]=np.asarray([r[key] for r in values])
    Q1=float(np.dot(weights,arrays['total']))
    err=budget.bounds(angle,**settings,dps=60)
    err90=budget.bounds(angle,**settings,dps=90)
    precision=max(abs(err[k]-err90[k])/abs(err90[k]) for k in
                  ('pole_bound','mesh_bound','frequency_tail_bound','covered_error_bound'))
    channel_error=float(np.max(abs(arrays['total']-arrays['direct']-arrays['crossed']-arrays['third_pairing'])))
    return {'label':label,'angle':angle,'nodes':nodes,'measure':measure,'settings':settings,
            'Q1':Q1,'channel_sum_error':channel_error,'mellin_error_components':err,
            'bound_precision_relative_error':precision},arrays


def run(directory,workers):
    if not 1<=workers<=32 or any(os.environ.get(k)!='1' for k in THREAD_KEYS):
        raise ValueError('Use1..32workers and all numerical-library thread variables1')
    frozen=inputs()
    directory.mkdir(parents=True,exist_ok=False)
    start=time.monotonic()
    try:
        rows=[]
        with ProcessPoolExecutor(max_workers=min(workers,len(CONFIGS)),
                mp_context=multiprocessing.get_context('spawn')) as pool:
            for row,arrays in pool.map(case,CONFIGS):
                path=directory/(row['label']+'.npz')
                np.savez_compressed(path,**arrays)
                row.update(file=path.name,sha256=sha(path))
                rows.append(row)
        lookup={r['label']:r for r in rows}
        reference=json.loads((ROOT/'data/derived/holographic-mellin-inverse-v1/report.json').read_text())
        old=next(r['Q1'] for r in reference['entropy_rows'] if r['half_angle']==.3)
        pairs=[('x32','x64'),('x64','x96'),('x96','refined'),('x64','contour'),
               ('x64','poles256'),('x64','window12'),('x96','modular')]
        comparisons={a+'_vs_'+b:abs(lookup[a]['Q1']-lookup[b]['Q1']) for a,b in pairs}
        gates={'finite_positive':all(math.isfinite(r['Q1']) and r['Q1']>0 for r in rows),
               'old_angle_regression':abs(lookup['old_angle']['Q1']-old)<2e-10,
               **{k:v<1e-8 for k,v in comparisons.items()},
               'channel_sum':max(r['channel_sum_error'] for r in rows)<1e-13,
               'bound_precision':max(r['bound_precision_relative_error'] for r in rows)<1e-12,
               'frozen_inputs':inputs()==frozen}
        shape=json.loads((ROOT/'data/derived/holographic-mixed-qes-v2/report.json').read_text())
        primary=next(r for r in shape['solutions'] if r['T']==0 and r['L']==12 and r['h']==.025)
        report={'schema':1,'scope':'Known complete primary boundary tree coefficient at bulk benchmark angle; not independent bulk entropy',
                'model':'D=1.5, fixed physical dimension, unit two-point normalization, minimal real scalar, no independent finite quartic',
                'inputs':frozen,'workers_requested':workers,'workers_used':min(workers,len(CONFIGS)),
                'thread_env':{k:os.environ.get(k) for k in THREAD_KEYS},'cases':rows,
                'comparisons':comparisons,'old_angle_reference':old,
                'primary_Q0':3*math.pi/8-34/35,
                'separate_conditional_shape_coefficient':primary['C_on'],
                'shape_added_to_boundary':False,'finite_T_wavepacket_Q1_evaluated':False,
                'bulk_state_correction_inferred_from_residual':False,
                'full_bulk_reconstruction_complete':False,'total_numerical_error_certified':False,
                'gates':gates,'all_pass':all(gates.values()),'seconds':time.monotonic()-start}
        dump(directory/'report.json',report)
        print(json.dumps({'Q1':lookup['refined']['Q1'],'comparisons':comparisons,
                          'gates':gates,'all_pass':report['all_pass'],'seconds':report['seconds']}))
        return 0 if report['all_pass'] else 2
    except Exception:
        (directory/'failure.txt').write_text(traceback.format_exc())
        raise


def replay(directory):
    path=directory/'report.json'
    report=json.loads(path.read_text())
    errors=[]
    files_ok=True
    for row in report['cases']:
        p=directory/row['file']
        files_ok=files_ok and sha(p)==row['sha256']
        with np.load(p) as a:
            value=math.fsum(float(w)*math.fsum(float(a[k][i]) for k in
                ('direct','crossed','third_pairing')) for i,w in enumerate(a['weights']))
        errors.append(abs(value-row['Q1']))
    gates={'file_hashes':files_ok,'frozen_inputs':inputs()==report['inputs'],
           'scalar_channel_contraction':max(errors)<1e-12}
    receipt={'report_sha256':sha(path),'max_absolute_error':max(errors),'gates':gates,
             'all_pass':all(gates.values())}
    dump(directory/'replay.json',receipt)
    print(json.dumps(receipt))
    return 0 if receipt['all_pass'] else 2


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,default=OUT)
    p.add_argument('--workers',type=int,default=32)
    p.add_argument('--replay',action='store_true')
    args=p.parse_args()
    raise SystemExit(replay(args.output) if args.replay else run(args.output,args.workers))
