#!/usr/bin/env python3
"""Conditional tail-envelope usefulness; no new field generation."""
import hashlib
import json
import math
import os
from pathlib import Path
import time

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
             'NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','BLIS_NUM_THREADS'):
    os.environ.setdefault(name,'1')

import mpmath as mp
import numpy as np
from scipy.fft import fft2,ifft2,ifftshift,fftfreq
from scipy.special import expit
from holographic_bulk_metric import source_grid
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_radial_product import rule
from holographic_bulk_mean_rectangular import reverse_spatial
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
RUN=ROOT/'data/derived/holographic-bulk-mean-rectangular-window-rect-v2'
OUT=ROOT/'data/derived/holographic-bulk-mean-tail-feasibility-v2'
KAPPA=8*math.pi


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
    return h.hexdigest()


def rel(a,b):return abs(float(a)-float(b))/max(abs(float(a)),abs(float(b)),1e-300)


def norms():
    with np.load(RUN/'stress-L48-n12.npz',allow_pickle=False) as data:
        A=data['ket'];z=data['z'];w=data['w'];x=data['coords_x'];y=data['coords_y']
        hx,hy=float(data['hx']),float(data['hy'])
    zz,ww,_,_=rule(12)
    grid_match=np.allclose(z,zz,rtol=0,atol=1e-14) and np.allclose(w,ww,rtol=0,atol=1e-14)
    t=(np.hypot(x[:,None],y[None,:])-4)/2
    safe=np.where((t>0)&(t<1),t,.5)
    chi=np.where(t<=0,1.,np.where(t>=1,0.,expit(1/safe-1/(1-safe))))
    A*=chi
    anorm=np.sqrt(hx*hy*np.einsum('icxy,c,icxy->i',A,[1.,2.,1.],A,optimize=True))
    N4=float(np.dot(w*z,anorm))
    Q=KAPPA*np.einsum('i,icxy->cxy',w*z,reverse_spatial(A),optimize=True)
    length=64.;nx,ny=round(length/hx),round(length/hy)
    big=np.zeros((3,nx,ny))
    sx=slice(nx//2-len(x)//2,nx//2+len(x)//2+1)
    sy=slice(ny//2-len(y)//2,ny//2+len(y)//2+1)
    big[:,sx,sy]=Q
    F=fft2(ifftshift(big,axes=(-2,-1)),axes=(-2,-1),workers=1)*hx*hy
    k=2*np.pi*fftfreq(nx,d=hx)[:,None];q=2*np.pi*fftfreq(ny,d=hy)[None,:]
    spectral_components=[float(np.sum((k*k+q*q)*abs(f)**2,dtype=np.longdouble)/length**2) for f in F]
    energy=math.fsum(v*c for v,c in zip(spectral_components,(1.,2.,1.)))
    derivative_components=[]
    for frequency in (k,q):
        derivative=ifft2(1j*frequency*F,axes=(-2,-1),workers=1)/(hx*hy)
        derivative_components.append([float(hx*hy*np.sum(abs(d)**2,dtype=np.longdouble)) for d in derivative])
    replay=math.fsum(v*c for row in derivative_components for v,c in zip(row,(1.,2.,1.)))
    return {'N4_proxy':N4,'D4_proxy':math.sqrt(energy),
            'D4_squared_Fourier':energy,'D4_squared_derivative_replay':replay,
            'spectral_component_energies':spectral_components,'derivative_component_energies':derivative_components,
            'parseval_relative_difference':rel(energy,replay),'radial_grid_matches':bool(grid_match),
            'interpretation':'Saved periodic field norms only; not bounds on true nonperiodic norms'}


def envelope(family,z,J):
    a=z-mp.mpf('0.4');pi=mp.pi
    if family=='global':
        A=J*(mp.sqrt(3/pi)*z/a**5+mp.sqrt(3)/(4*mp.sqrt(pi)*a**4)+1/(4*mp.sqrt(2*pi)*z*a**3))
        grad=J*(2*mp.sqrt(15/pi)*z/a**6+(2*mp.sqrt(3)+mp.sqrt(15))/(4*mp.sqrt(pi)*a**5)+mp.sqrt(3)/(4*mp.sqrt(pi)*z*a**4))
        return A,grad+4*A
    Ainf=J*(4*z/(pi*a**6)+1/(pi*a**5)+1/(4*pi*z*a**4))
    ginf=J*(24*z/(pi*a**7)+5/(pi*a**6)+1/(pi*z*a**5))
    c0=6*mp.sqrt(pi);c1=4*mp.sqrt(20*pi)
    return c0*Ainf,c0*ginf+c1*Ainf


def tail(family,Z,J):
    # u=1/z makes all endpoint limits zero for the integrands below.
    out={}
    for key,power,gradient in (('M',0,False),('H',-1,False),('N',1,False),('eta',1,True)):
        def integrand(u):
            if not u:return mp.mpf(0)
            z=1/u;A,d=envelope(family,z,J)
            return (d if gradient else A)*z**power/u**2
        value=mp.quad(integrand,[0,1/mp.mpf(Z)])
        if gradient:value*=8*mp.pi
        out[key]=value
    return out


def main():
    start=time.monotonic()
    names=['scripts/holographic_bulk_mean_tail_feasibility_refined.py',
           'scripts/holographic_bulk_mean_tail_feasibility.py',
           'docs/holographic_bulk_mean_tail_feasibility_refinement_20261024.md',
           'data/derived/holographic-bulk-mean-tail-feasibility-v1/report.json',
           'docs/holographic_bulk_mean_tail_feasibility_protocol_20261024.md',
           'docs/holographic_bulk_mean_tail_next_20261024.md',
           'docs/holographic_bulk_mean_tail_window_bounds_20261024.md',
           'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_collar_smear_transport.py',
           'scripts/holographic_bulk_radial_product.py','scripts/holographic_bulk_mean_rectangular.py',
           str((RUN/'report.json').relative_to(ROOT)),str((RUN/'stress-L48-n12.npz').relative_to(ROOT))]
    before={p:sha(ROOT/p) for p in names}
    saved=json.loads((RUN/'report.json').read_text())
    if not saved['all_pass'] or before[names[-1]]!=saved['artifacts']['stress-L48-n12.npz']:
        raise RuntimeError('Passed original run with unchanged stress required')
    OUT.mkdir(exist_ok=False)
    proxies=norms(); masses=[]
    for order in (8,12,24,48,96):
        weights=source_grid(order,2*order)[2]
        masses.append({'source_order':order,'center_count':len(weights),'mass':float(np.sum(weights)),
                       'zero_count':int(np.sum(weights==0)),'negative_count':int(np.sum(weights<0))})
    mp.mp.dps=50
    J=mp.fsum(mp.mpf(float(x)) for x in source_grid(8,16)[2])
    def raw(z):
        t=max(mp.mpf(0),2*z/mp.mpf('.4')-1)
        c=1-10*t**3+15*t**4-6*t**5
        return mp.exp(-z/mp.mpf('.04'))/mp.mpf('.04')*c
    exact_norm=mp.quad(raw,[0,mp.mpf('.2'),mp.mpf('.4')])
    numeric_norm=CollarWeight(.04,.4,36).normalization
    def mask(t):
        if t<=0:return mp.mpf(1)
        if t>=1:return mp.mpf(0)
        alpha=1/t-1/(1-t)
        return 1/(1+mp.exp(-alpha))
    mask_c0=mp.sqrt(16*mp.pi+4*mp.pi*mp.quad(lambda t:(4+2*t)*mask(t)**2,[0,mp.mpf('.5'),1]))
    def slope(t):
        if t<=0 or t>=1:return mp.mpf(0)
        v=mask(t)
        return -v*(1-v)*(1/t**2+1/(1-t)**2)
    mask_c1=mp.sqrt(mp.pi*mp.quad(lambda t:(4+2*t)*slope(t)**2,[0,mp.mpf('.5'),1]))
    rows=[]; precision=[]
    for family in ('global','fixed_window'):
        base=tail(family,4,J)
        for Z in (4,8,16,32,64,128,256,512,1024):
            v=tail(family,Z,J)
            Nret=mp.mpf(proxies['N4_proxy'])+base['N']-v['N']
            Dret=mp.mpf(proxies['D4_proxy'])+base['eta']-v['eta']
            volume=8*mp.pi*(2*Nret*v['H']+v['M']**2)
            boundary=(2*Dret*v['eta']+v['eta']**2)/(16*mp.pi)
            row={'family':family,'Z':Z,'integrals':{k:float(x) for k,x in v.items()},
                 'conditional_Nret':float(Nret),'conditional_Dret':float(Dret),
                 'conditional_volume_bound':float(volume),'conditional_boundary_bound':float(boundary),
                 'conditional_total_bound':float(volume+boundary),
                 'conditional_target_1e_8_met':bool(volume+boundary<mp.mpf('1e-8')),
                 'certified_for_true_fields':False}
            rows.append(row)
            if Z in (4,64,1024):
                with mp.workdps(70):fine=tail(family,Z,J)
                precision.append({'family':family,'Z':Z,
                                  'relative_differences':{k:float(abs(v[k]-fine[k])/fine[k]) for k in v}})
    gates={'source8_weights_positive':masses[0]['zero_count']==0 and masses[0]['negative_count']==0,
           'all_source_weights_nonnegative':all(x['negative_count']==0 for x in masses),
           'radial_grid_matches':proxies['radial_grid_matches'],
           'Fourier_norm_replay':proxies['parseval_relative_difference']<1e-12,
           'precision_50_70':max(v for r in precision for v in r['relative_differences'].values())<1e-10,
           'radial_mass_normalization':rel(exact_norm,numeric_norm)<1e-12,
           'finite_positive_bounds':all(np.isfinite(r['conditional_total_bound']) and r['conditional_total_bound']>0 for r in rows),
           'inputs_unchanged':all(sha(ROOT/p)==h for p,h in before.items())}
    report={'inputs':before,'proxies':proxies,'source_masses':masses,'J_source8_high_precision':mp.nstr(J,50),
            'radial_weight_normalization':{'reference50':mp.nstr(exact_norm,50),'numeric36':numeric_norm,'relative_difference':rel(exact_norm,numeric_norm)},
            'window_norms':{'c0_diagnostic':float(mask_c0),'c1_diagnostic':float(mask_c1),
                            'c0_upper_used':float(6*mp.sqrt(mp.pi)),'c1_upper_used':float(4*mp.sqrt(20*mp.pi))},
            'rows':rows,'precision_checks':precision,'gates':gates,'all_pass':all(gates.values()),
            'seconds':time.monotonic()-start,'scope':'Conditional future-radius tail feasibility using uncertified retained norms',
            'outward_fields_computed':False,'global_error_certified':False,'entropy_complete':False}
    write(OUT/'report.json',report)
    print(json.dumps({k:v for k,v in report.items() if k not in ('inputs','precision_checks')},indent=2),flush=True)
    if not report['all_pass']:raise SystemExit(1)


if __name__=='__main__':main()
