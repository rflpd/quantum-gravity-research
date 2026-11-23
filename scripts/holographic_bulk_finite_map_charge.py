"""Local EH charge forms for the actual-source total finite linearized map."""
import argparse
from functools import lru_cache
import itertools
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify
import holographic_bulk_metric as prepared

C=3/np.sqrt(2)
OUT=ROOT/'data/derived/holographic-bulk-finite-map-charge-v1/report.json'
KEYS=[(nt,nz,nx) for nt in [0,2] for nz in range(4-nt) for nx in range(4-nt-nz)]
TKEYS=[key for key in KEYS if key[1]==0]


@lru_cache(maxsize=1)
def kernels():
    z,x,e=sp.symbols('z x e',real=True)
    f=z**3/(z*z+x*x+e*e)**3
    expressions={k:(-1)**(k[0]//2)*sp.diff(f,e,k[0],z,k[1],x,k[2]) for k in KEYS}
    return [sp.lambdify((z,x,e),[expressions[k] for k in keys],'numpy',cse=True) for keys in [KEYS,TKEYS]]


def scalar_data(z,x,ns,nphi,radial):
    bx,eta,w=prepared.source_grid(ns,nphi)
    w=2*w
    dx=x-bx
    full,lower=kernels()
    F={k:float(np.dot(w,a)) for k,a in zip(KEYS,full(z,dx,eta))}
    I={k:0. for k in TKEYS}
    D=I.copy()
    nodes,weights=np.polynomial.legendre.leggauss(radial)
    for t,weight in zip(z*(nodes+1)/2,z*weights/2):
        for k,values in zip(TKEYS,lower(t,dx,eta)):
            term=weight*np.dot(w,values)/t
            I[k]+=term
            D[k]+=(z*z-t*t)*term
    def lookup(table,indices):
        key=tuple(indices.count(i) for i in range(3))
        return table.get(key,0.)
    return F,I,D,lookup


def connection(g,dg):
    inv=np.linalg.inv(g)
    return np.array([[[sum(inv[a,d]*(dg[b,d,c]+dg[c,d,b]-dg[d,b,c])/2
        for d in range(3)) for c in range(3)] for b in range(3)] for a in range(3)])


def geometry(z):
    g=np.diag([-1.,1.,1.])/z**2
    dg=np.zeros((3,3,3)); dg[1]=-2*g/z
    return g,dg,connection(g,dg)


def epsilon(g):
    result=np.zeros((3,3,3))
    for perm in itertools.permutations(range(3)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        result[perm]=-np.sqrt(abs(np.linalg.det(g)))*sign
    return result


def noether(g,dg,v,dv):
    inv=np.linalg.inv(g)
    cov=dv+np.einsum('cde,e->dc',connection(g,dg),v)
    return -np.einsum('abc,bd,dc->a',epsilon(g),inv,cov)/(16*np.pi)


def charge(g,dg,h,dh,v,dv):
    inv=np.linalg.inv(g); conn=connection(g,dg); eps=epsilon(g)
    nh=dh-np.einsum('cda,cb->dab',conn,h)-np.einsum('cdb,ac->dab',conn,h)
    dc=np.array([[[sum(inv[c,f]*(nh[d,e,f]+nh[e,d,f]-nh[f,d,e])/2
        for f in range(3)) for e in range(3)] for d in range(3)] for c in range(3)])
    nv=dv+np.einsum('cde,e->dc',conn,v)
    raised=inv@h@inv
    tr=float(np.sum(inv*h))
    variation=.5*tr*np.einsum('bd,dc->bc',inv,nv)-np.einsum('bd,dc->bc',raised,nv)+np.einsum('bd,cde,e->bc',inv,dc,v)
    deltaQ=-np.einsum('abc,bc->a',eps,variation)/(16*np.pi)
    potential=np.einsum('ce,df,def->c',inv,inv,nh)-np.einsum('cd,ef,def->c',inv,inv,nh)
    contraction=np.einsum('b,cba,c->a',v,eps,potential)/(16*np.pi)
    return deltaQ-contraction,deltaQ


def fields(y,ns=48,nphi=96,radial=24):
    R=prepared.BALL; z=R/np.cosh(y); x=R*np.tanh(y)
    F,I,D,get=scalar_data(z,x,ns,nphi,radial)
    f=F[(0,0,0)]; iv=I[(0,0,0)]
    f1=np.array([get(F,[a]) for a in range(3)])
    f2=np.array([[get(F,[a,b]) for b in range(3)] for a in range(3)])
    f3=np.array([[[get(F,[a,b,c]) for c in range(3)] for b in range(3)] for a in range(3)])
    g,dg,conn=geometry(z)
    hp=-C*(f2-np.einsum('cab,c->ab',conn,f1)-g*f)
    dhp=np.zeros((3,3,3))
    for d in range(3):
        dconn=-conn/z if d==1 else np.zeros_like(conn)
        dhp[d]=-C*(f3[d]-np.einsum('cab,c->ab',dconn,f1)-np.einsum('cab,c->ab',conn,f2[d])-dg[d]*f-g*f1[d])
    hc=np.zeros((3,3)); dhc=np.zeros((3,3,3))
    for a in [0,2]:
        for b in [0,2]:
            eta=(-1 if a==0 else 1)*int(a==b)
            q=C*(f+iv)*eta+C*get(D,[a,b])/2
            hc[a,b]=q/z**2
            for d in range(3):
                if d==1:
                    dq=C*(f1[1]+f/z)*eta+C*z*get(I,[a,b])
                else:
                    dq=C*(f1[d]+get(I,[d]))*eta+C*get(D,[d,a,b])/2
                dhc[d,a,b]=dq/z**2-(2*q/z**3 if d==1 else 0)
    v=np.array([0.,C*z*(z*f1[1]-iv)/2,C*(get(D,[2])+2*z*z*f1[2])/4])
    dv=np.zeros((3,3))
    dv[0,0]=-C*(get(D,[0,0])+2*z*z*f2[0,0])/4
    dv[1,1]=C*(2*z*f1[1]+z*z*f2[1,1]-iv-f)/2
    dv[2,1]=C*z*(z*f2[1,2]-get(I,[2]))/2
    dv[1,2]=C*(2*z*get(I,[2])+4*z*f1[2]+2*z*z*f2[1,2])/4
    dv[2,2]=C*(get(D,[2,2])+2*z*z*f2[2,2])/4
    dK=-2*np.pi/R*np.array([[0.,z,x],[z,0.,0.],[x,0.,0.]])
    ddK=np.zeros((3,3,3))
    for a in range(3): ddK[a,a,0]=-2*np.pi/R
    ddK[0,1,1]=ddK[1,0,1]=-2*np.pi/R
    ddK[0,2,2]=ddK[2,0,2]=-2*np.pi/R
    zeta=-v@dK
    dzeta=np.einsum('db,ba->da',dK,dv)-np.einsum('db,ba->da',dv,dK)-np.einsum('b,dba->da',v,ddK)
    bp=np.einsum('cb,ac->ab',hc,dK)+np.einsum('ac,bc->ab',hc,dK)
    dbp=np.einsum('dc,cab->dab',dK,dhc)+np.einsum('dcb,ac->dab',dhc,dK)+np.einsum('cb,dac->dab',hc,ddK)+np.einsum('dac,bc->dab',dhc,dK)+np.einsum('ac,dbc->dab',hc,ddK)
    lie=np.einsum('c,cab->ab',v,dg)+np.einsum('cb,ac->ab',g,dv)+np.einsum('ac,bc->ab',g,dv)
    u=np.array([0.,-z*x/R,z*z/R])
    return dict(g=g,dg=dg,hp=hp,dhp=dhp,hc=hc,dhc=dhc,v=v,dv=dv,zeta=zeta,dzeta=dzeta,bp=bp,dbp=dbp,dK=dK,u=u,
        metric_error=float(np.linalg.norm(hc-hp-lie)/max(np.linalg.norm(hc),np.linalg.norm(hp))),time_jet=float(dv[0,0]))


def local(y,ns=48,nphi=96):
    d=fields(y,ns,nphi)
    one,_=charge(d['g'],d['dg'],d['hp'],d['dhp'],d['zeta'],d['dzeta'])
    two,_=charge(d['g'],d['dg'],d['bp'],d['dbp'],d['v'],d['dv'])
    calibration,_=charge(d['g'],d['dg'],d['hp'],d['dhp'],np.zeros(3),d['dK'])
    return np.array([one@d['u'],two@d['u']]),dict(metric_error=d['metric_error'],
        calibration_error=float(abs(calibration@d['u']-d['u']@d['hp']@d['u']/8)),time_jet=d['time_jet'])


def integrate(L,order=96,ns=48,nphi=96):
    x,w=np.polynomial.legendre.leggauss(order)
    return L*np.array([local(float(y),ns,nphi)[0] for y in L*x]).T@w


def make_report():
    checks=[]
    for y in [0.,.7,2.]:
        values,check=local(y)
        d=fields(y); step=1e-4
        _,analytic=charge(d['g'],d['dg'],d['hp'],d['dhp'],d['zeta'],d['dzeta'])
        numerical=(noether(d['g']+step*d['hp'],d['dg']+step*d['dhp'],d['zeta'],d['dzeta'])-noether(d['g']-step*d['hp'],d['dg']-step*d['dhp'],d['zeta'],d['dzeta']))/(2*step)
        check.update(Y=y,charges=values.tolist(),deltaQ_error=float(np.max(np.abs(analytic-numerical))))
        checks.append(check)
    rows=[dict(L=L,charges=integrate(L).tolist()) for L in [4.,6.,8.]]
    ref=np.array(rows[-1]['charges'])
    refinements={name:float(np.max(np.abs(value/ref-1))) for name,value in [
        ('surface',integrate(8.,64)),('source',integrate(8.,ns=64,nphi=128))]}
    gates=dict(metric=max(r['metric_error'] for r in checks)<1e-10,
        calibration=max(r['calibration_error'] for r in checks)<1e-11,
        deltaQ=max(r['deltaQ_error'] for r in checks)<1e-10,
        even_time_retained=max(abs(r['time_jet']) for r in checks)>1e-8,
        nonzero=bool(np.min(np.abs(ref))>1e-12),
        endpoint=bool(np.max(np.abs(np.array(rows[-2]['charges'])/ref-1))<2e-5),
        refinement=max(refinements.values())<2e-5)
    paths=['docs/holographic_bulk_finite_map_charge_protocol_20261013.md',
        'scripts/holographic_bulk_finite_map_charge.py','tests/test_holographic_bulk_finite_map_charge.py',
        'scripts/holographic_bulk_metric.py']
    return dict(checks=checks,rows=rows,refinements=refinements,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},scope='Two separately oriented local EH forms for specified total linearized gauge map; not full entropy.')


def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--verify',action='store_true')
    args=parser.parse_args(); report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report); print('Full finite-map charge replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'; OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle: handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']: raise SystemExit('Failed gates preserved')


if __name__=='__main__': main()
