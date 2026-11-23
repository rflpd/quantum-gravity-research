"""Full finite-domain sourced balance of the total linearized metric map."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import itertools
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify
import holographic_bulk_finite_map_charge as charge

OUT=ROOT/'data/derived/holographic-bulk-total-balance-v1/report.json'
FKEYS=[(t,z,x) for t in [0,2,4] for z in range(5-t) for x in range(5-t-z)]
TKEYS=[k for k in FKEYS if k[1]==0]


@lru_cache(maxsize=1)
def compiled():
    t,z,x=coords=sp.symbols('t z x',real=True)
    F,I,D=[sp.Function(n)(*coords) for n in ['F','I','D']]
    fields=[F,I,D]
    C=3/sp.sqrt(2); eta=sp.diag(-1,1,1); g=eta/z**2
    conn=[[[(-int(a==b)*int(c==1)-int(a==c)*int(b==1)+eta[b,c]*eta[a,1])/z
        for c in range(3)] for b in range(3)] for a in range(3)]
    hp=sp.Matrix(3,3,lambda a,b:-C*(sp.diff(F,coords[a],coords[b])-sum(conn[c][a][b]*sp.diff(F,coords[c]) for c in range(3))-g[a,b]*F))
    H=sp.zeros(3)
    for a in [0,2]:
        for b in [0,2]: H[a,b]=(C*(F+I)*eta[a,b]+C*sp.diff(D,coords[a],coords[b])/2)/z**2
    v=sp.Matrix([-C*(sp.diff(D,t)+2*z*z*sp.diff(F,t))/4,
        C*z*(z*sp.diff(F,z)-I)/2,C*(sp.diff(D,x)+2*z*z*sp.diff(F,x))/4])
    slots={}; args=[]
    for field,keys in [(F,FKEYS),(I,TKEYS),(D,TKEYS)]:
        for key in keys:
            symbol=sp.Symbol(str(field.func)+''.join(map(str,key)))
            slots[(field,key)]=symbol; args.append(symbol)
    def reduce(expr):
        while True:
            mapping={}
            for deriv in expr.atoms(sp.Derivative):
                if deriv.expr not in [I,D]: continue
                count=dict(deriv.variable_count); nz=count.get(z,0)
                if nz:
                    base=F/z if deriv.expr==I else 2*z*I
                    mapping[deriv]=sp.diff(base,z,nz-1,t,count.get(t,0),x,count.get(x,0))
            if not mapping: break
            expr=expr.xreplace(mapping)
        mapping={field:slots[(field,(0,0,0))] for field in fields}
        for deriv in expr.atoms(sp.Derivative):
            count=dict(deriv.variable_count); key=tuple(count.get(c,0) for c in coords)
            mapping[deriv]=0 if key[0]%2 else slots[(deriv.expr,key)]
        return expr.xreplace(mapping)
    expressions=[]
    for tensor in [hp,H,v]:
        flat=list(tensor)
        expressions.extend(flat)
        expressions.extend(sp.diff(e,c) for c in coords for e in flat)
        expressions.extend(sp.diff(e,c,d) for c in coords for d in coords for e in flat)
    evaluator=sp.lambdify([z,*args],[reduce(e) for e in expressions],'numpy',cse=True)
    zz,dx,e=sp.symbols('zz dx e',real=True)
    kernel=zz**3/(zz*zz+dx*dx+e*e)**3
    kvals={k:(-1)**(k[0]//2)*sp.diff(kernel,e,k[0],zz,k[1],dx,k[2]) for k in FKEYS}
    full=sp.lambdify((zz,dx,e),[kvals[k] for k in FKEYS],'numpy',cse=True)
    lower=sp.lambdify((zz,dx,e),[kvals[k] for k in TKEYS],'numpy',cse=True)
    return evaluator,full,lower


def jets(z,x,ns=24,nphi=48,radial=16):
    evaluator,full,lower=compiled()
    bx,eta,w=charge.prepared.source_grid(ns,nphi); w=2*w; dx=x-bx
    f=np.array([np.dot(w,a) for a in full(z,dx,eta)])
    iv=np.zeros(len(TKEYS)); dv=iv.copy()
    nodes,weights=np.polynomial.legendre.leggauss(radial)
    for u,weight in zip(z*(nodes+1)/2,z*weights/2):
        a=weight*np.array([np.dot(w,b) for b in lower(u,dx,eta)])/u
        iv+=a; dv+=(z*z-u*u)*a
    packed=np.array(evaluator(z,*f,*iv,*dv),dtype=float)
    result=[]; offset=0
    for shape in [(3,3),(3,3),(3,)]:
        size=int(np.prod(shape))
        for order in range(3):
            count=size*3**order
            result.append(packed[offset:offset+count].reshape((3,)*order+shape))
            offset+=count
    return result


def lie(K,dK,ddK,h,dh,d2h):
    value=np.einsum('c,cab->ab',K,dh)+np.einsum('cb,ac->ab',h,dK)+np.einsum('ac,bc->ab',h,dK)
    derivative=np.einsum('dc,cab->dab',dK,dh)+np.einsum('c,dcab->dab',K,d2h)+np.einsum('dcb,ac->dab',dh,dK)+np.einsum('cb,dac->dab',h,ddK)+np.einsum('dac,bc->dab',dh,dK)+np.einsum('ac,dbc->dab',h,ddK)
    return value,derivative


def theta(g,dg,h,dh):
    inv=np.linalg.inv(g); conn=charge.connection(g,dg)
    nh=dh-np.einsum('cda,cb->dab',conn,h)-np.einsum('cdb,ac->dab',conn,h)
    potential=np.einsum('ce,df,def->c',inv,inv,nh)-np.einsum('cd,ef,def->c',inv,inv,nh)
    return np.einsum('cab,c->ab',charge.epsilon(g),potential)/(16*np.pi)


def omega(g,dg,h,dh,b,db,step):
    dbtheta=(theta(g+step*b,dg+step*db,h,dh)-theta(g-step*b,dg-step*db,h,dh))/(2*step)
    dhtheta=(theta(g+step*h,dg+step*dh,b,db)-theta(g-step*h,dg-step*dh,b,db))/(2*step)
    return dbtheta-dhtheta


def point(z,x,ns=24,nphi=48,radial=16,step=1e-3):
    hp,dhp,d2hp,H,dH,d2H,v,dv,d2v=jets(z,x,ns,nphi,radial)
    R=charge.prepared.BALL
    g,dg,_=charge.geometry(z)
    K=np.array([np.pi*(R*R-z*z-x*x)/R,0.,0.])
    dK=-2*np.pi/R*np.array([[0.,z,x],[z,0.,0.],[x,0.,0.]])
    ddK=np.zeros((3,3,3))
    for a in range(3): ddK[a,a,0]=-2*np.pi/R
    ddK[0,1,1]=ddK[1,0,1]=ddK[0,2,2]=ddK[2,0,2]=-2*np.pi/R
    zeta=K@dv-v@dK
    dzeta=np.einsum('db,ba->da',dK,dv)+np.einsum('b,dba->da',K,d2v)-np.einsum('db,ba->da',dv,dK)-np.einsum('b,dba->da',v,ddK)
    A,dA=lie(K,dK,ddK,hp,dhp,d2hp); B,dB=lie(K,dK,ddK,H,dH,d2H)
    first,_=charge.charge(g,dg,hp,dhp,zeta,dzeta)
    second,_=charge.charge(g,dg,B,dB,v,dv)
    inv=np.linalg.inv(g); eps=charge.epsilon(g)
    def matter(vector,tensor):
        return float(np.einsum('b,ab,a->',g@vector,inv@tensor@inv,eps[:,1,2])/(16*np.pi))
    current=omega(g,dg,H,dH,B,dB,step)-omega(g,dg,hp,dhp,A,dA,step)
    return np.array([current[1,2],matter(zeta,hp),matter(v,A),*(-first+second)])


def task(args): return point(*args)


def integrated(pool,wall,order,ns=24,nphi=48,radial=16,step=1e-3):
    R=charge.prepared.BALL; bound=np.arccos(wall/R)
    nodes,weights=np.polynomial.legendre.leggauss(order)
    jobs=[]; metadata=[]
    for angle,wa in zip(bound*nodes,bound*weights):
        x=R*np.sin(angle); top=R*np.cos(angle)
        for z,wz in zip(wall+(top-wall)*(nodes+1)/2,weights*(top-wall)/2):
            jobs.append((z,x,ns,nphi,radial,step)); metadata.append(('volume',wa*wz*R*np.cos(angle),0.))
        jobs.append((wall,x,ns,nphi,radial,step)); metadata.append(('bottom',wa*R*np.cos(angle),0.))
        jobs.append((top,x,ns,nphi,radial,step)); metadata.append(('RT',wa*R*np.sin(angle),-wa*R*np.cos(angle)))
    sums=dict(lhs=0.,source_zeta=0.,source_gamma=0.,bottom=0.,RT=0.)
    for value,(kind,w1,w2) in zip(pool.map(task,jobs,chunksize=4),metadata):
        if kind=='volume':
            sums['lhs']-=w1*value[0]; sums['source_zeta']+=w1*value[1]; sums['source_gamma']-=w1*value[2]
        elif kind=='bottom': sums['bottom']+=w1*value[5]
        else: sums['RT']+=w1*value[4]+w2*value[5]
    rhs=sum(sums[k] for k in ['source_zeta','source_gamma','bottom','RT'])
    scale=max(abs(sums['lhs']),abs(rhs),1e-30)
    return dict(wall=wall,order=order,values={k:float(v) for k,v in sums.items()},rhs=float(rhs),
        relative_error=float(abs(sums['lhs']-rhs)/scale),
        omit_stress=float(abs(sums['source_zeta']+sums['source_gamma'])/scale),omit_bottom=float(abs(sums['bottom'])/scale))


def make_report():
    local=[]
    for z,x in [(.12,.05),(.23,-.08),(.32,.03)]:
        value=point(z,x); h=5e-5
        dq=(point(z+h,x)[5]-point(z-h,x)[5]-point(z,x+h)[4]+point(z,x-h)[4])/(2*h)
        rhs=dq-value[1]+value[2]
        local.append(dict(z=z,x=x,lhs=float(value[0]),rhs=float(rhs),relative_error=float(abs(value[0]-rhs)/max(abs(value[0]),abs(rhs),1e-30))))
    with ProcessPoolExecutor(max_workers=6) as pool:
        rows=[integrated(pool,w,n) for w in [.04,.08] for n in [12,18,24]]
        source=integrated(pool,.08,24,32,64,24)
        step=integrated(pool,.08,24,step=5e-4)
    last=rows[-1]
    refinements=dict(source=abs(source['values']['lhs']/last['values']['lhs']-1),potential_step=abs(step['values']['lhs']/last['values']['lhs']-1))
    gates=dict(local_identity=max(r['relative_error'] for r in local)<1e-5,
        integrated=max(rows[i]['relative_error'] for i in [2,5])<2e-5,
        quadrature=max(abs(rows[i-1]['values']['lhs']/rows[i]['values']['lhs']-1) for i in [2,5])<2e-5,
        refinements=max(refinements.values())<2e-5,
        stress_required=min(rows[i]['omit_stress'] for i in [2,5])>1e-4)
    paths=['docs/holographic_bulk_total_balance_protocol_20261013.md','scripts/holographic_bulk_total_balance.py',
        'tests/test_holographic_bulk_total_balance.py','scripts/holographic_bulk_finite_map_charge.py','scripts/holographic_bulk_metric.py']
    return dict(local=local,rows=rows,source_control=source,step_control=step,refinements=refinements,
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Finite wedge sourced gauge balance for specified total map; not physical inverse or full entropy.')


def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--verify',action='store_true')
    args=parser.parse_args(); report=make_report()
    if args.verify: verify(json.loads(OUT.read_text()),report); print('Full total-balance replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'; OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle: handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']: raise SystemExit('Failed gates preserved')


if __name__=='__main__': main()
