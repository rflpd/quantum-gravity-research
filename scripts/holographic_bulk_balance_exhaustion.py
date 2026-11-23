"""Geometric cutoff removal for the assembled sourced gauge identity."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify
import holographic_bulk_total_balance as balance

OUT=ROOT/'data/derived/holographic-bulk-balance-exhaustion-v1/report.json'


def zero_domain_jobs(order,ns=32,nphi=64,radial=24):
    R=balance.charge.prepared.BALL
    nodes,weights=np.polynomial.legendre.leggauss(order)
    jobs=[]; meta=[]
    for angle,wa in zip(np.pi*nodes/2,np.pi*weights/2):
        x=R*np.sin(angle); top=R*np.cos(angle)
        for z,wz in zip(top*(nodes+1)/2,top*weights/2):
            jobs.append((z,x,ns,nphi,radial,1e-3)); meta.append(('volume',wa*wz*R*np.cos(angle),0.))
        jobs.append((top,x,ns,nphi,radial,1e-3))
        meta.append(('RT',wa*R*np.sin(angle),-wa*R*np.cos(angle)))
    return jobs,meta


def zero_integral(pool,order,ns=32,nphi=64):
    jobs,meta=zero_domain_jobs(order,ns,nphi)
    sums=dict(lhs=0.,source_zeta=0.,source_gamma=0.,RT=0.)
    for value,(kind,w1,w2) in zip(pool.map(balance.task,jobs,chunksize=4),meta):
        if kind=='volume':
            sums['lhs']-=w1*value[0]
            sums['source_zeta']+=w1*value[1]; sums['source_gamma']-=w1*value[2]
        else: sums['RT']+=w1*value[4]+w2*value[5]
    rhs=sum(sums[k] for k in ['source_zeta','source_gamma','RT'])
    scale=max(abs(rhs),abs(sums['lhs']))
    return dict(order=order,source=[ns,nphi],values={k:float(v) for k,v in sums.items()},
        rhs=float(rhs),relative_error=float(abs(rhs-sums['lhs'])/scale),
        omitted_stress=float(abs(sums['source_zeta']+sums['source_gamma'])/scale),
        minimum_z=float(min(job[0] for job in jobs)))


def make_report():
    balance.compiled()
    with ProcessPoolExecutor(max_workers=6) as pool:
        rows=[balance.integrated(pool,w,24,32,64,24) for w in [.08,.04,.02,.01,.005]]
        low=zero_integral(pool,24)
        fine=zero_integral(pool,32)
        source=zero_integral(pool,32,40,80)
    errors=[abs(r['values']['lhs']-fine['values']['lhs']) for r in rows]
    bottom=[abs(r['values']['bottom']) for r in rows]
    refinement={name:max(abs(other['values'][k]/v-1) for k,v in fine['values'].items())
        for name,other in [('quadrature',low),('source',source)]}
    gates=dict(balance=max([r['relative_error'] for r in rows]+[low['relative_error'],fine['relative_error'],source['relative_error']])<2e-5,
        zero_refinement=max(refinement.values())<2e-5,
        bottom_vanishes=all(b<a*.07 for a,b in zip(bottom,bottom[1:])) and bottom[-1]<1e-11,
        volume_exhaustion=all(b<max(a*.2,1e-12) for a,b in zip(errors,errors[1:])) and errors[-1]<1e-11,
        stress_survives=fine['omitted_stress']>1e-4,
        no_boundary_evaluation=min(low['minimum_z'],fine['minimum_z'],source['minimum_z'])>0)
    paths=['docs/holographic_bulk_balance_exhaustion_protocol_20261013.md',
        'scripts/holographic_bulk_balance_exhaustion.py','tests/test_holographic_bulk_balance_exhaustion.py',
        'scripts/holographic_bulk_total_balance.py','scripts/holographic_bulk_finite_map_charge.py',
        'scripts/holographic_bulk_metric.py']
    return dict(rows=rows,zero_coarse=low,zero_fine=fine,zero_source=source,volume_errors=errors,
        refinement=refinement,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},scope='Geometric exhaustion only; no interchange of preparation regulators or full entropy claim.')


def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--verify',action='store_true')
    args=parser.parse_args(); report=make_report()
    if args.verify: verify(json.loads(OUT.read_text()),report); print('Full balance exhaustion replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'; OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle: handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']: raise SystemExit('Failed gates retained')


if __name__=='__main__': main()
