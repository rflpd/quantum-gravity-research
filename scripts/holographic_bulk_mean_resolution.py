#!/usr/bin/env python3
"""Independent source-point frequency and Hermitian-roundoff diagnosis."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import hashlib
import json
import math
import multiprocessing
import time
import numpy as np
from scipy.fft import fftfreq
from holographic_bulk_metric import source_grid
from holographic_bulk_continuum_collar import cap_transform
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_regulated_quantum_ward import cross_kernel
from holographic_bulk_heat_realspace import stress_from_jet
from holographic_json_records import write
import holographic_bulk_mean_window as old

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-mean-resolution-v1'
PRE=ROOT/'data/derived/holographic-bulk-mean-preflight-v1/report.json'
POINTS=((.06,.125,-.375),(.6,.1875,-.375))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def case(task):
    length,hy,point,reference=task
    z,x,y=point
    bx,by,w=source_grid(8,16)
    k=2*np.pi*fftfreq(round(length*16),d=1/16)
    q=2*np.pi*fftfreq(round(length/hy),d=hy)
    c=np.exp(-.5*.16**2*k*k+1j*(x-bx[:,None])*k)/length
    d=cap_transform(q,by,order=64)*np.exp(1j*q*y)/length
    c[:,len(k)//2]=0;d[:,len(q)//2]=0
    p=np.hypot(k[:,None],q[None,:]);unique,inverse=np.unique(p,return_inverse=True)
    P,Pz=cross_kernel(z,unique,CollarWeight(.04,.4,36))
    P=P[inverse].reshape(p.shape);Pz=Pz[inverse].reshape(p.shape)
    cp=c@P
    psi=np.sum(cp*d,axis=1)
    grad=math.sqrt(z)*np.stack((np.sum((c@Pz)*d,axis=1)+psi/(2*z),
                               np.sum(((c*(1j*k))@P)*d,axis=1),
                               np.sum(cp*d*(1j*q),axis=1)))
    field=math.sqrt(z)*psi
    tensor=np.einsum('abn,n->ab',stress_from_jet(z,field.real,grad.real),w)
    value=np.array((tensor[1,1],tensor[1,2],tensor[2,2]))
    return {'length':length,'mesh_y':hy,'shape':p.shape,'point':point,
            'reference':reference,'spatial_stress':value.tolist(),'error':old.relative(value,reference),
            'field_imaginary_relative':float(np.linalg.norm(field.imag)/max(np.linalg.norm(field.real),1e-30)),
            'gradient_imaginary_relative':float(np.linalg.norm(grad.imag)/max(np.linalg.norm(grad.real),1e-30))}


class HermitianModes:
    def __init__(self,data):
        self.data=data
        self.neg=(-np.arange(data.shape[-1]))%data.shape[-1]
    def __len__(self): return len(self.data)
    def __getitem__(self,key):
        block=self.data[key]
        return (block+np.conjugate(block[:,self.neg,:][:,:,self.neg]))/2


def main():
    start=time.monotonic();before=old.inputs()
    for n in ('scripts/holographic_bulk_mean_resolution.py',
              'docs/holographic_bulk_mean_resolution_protocol_20261024.md',
              str(PRE.relative_to(ROOT))): before[n]=sha(ROOT/n)
    OUT.mkdir(parents=True,exist_ok=False)
    pre=json.loads(PRE.read_text());refs=[pre['rows'][i]['reference'] for i in (0,1)]
    tasks=[(L,hy,pt,ref) for L in (32,48) for hy in (1/16,1/32,1/64,1/128) for pt,ref in zip(POINTS,refs)]
    with ProcessPoolExecutor(max_workers=16,mp_context=multiprocessing.get_context('fork')) as pool:
        fs=[pool.submit(case,t) for t in tasks]
        rows=[]
        for i,f in enumerate(fs):
            row=f.result();rows.append(row);write(OUT/f'point-{i:02d}.json',row)
            print('Point resolution',i,row['length'],row['mesh_y'],row['error'],flush=True)
    path=ROOT/'data/derived/holographic-bulk-mean-pack-L32-v1'
    before[str((path/'report.json').relative_to(ROOT))]=sha(path/'report.json')
    old.initialize(path)
    wrapper=HermitianModes(old.PACK['modes'])
    changes=[];num=den=0.
    for i in range(0,len(wrapper),8):
        raw=wrapper.data[i:i+8];fixed=wrapper[i:i+8]
        delta=np.linalg.norm((fixed-raw).reshape(len(raw),-1),axis=1)
        norm=np.linalg.norm(raw.reshape(len(raw),-1),axis=1)
        num+=float(np.sum(delta*delta));den+=float(np.sum(norm*norm))
        changes += [{'mode':i+j,'fourier_norm':float(n),'absolute_change':float(d),
                     'relative_change':float(d/max(n,1e-300))} for j,(d,n) in enumerate(zip(delta,norm))]
    old.PACK['modes']=wrapper
    corrected=[]
    for point,original in zip(POINTS,pre['rows'][:2]):
        value,imag=old.spatial(point[0]);ix=round((point[1]+old.R)/old.H);iy=round((point[2]+old.R)/old.H)
        stress=value[:,ix,iy]
        corrected.append({'point':point,'stress':stress.tolist(),'imaginary_leakage':imag,
                          'stress_change':old.relative(stress,original['periodic_sample'])})
    projection={'global_relative_change':math.sqrt(num/den),'modes':changes,'points':corrected}
    write(OUT/'hermitian-projection.json',projection)
    gates={'hermitian_global_change':projection['global_relative_change']<1e-12,
           'corrected_reality':max(r['imaginary_leakage'] for r in corrected)<1e-10,
           'unchanged_stress':max(r['stress_change'] for r in corrected)<1e-10,
           'frequency_grid_qualifies':any(max(r['error'] for r in rows if r['mesh_y']==hy)<1e-3 for hy in (1/16,1/32,1/64,1/128)),
           'inputs_unchanged':all(sha(ROOT/n)==v for n,v in before.items())}
    report={'inputs':before,'gates':gates,'all_pass':all(gates.values()),'seconds':time.monotonic()-start,
            'maximum_errors_by_mesh':{str(hy):max(r['error'] for r in rows if r['mesh_y']==hy) for hy in (1/16,1/32,1/64,1/128)},
            'projection_global_change':projection['global_relative_change'],
            'corrected_max_imaginary':max(r['imaginary_leakage'] for r in corrected),
            'artifacts':{f.name:sha(f) for f in sorted(OUT.glob('*.json'))},
            'scope':'Frequency and roundoff diagnosis; failed original preflight preserved',
            'integrated_response_evaluated':False,'global_error_certified':False}
    write(OUT/'report.json',report);print(report,flush=True)
    if not report['all_pass']: raise SystemExit(1)


if __name__=='__main__': main()
