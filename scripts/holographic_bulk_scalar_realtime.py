#!/usr/bin/env python3
"""Separate positive-time free-scalar check against position-space continuation."""
import holographic_bulk_scalar_spectral as core
import math, json, time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.hermite import hermgauss

INDICES = np.array([0,47,83,127])
TIMES = (0., .3, .7)
Z, X = .25, .1


def spectral(t, ne, nt):
    energy, we = core.energy_grid(ne)
    theta, wt = leggauss(nt)
    theta, wt = theta*np.pi/2, wt*np.pi/2
    bx, by, _ = core.source_grid(8,16)
    bx, by = bx[INDICES], by[INDICES]
    cap = core.cap_laplace(energy, by, 96)
    norm = core.CollarWeight(core.EPS,core.R,96).normalization
    result = np.zeros((4,len(bx)),complex)
    for start in range(0,len(energy),16):
        sl=slice(start,start+16); e=energy[sl,None]
        nu,k=e*np.cos(theta),e*np.sin(theta)
        base=nu*core.wc(nu,norm)*np.exp(-.5*core.ELL**2*k*k-1j*e*t)*we[sl,None]*wt/(2*np.pi)
        phase=np.exp(1j*k[:,:,None]*(X-bx))*cap[sl,None,:]
        sn,cs=np.sin(nu*Z),np.cos(nu*Z)
        for j,m in enumerate((sn,nu*cs,1j*k*sn,-1j*e*sn)):
            result[j]+=np.einsum('et,etb->b',base*m,phase,optimize=True)
    result[1]+=result[0]/(2*Z)
    return np.sqrt(Z)*result


def position(t,nr,nx,ny):
    profile=core.CollarWeight(core.EPS,core.R,nr)
    r=profile.z[:,None,None]
    wr=(-profile.measure*profile.base(profile.z)[1])[:,None,None]
    hx,hw=hermgauss(nx)
    ln,lw=leggauss(ny)
    bx,by,_=core.source_grid(8,16)
    answer=np.zeros((4,len(INDICES)),complex)
    for col,index in enumerate(INDICES):
        lower=by[index]-10*core.ELL
        edges=sorted(set([lower,-core.GAP,-core.GAP/2]+list(np.arange(lower,-core.GAP/2,core.ELL))))
        u=np.concatenate([a+(ln+1)*(b-a)/2 for a,b in zip(edges[:-1],edges[1:])])
        wu=np.concatenate([lw*(b-a)/2 for a,b in zip(edges[:-1],edges[1:])])
        wu*=np.exp(-(u-by[index])**2/(2*core.ELL**2))*core.cap_filter(u)/(np.sqrt(2*np.pi)*core.ELL)
        v=bx[index]+np.sqrt(2)*core.ELL*hx
        dx=X-v[None,None,:]
        dtau=1j*t-u[None,:,None]
        a=(Z-r)**2+dx*dx+dtau*dtau
        b=(Z+r)**2+dx*dx+dtau*dtau
        sa,sb=np.sqrt(a),np.sqrt(b)
        kernel=4*Z*r/(sa*sb*(sa+sb))
        factors=(kernel,-(Z-r)/sa**3+(Z+r)/sb**3,
                 dx*(1/sb**3-1/sa**3),1j*dtau*(1/sb**3-1/sa**3))
        weight=wr*wu[None,:,None]*hw[None,None,:]/np.sqrt(np.pi)
        for j,f in enumerate(factors): answer[j,col]=np.sum(weight*f)*np.sqrt(2*np.pi)/(4*np.pi)
    answer[1]+=answer[0]/(2*Z)
    return np.sqrt(Z)*answer


def main():
    start=time.monotonic()
    out=core.ROOT/'data/derived/holographic-bulk-scalar-realtime-v1'
    out.mkdir(exist_ok=False)
    names=['scripts/holographic_bulk_scalar_realtime.py','scripts/holographic_bulk_scalar_spectral.py',
           'docs/holographic_bulk_scalar_realtime_protocol_20261024.md',
           'data/derived/holographic-bulk-scalar-spectral-v1/report.json',
           'scripts/holographic_bulk_collar_smear_transport.py',
           'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py']
    inputs={n:core.sha(core.ROOT/n) for n in names}
    (out/'script.py').write_bytes(Path(__file__).read_bytes())
    rows=[]
    for i,t in enumerate(TIMES):
        sl,sh=spectral(t,18,160),spectral(t,24,224)
        pl,ph=position(t,32,32,12),position(t,48,48,18)
        scale=float(np.max(abs(ph)))
        row=dict(time=t,scale=scale,spectral_refinement=float(np.max(abs(sl-sh))/scale),
                 position_refinement=float(np.max(abs(pl-ph))/scale),
                 method_difference=float(np.max(abs(sh-ph))/scale),
                 imaginary_field=float(np.max(abs(sh[0].imag))/scale),
                 finite=bool(all(np.all(np.isfinite(a)) for a in (sl,sh,pl,ph))))
        with (out/f'jets-{i:02}.npz').open('xb') as f:np.savez(f,indices=INDICES,time=t,spectral_low=sl,spectral_high=sh,position_low=pl,position_high=ph)
        core.record(out/f'case-{i:02}.json',row);rows.append(row)
        print(json.dumps(row),flush=True)
    gates=dict(finite=all(r['finite'] for r in rows),
               spectral_refinement=max(r['spectral_refinement'] for r in rows)<5e-6,
               position_refinement=max(r['position_refinement'] for r in rows)<5e-6,
               method_agreement=max(r['method_difference'] for r in rows)<5e-6,
               nontrivial_complex_continuation=max(r['imaginary_field'] for r in rows[1:])>1e-3,
               inputs_unchanged=all(core.sha(core.ROOT/n)==v for n,v in inputs.items()))
    report=dict(inputs=inputs,artifacts={p.name:core.sha(p) for p in out.iterdir() if p.is_file()},
                indices=INDICES.tolist(),rows=rows,gates=gates,all_pass=all(gates.values()),seconds=time.monotonic()-start,
                scope='Sampled free prepared scalar jets at real Poincare times; no gravity or modular entropy.',
                global_error_certified=False,entropy_complete=False)
    core.record(out/'report.json',report)
    print(json.dumps({'all_pass':report['all_pass'],'gates':gates,'seconds':report['seconds']}),flush=True)
    raise SystemExit(0 if report['all_pass'] else 1)


if __name__=='__main__':main()
