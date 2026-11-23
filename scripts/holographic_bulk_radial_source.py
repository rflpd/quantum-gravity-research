#!/usr/bin/env python3
"""Reconstruct original normal stress from independent spatial moments."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import hashlib
import multiprocessing
import time
import math
import numpy as np
from numpy.polynomial.legendre import leggauss
from holographic_bulk_regulated_coincidence_refined import RefinedPreparation
from holographic_bulk_regulated_quantum_ward import cross_kernel
from holographic_bulk_radial_source_contraction import grid
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-radial-source-v1'
POINTS=((.06,.1,.4),(.6,.2,.35))
ORDERS=(12,20)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def inputs():
    import holographic_bulk_regulated_coincidence as old
    result=old.inputs()
    for n in ('scripts/holographic_bulk_radial_source.py',
              'scripts/holographic_bulk_regulated_coincidence_refined.py',
              'scripts/holographic_bulk_radial_source_contraction.py',
              'docs/holographic_bulk_radial_source_protocol_20261024.md',
              'docs/holographic_bulk_fg_einstein_reduction_20261024.md'):
        result[n]=sha(ROOT/n)
    return result


def relative(a,b):
    return float(np.linalg.norm(np.asarray(a)-b)/max(np.linalg.norm(a),np.linalg.norm(b),1e-14))


class Moments(RefinedPreparation):
    def fix_position(self,x,y):
        self.c,self.d=self.factors(x,y)
        self.cx=self.c*(1j*self.k)
        self.dy=self.d*(1j*self.q)
        self.p2=self.k[:,None]**2+self.q[None,:]**2
        self.outer_P=cross_kernel(self.weight.radius,self.unique,self.weight)[0]

    def spatial(self,z):
        if z>self.weight.radius:
            P=self.outer_P*np.exp(-self.unique*(z-self.weight.radius))
            Pz=-self.unique*P
        else:
            P,Pz=cross_kernel(z,self.unique,self.weight)
        P=P[self.inverse].reshape(self.shape)*math.sqrt(z)
        Z=Pz[self.inverse].reshape(self.shape)*math.sqrt(z)+P/(2*z)
        LP=-self.p2*P
        LZ=-self.p2*Z
        cp=self.c@P
        cz=self.c@Z
        clp=self.c@LP
        def contract(v,d=None):
            return np.sum(v*(self.d if d is None else d),axis=1).real
        field=contract(cp)
        radial=contract(cz)
        grad=np.stack((contract(self.cx@P),contract(cp,self.dy)))
        gradz=np.stack((contract(self.cx@Z),contract(cz,self.dy)))
        lap=contract(clp)
        lapz=contract(self.c@LZ)
        gradlap=np.stack((contract(self.cx@LP),contract(clp,self.dy)))
        mass=-.75
        trace=-radial**2-mass*field**2/z**2
        div=grad*lap-radial*gradz-mass*field*grad/z**2
        dd=lap**2+np.sum(grad*gradlap-gradz**2,axis=0)-radial*lapz
        dd-=mass*(np.sum(grad**2,axis=0)+field*lap)/z**2
        c=-math.sqrt(2)
        return np.array([c*np.sum(self.weights*trace),
                         c*np.sum(self.weights*div[0]),
                         c*np.sum(self.weights*div[1]),
                         c*np.sum(self.weights*dd)])


def case(task):
    point,order=task
    z,x,y=point
    calc=Moments(source=8,order=16,radial_order=36,transition=64)
    calc.fix_position(x,y)
    bulk,_=calc.stress(z,x,y)
    prep=calc.preparation(z,x,y,order=36)[0] if z<=calc.weight.radius else np.zeros((3,3))
    target=(bulk+prep)[0]
    observed=calc.spatial(z)
    edges=[z]+[e for e in (.2,.4,.8,1.6,3.2,6.4,12.8) if e>z]
    nodes,weights=grid(edges,[order]*(len(edges)-1))
    u,w=leggauss(order)
    u=(u+1)/2
    w=w/2
    nodes=np.concatenate((nodes,12.8/u))
    weights=np.concatenate((weights,w*12.8/u**2))
    value=np.zeros(3)
    terms=np.zeros(2)
    for t,dt in zip(nodes,weights):
        trace,dx,dy,dd=calc.spatial(float(t))
        part=np.array((trace/t,.5*(t*t-z*z)*dd/t))*dt
        terms+=part
        value+=np.array((part.sum(),z*dx/t*dt,z*dy/t*dt))
    return {'point':point,'radial_order':order,'radial_nodes':len(nodes),
            'bulk_normal':bulk[0].tolist(),'preparation_normal':prep[0].tolist(),
            'direct_total_normal':target.tolist(),'reconstructed_normal':value.tolist(),
            'zz_trace_and_double_divergence':terms.tolist(),
            'normal_error':relative(value,target),'bulk_only_error':relative(value,bulk[0]),
            'spatial_trace_error':relative(observed[0],np.trace(bulk[1:,1:])),
            'source_inverse_error':calc.inversion_error(x,y),
            'all_finite':bool(np.all(np.isfinite(value)) and np.all(np.isfinite(target))),
            'source_centers':len(calc.weights),'momentum_shape':calc.shape}


def main():
    start=time.monotonic()
    before=inputs()
    OUT.mkdir(parents=True,exist_ok=False)
    tasks=[(point,order) for point in POINTS for order in ORDERS]
    print('Four independent actual-source normal-constraint jobs.',flush=True)
    with ProcessPoolExecutor(max_workers=4,mp_context=multiprocessing.get_context('fork')) as pool:
        futures=[pool.submit(case,t) for t in tasks]
        rows=[]
        for i,f in enumerate(futures):
            row=f.result()
            write(OUT/f'case-{i:02d}.json',row)
            rows.append(row)
            print('Completed',i,'normal error',row['normal_error'],flush=True)
    refinement=[relative(rows[i]['reconstructed_normal'],rows[i+1]['reconstructed_normal']) for i in (0,2)]
    gates={'normal_reconstruction':max(r['normal_error'] for r in rows)<5e-4,
           'radial_refinement':max(refinement)<2e-4,
           'spatial_trace':max(r['spatial_trace_error'] for r in rows)<1e-10,
           'source_inverse':max(r['source_inverse_error'] for r in rows)<1e-5,
           'preparation_omission_fails':min(rows[i]['bulk_only_error'] for i in (0,1))>1e-3,
           'exterior_preparation_zero':all(np.count_nonzero(rows[i]['preparation_normal'])==0 for i in (2,3)),
           'all_finite':all(r['all_finite'] for r in rows),'inputs_unchanged':inputs()==before}
    report={'inputs':before,'gates':gates,'all_pass':all(gates.values()),
            'maximum_normal_error':max(r['normal_error'] for r in rows),
            'radial_refinements':refinement,'workers':4,'seconds':time.monotonic()-start,
            'artifacts':{p.name:sha(p) for p in sorted(OUT.glob('*.json'))},
            'scope':'Original source normal constraints at two finite points',
            'full_response_pairing_evaluated':False,'global_norm_proved_by_numerics':False,
            'modular_volume_surface_complete':False,'entropy_complete':False}
    write(OUT/'report.json',report)
    print(report,flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


if __name__=='__main__':
    main()
