"""Action-based finite-cutoff metric variation with complete scalar sewing."""
import argparse
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.special import ndtr

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import GAP,cap_filter
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-join-variation-v1/report.json'


def bump(y):
    t = np.asarray(y)/.6
    inside = np.abs(t)<1
    safe = np.where(inside,t,0.)
    return np.where(inside,np.exp(-safe*safe/(1-safe*safe)),0.)


def operator_grid(shape=(3,5,79)):
    bounds = ((0.,2.),(-3.,3.),(-4.,4.))
    spacing = np.array([(b-a)/(n+1) for n,(a,b) in zip(shape,bounds)])
    axes = [np.linspace(a,b,n+2)[1:-1] for n,(a,b) in zip(shape,bounds)]
    points = np.stack(np.meshgrid(*axes,indexing='ij'),axis=-1).reshape(-1,3)
    indices = np.arange(np.prod(shape)).reshape(shape)
    rows,cols,base,variation = [],[],[],[]
    def add(i,j,value,delta):
        rows.append(i); cols.append(j); base.append(value); variation.append(delta)
    def coefficient(point,axis):
        z,_,y = point
        return (.5 if axis!=1 else -.5)*z*z*np.exp(-z*z)*bump(y)
    for axis,h in enumerate(spacing):
        for index in np.ndindex(shape):
            i = int(indices[index])
            if index[axis]+1<shape[axis]:
                neighbor = list(index); neighbor[axis]+=1
                j = int(indices[tuple(neighbor)])
                delta = float(coefficient((points[i]+points[j])/2,axis))/h**2
                for r,c,sign in ((i,i,1),(j,j,1),(i,j,-1),(j,i,-1)):
                    add(r,c,sign/h**2,sign*delta)
            for edge in (-1,1):
                if (edge==-1 and index[axis]==0) or (edge==1 and index[axis]==shape[axis]-1):
                    midpoint = points[i].copy(); midpoint[axis]+=edge*h/2
                    add(i,i,1/h**2,float(coefficient(midpoint,axis))/h**2)
    for i,(z,_,y) in enumerate(points):
        add(i,i,0.,-.5*(1-z*z)*np.exp(-z*z)*float(bump(y)))
    size = len(points)
    H = coo_matrix((base,(rows,cols)),shape=(size,size)).tocsc()
    V = coo_matrix((variation,(rows,cols)),shape=(size,size)).tocsc()
    return H,V,axes,spacing,indices


def source_matrix(axes,spacing,indices):
    ell = .16
    bx,eta,sw = source_grid(24,48)
    by = -np.abs(eta)
    _,x,y = axes
    hz,hx,hy = spacing
    fx = ndtr((x[:,None]+hx/2-bx)/ell)-ndtr((x[:,None]-hx/2-bx)/ell)
    fy = np.zeros((len(y),len(by)))
    nodes,weights = leggauss(24)
    for i,center in enumerate(y):
        lo,hi = center-hy/2,center+hy/2
        end = min(hi,-GAP)
        if end>lo:
            fy[i] = ndtr((end-by)/ell)-ndtr((lo-by)/ell)
        a,b = max(lo,-GAP),min(hi,-GAP/2)
        if b>a:
            t = (a+b)/2+(b-a)*nodes/2
            weight = weights*(b-a)/2*cap_filter(t)
            fy[i] += weight@ (np.exp(-(t[:,None]-by)**2/(2*ell**2))/(np.sqrt(2*np.pi)*ell))
    center = len(y)//2
    keep = np.ones((len(x),len(y)),dtype=bool); keep[:,center]=False
    factor = np.sqrt(2*np.pi)/(hz*np.sqrt(hz*hx*hy))
    ket = factor*(fx[:,None,:]*fy[None,:,:])[keep]
    bra = factor*(fx[:,None,:]*fy[::-1][None,:,:])[keep]
    S = (ket*sw)@ket.T+(bra*sw)@bra.T
    boundary = indices[0][keep]
    return S,boundary,float(np.max(np.abs(fy[center])))


def trace_pair(a,b):
    return float(np.einsum('ij,ji->',a,b))


def calculate():
    H,V,axes,spacing,indices = operator_grid()
    S,boundary,join_source = source_matrix(axes,spacing,indices)
    join = indices[:,:,len(axes[2])//2].ravel()
    interior = np.setdiff1d(np.arange(H.shape[0]),join)
    local_boundary = np.searchsorted(interior,boundary)
    A,B,E = H[interior][:,interior],H[interior][:,join].toarray(),H[join][:,join].toarray()
    dA,dB,dE = V[interior][:,interior],V[interior][:,join].toarray(),V[join][:,join].toarray()
    factor = splu(A)
    K = -factor.solve(B)
    C = np.linalg.inv(E+B.T@K)
    dK = -factor.solve(dA@K+dB)
    dN = dE+dB.T@K+K.T@dB+K.T@(dA@K)
    dC = -C@dN@C
    rhs = np.zeros((len(interior),len(boundary)))
    rhs[local_boundary,np.arange(len(boundary))] = 1.
    X = factor.solve(rhs)
    Dbb = X[local_boundary]
    dDbb = -X.T@(dA@X)
    Kb,dKb = K[local_boundary],dK[local_boundary]
    Q = Kb.T@S@Kb
    dQ = dKb.T@S@Kb+Kb.T@S@dKb
    terms = dict(conditional=trace_pair(S,dDbb),extension=trace_pair(C,dQ),join_covariance=trace_pair(Q,dC))
    rhs_full = np.zeros((H.shape[0],len(boundary)))
    rhs_full[boundary,np.arange(len(boundary))] = 1.
    full = splu(H).solve(rhs_full)
    Gbb = full[boundary]
    direct = -trace_pair(S,full.T@(V@full))
    step = 1e-4
    plus = trace_pair(S,splu(H+step*V).solve(rhs_full)[boundary])
    minus = trace_pair(S,splu(H-step*V).solve(rhs_full)[boundary])
    finite = (plus-minus)/(2*step)
    sewn = sum(terms.values())
    scale = max(abs(direct),1e-30)
    return dict(shape=list(indices.shape),source_projection='actual cap cell integrals; coarse fixed box',
                source_join_max=join_source,TrSG=trace_pair(S,Gbb),terms=terms,
                direct_derivative=direct,finite_difference=finite,
                sewn_relative_error=abs(sewn-direct)/scale,
                finite_difference_relative_error=abs(finite-direct)/scale,
                omitted_conditional_relative_error=abs(terms['extension']+terms['join_covariance']-direct)/scale,
                sewing_relative_error=float(np.linalg.norm(Gbb-Dbb-Kb@C@Kb.T)/np.linalg.norm(Gbb)))


def make_report():
    result = calculate()
    gates = dict(sewing=result['sewing_relative_error']<1e-10,
                 derivative=result['sewn_relative_error']<1e-6,
                 finite_difference=result['finite_difference_relative_error']<1e-6,
                 source_gap=result['source_join_max']==0.)
    paths = ['scripts/holographic_bulk_cap_join_variation.py',
             'tests/test_holographic_bulk_cap_join_variation.py',
             'docs/holographic_bulk_cap_join_variation_protocol_20261014.md',
             'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py']
    return dict(result=result,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full nonuniform join-variation replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report,indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
