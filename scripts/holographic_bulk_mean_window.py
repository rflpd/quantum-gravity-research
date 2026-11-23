#!/usr/bin/env python3
"""Finite-window diagnostics of the original opposite-cap Euclidean mean."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import multiprocessing
from pathlib import Path
import time
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq,fftshift,ifftshift
from scipy.special import expit
from holographic_bulk_metric import source_grid
from holographic_bulk_continuum_collar import cap_transform
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_regulated_quantum_ward import cross_kernel
from holographic_bulk_radial_source_contraction import grid
from holographic_bulk_regulated_coincidence_refined import RefinedPreparation
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'data/derived'
PROTOCOL='docs/holographic_bulk_mean_window_protocol_20261024.md'
KAPPA=8*math.pi
H=1/16
R=6.
PACK=None


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    from holographic_bulk_source_modes import inputs as prior
    result=prior()
    for n in ('scripts/holographic_bulk_mean_window.py',PROTOCOL,
              'scripts/holographic_bulk_radial_source_contraction.py',
              'scripts/holographic_bulk_radial_symmetric.py',
              'docs/holographic_bulk_radial_hilbert_review_20261024.md',
              'docs/holographic_bulk_radial_boundary_review_20261024.md',
              'data/derived/holographic-bulk-source-modes-v1/modes-8.npz'):
        result[n]=sha(ROOT/n)
    return result


def relative(a,b):
    return float(np.linalg.norm(np.asarray(a)-b)/max(np.linalg.norm(a),np.linalg.norm(b),1e-20))


def build(length):
    start=time.monotonic()
    before=inputs()
    out=BASE/f'holographic-bulk-mean-pack-L{length}-v1'
    out.mkdir(parents=True,exist_ok=False)
    N=round(length/H)
    freq=2*np.pi*fftfreq(N,d=H)
    bx,by,j=source_grid(8,16)
    coeff=np.load(BASE/'holographic-bulk-source-modes-v1/modes-8.npz')['coefficients']
    cx=np.exp(-.5*.16**2*freq**2-1j*bx[:,None]*freq)
    fy=cap_transform(freq,by,order=64)
    # Rotate the full product dictionary; separately rotating its factors is wrong.
    left=(coeff[:,:,None]*cx[:,None,:]).transpose(1,2,0).reshape(len(j)*N,len(j))
    modes=(left@fy).reshape(len(j),N,N)
    modes[:,N//2,:]=0
    modes[:,:,N//2]=0
    neg=(-np.arange(N))%N
    herm=relative(modes,np.conjugate(modes[:,neg,:][:,:,neg]))
    np.save(out/'fourier-modes.npy',modes)
    p=np.hypot(freq[:,None],freq[None,:])
    unique,inverse=np.unique(p,return_inverse=True)
    weight=CollarWeight(.04,.4,36)
    outer=cross_kernel(.4,unique,weight)[0]
    np.savez(out/'kernel.npz',freq=freq,unique=unique,inverse=inverse,outer=outer)
    report={'length':length,'size':N,'mesh':H,'source_order':8,'mode_count':len(j),
            'all_modes_retained':True,'nyquist_lines_dropped':True,'conjugacy_error':herm,
            'inputs':before,'inputs_unchanged':before==inputs(),'seconds':time.monotonic()-start,
            'artifacts':{f.name:sha(f) for f in out.iterdir() if f.is_file()}}
    write(out/'report.json',report)
    print({'built':str(out),'seconds':report['seconds'],'conjugacy':herm},flush=True)
    if herm>=1e-12 or not report['inputs_unchanged']:
        raise SystemExit(1)


def initialize(path):
    global PACK
    path=Path(path)
    report=json.loads((path/'report.json').read_text())
    data=np.load(path/'kernel.npz')
    PACK={'report':report,'modes':np.load(path/'fourier-modes.npy',mmap_mode='r'),
          **{k:data[k] for k in data.files},'weight':CollarWeight(.04,.4,36)}


def spatial(z):
    data=PACK
    N=data['report']['size']; length=data['report']['length']
    freq=data['freq']; unique=data['unique']
    if z>.4:
        pu=data['outer']*np.exp(-unique*(z-.4)); pzu=-unique*pu
    else:
        pu,pzu=cross_kernel(z,unique,data['weight'])
    P=pu[data['inverse']].reshape(N,N)
    Pz=pzu[data['inverse']].reshape(N,N)+P/(2*z)
    half=round(R/H); sl=slice(N//2-half,N//2+half+1)
    value=np.zeros((3,2*half+1,2*half+1))
    imag=0.
    scale=N*N/(length*length)*math.sqrt(z)
    for begin in range(0,len(data['modes']),8):
        modes=data['modes'][begin:begin+8]
        def transform(mult):
            nonlocal imag
            raw=fftshift(ifft2(modes*mult,axes=(-2,-1),workers=1),axes=(-2,-1))[:,sl,sl]*scale
            imag=max(imag,float(np.linalg.norm(raw.imag)/max(np.linalg.norm(raw.real),1e-30)))
            return np.ascontiguousarray(raw.real)
        field=transform(P)
        gz=transform(Pz)
        gx=transform(P*(1j*freq[:,None]))
        gy=transform(P*(1j*freq[None,:]))
        c=-math.sqrt(2)
        common=-gz*gz+.75*field*field/z**2
        value[0]+=c*.5*np.sum(gx*gx-gy*gy+common,axis=0)
        value[1]+=c*np.sum(gx*gy,axis=0)
        value[2]+=c*.5*np.sum(gy*gy-gx*gx+common,axis=0)
    return value,imag


def preflight():
    start=time.monotonic(); before=inputs()
    out=BASE/'holographic-bulk-mean-preflight-v1'
    out.mkdir(parents=True,exist_ok=False)
    points=((.06,.125,-.375),(.6,.1875,-.375))
    calc=RefinedPreparation(source=8,order=16,radial_order=36,transition=64)
    calc.weights[len(calc.weights)//2:]=0
    refs=[]
    for point in points:
        t=calc.stress(*point)[0]
        refs.append(np.array((t[1,1],t[1,2],t[2,2])))
    rows=[]
    for length in (32,48):
        path=BASE/f'holographic-bulk-mean-pack-L{length}-v1'
        initialize(path)
        before[str((path/'report.json').relative_to(ROOT))]=sha(path/'report.json')
        for point,ref in zip(points,refs):
            value,imag=spatial(point[0])
            ix=round((point[1]+R)/H); iy=round((point[2]+R)/H)
            measured=value[:,ix,iy]
            rows.append({'length':length,'point':point,'reference':ref.tolist(),
                         'periodic_sample':measured.tolist(),'relative_error':relative(measured,ref),
                         'imaginary_leakage':imag})
    unchanged=all(sha(ROOT/n)==v for n,v in before.items())
    gates={'point_comparison':max(r['relative_error'] for r in rows)<5e-3,
           'imaginary_leakage':max(r['imaginary_leakage'] for r in rows)<1e-10,
           'pack_conjugacy':all(json.loads((BASE/f'holographic-bulk-mean-pack-L{L}-v1/report.json').read_text())['conjugacy_error']<1e-12 for L in (32,48)),
           'inputs_unchanged':unchanged}
    report={'inputs':before,'rows':rows,'gates':gates,'all_pass':all(gates.values()),
            'seconds':time.monotonic()-start,'scope':'Interior samples only; no global periodic H3 source'}
    write(out/'report.json',report); print(report,flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


def reflected(A):
    B=A[...,::-1].copy()
    B[...,1,:,:]*=-1
    return B


def reverse_spatial(A):
    return np.stack((A[...,2,:,:],-A[...,1,:,:],A[...,0,:,:]),axis=-3)


def contract(A,B):
    return np.sum(A[...,0,:,:]*B[...,0,:,:]+2*A[...,1,:,:]*B[...,1,:,:]+A[...,2,:,:]*B[...,2,:,:],axis=(-2,-1))*H*H


def boundary(Q,length):
    N=round(length/H); half=Q.shape[-1]//2
    big=np.zeros((3,N,N))
    big[:,N//2-half:N//2+half+1,N//2-half:N//2+half+1]=Q
    bra=reflected(Q)
    plus=np.zeros_like(big)
    plus[:,N//2-half:N//2+half+1,N//2-half:N//2+half+1]=bra
    F=fft2(ifftshift(big,axes=(-2,-1)),axes=(-2,-1),workers=1)*H*H
    Fb=fft2(ifftshift(plus,axes=(-2,-1)),axes=(-2,-1),workers=1)*H*H
    p=2*np.pi*fftfreq(N,d=H)
    k,q=p[:,None],p[None,:]; p2=k*k+q*q; safe=np.where(p2==0,1,p2)
    projection=lambda f:(q*q*f[0]-2*k*q*f[1]+k*k*f[2])/safe
    value=np.sum(p2*np.conjugate(projection(F))*projection(Fb))/(2*KAPPA*length*length)
    return {'real':float(value.real),'imag':float(value.imag)}


def integrate():
    start=time.monotonic(); before=inputs()
    preflight_path=BASE/'holographic-bulk-mean-preflight-v1/report.json'
    if not json.loads(preflight_path.read_text())['all_pass']:
        raise RuntimeError('Preflight must pass before integration diagnostics')
    before[str(preflight_path.relative_to(ROOT))]=sha(preflight_path)
    out=BASE/'holographic-bulk-mean-window-v1'
    out.mkdir(parents=True,exist_ok=False)
    coords=np.arange(-round(R/H),round(R/H)+1)*H
    rr=np.hypot(coords[:,None],coords[None,:])
    t=(rr-4)/2; safe=np.where((t>0)&(t<1),t,.5)
    window=np.where(t<=0,1.,np.where(t>=1,0.,expit(1/safe-1/(1-safe))))
    rows=[]
    for length in (32,48):
        pack=BASE/f'holographic-bulk-mean-pack-L{length}-v1'
        before[str((pack/'report.json').relative_to(ROOT))]=sha(pack/'report.json')
        with ProcessPoolExecutor(max_workers=32,mp_context=multiprocessing.get_context('fork'),
                                 initializer=initialize,initargs=(str(pack),)) as pool:
            for order in (8,12):
                z,w=grid((0.,.04,.1,.2,.4,.8,1.6,3.2,4.),[order]*8)
                samples=list(pool.map(spatial,z))
                A=np.stack([v[0] for v in samples]); leakage=max(v[1] for v in samples)
                np.savez_compressed(out/f'stress-L{length}-n{order}.npz',z=z,w=w,ket=A,coords=coords)
                A*=window
                B=reflected(A)
                shape=(len(z),1,1,1); zz=z.reshape(shape); ww=w.reshape(shape)
                def convolution(source):
                    weighted=ww*source/zz
                    return np.cumsum(ww*zz*source,axis=0)/zz+zz*(np.cumsum(weighted[::-1],axis=0)[::-1]-weighted)
                Y=convolution(B)
                radial=-KAPPA*float(np.sum(w*contract(A,reverse_spatial(Y))))
                swapped=-KAPPA*float(np.sum(w*contract(B,reverse_spatial(convolution(A)))))
                Q=KAPPA*np.sum(ww*zz*reverse_spatial(A),axis=0)
                bs={str(L):boundary(Q,L) for L in (32,48,64)}
                kernel=np.minimum(z[:,None],z[None,:])/np.maximum(z[:,None],z[None,:])
                checks=[]
                for x,y in ((0,0),(1,0),(0,1),(2,2)):
                    ix=round((x+R)/H); iy=round((y+R)/H)
                    direct=np.einsum('ij,j,jc->ic',kernel,w,B[:,:,ix,iy])
                    checks.append(relative(direct,Y[:,:,ix,iy]))
                row={'scalar_period':length,'radial_order':order,'radial_nodes':len(z),
                     'radial':radial,'radial_swapped':swapped,'radial_reciprocity':relative(radial,swapped),
                     'boundary':bs,'completed':{L:radial+d['real'] for L,d in bs.items()},
                     'omitted_boundary_value':radial,'dense_replay_errors':checks,
                     'imaginary_field_leakage':leakage}
                rows.append(row); write(out/f'case-L{length}-n{order}.json',row)
                print('Integrated finite diagnostic',length,order,row['completed'],flush=True)
    unchanged=all(sha(ROOT/n)==v for n,v in before.items())
    gates={'finite':all(np.isfinite(v) for r in rows for v in r['completed'].values()),
           'radial_reciprocity':max(r['radial_reciprocity'] for r in rows)<1e-10,
           'field_reality':max(r['imaginary_field_leakage'] for r in rows)<1e-10,
           'boundary_reality':max(abs(v['imag'])/(1+abs(v['real'])) for r in rows for v in r['boundary'].values())<1e-10,
           'dense_radial_replay':max(max(r['dense_replay_errors']) for r in rows)<1e-11,
           'inputs_unchanged':unchanged}
    report={'inputs':before,'rows':rows,'gates':gates,'all_pass':all(gates.values()),
            'workers':32,'seconds':time.monotonic()-start,
            'artifacts':{f.name:sha(f) for f in sorted(out.iterdir()) if f.is_file()},
            'target':'Raw original opposite-cap mean B(Tminus,Tplus), G=1',
            'scope':'Finite-window/box/source-quadrature diagnostic only',
            'source_order':8,'all_source_modes_retained':True,
            'z_max':4,'window_inner_radius':4,'window_outer_radius':6,'mesh':H,
            'full_continuum_response_certified':False,'modular_volume_surface_complete':False,'entropy_complete':False}
    write(out/'report.json',report); print(report,flush=True)
    if not report['all_pass']:
        raise SystemExit(1)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=('build','preflight','integrate'))
    parser.add_argument('--length',type=int,choices=(32,48),default=32)
    args=parser.parse_args()
    if args.command=='build': build(args.length)
    elif args.command=='preflight': preflight()
    else: integrate()
