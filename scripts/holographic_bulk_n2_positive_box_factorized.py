#!/usr/bin/env python3
"""Factorized interval enclosure of the same fixed positive box, not a full sign proof."""
import argparse
from decimal import Decimal
from functools import lru_cache
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import time

ROOT=Path(__file__).resolve().parents[1]
JET='scripts/holographic_bulk_n2_sign_certificate_review_20261030.py'
spec=importlib.util.spec_from_file_location('original_interval_jet',ROOT/JET)
jet=importlib.util.module_from_spec(spec);spec.loader.exec_module(jet)
iv=jet.iv
iv.dps=45
A=iv.sqrt(2)-1;Y0=iv.mpf(13)/100;X0=iv.sqrt(A*A-Y0*Y0)
R=iv.mpf(2)/5;EPS=iv.mpf(1)/25;ELL=iv.mpf(4)/25;R0=4*Y0/iv.sqrt(3)
ZN=1-iv.mpf(84)/625*iv.exp(-5)+iv.mpf(804)/625*iv.exp(-10)
BOX=[('.31','.37'),('.02','.08'),('.1','.3'),('.4','.6'),('.3','.6'),('5.4','6.0')]


def forward(r,x,y):
    dr=x*x-y*y-A*A;di=2*x*y
    modulus=iv.sqrt(dr*dr+di*di)
    # This box has negative dr and positive di. Avoid subtractive sqrt bounds.
    if not bool(dr.b<0) or not bool(di.a>0):raise ValueError('Wrong root chart')
    si=iv.sqrt((modulus-dr)/2);sr=di/(2*si)
    root=(sr,si);z=(x,y);h=((x+sr)/2,(y+si)/2)
    quotient=jet.cdiv(z,root);hp=((1+quotient[0])/2,quotient[1]/2)
    hpp=jet.cdiv((-A*A/2,iv.mpf(0)),jet.cmul(jet.cmul(root,root),root))
    b=jet.cdiv(hpp,hp);H=1+r*r*(b[0]*b[0]+b[1]*b[1])/4
    term=jet.cmul(hp,jet.cconj(b))
    return (r*iv.sqrt(hp[0]*hp[0]+hp[1]*hp[1])/H,
            h[0]-r*r*term[0]/(2*H),h[1]-r*r*term[1]/(2*H))


def normal():
    E,_=jet.geometry([R,X0,Y0]);p=[e.v for e in E]
    j=[e.g[1]*(2*Y0*Y0)+e.g[2]*(-2*X0*Y0) for e in E]
    u,x,y=p;du,dx,dy=j
    tangent=[du*(iv.mpf(1)/2-(1+x*x+y*y)/(2*u*u))+(x*dx+y*dy)/u,
       dx/u-x*du/(u*u),dy/u-y*du/(u*u),
       du*(-iv.mpf(1)/2-(1-x*x-y*y)/(2*u*u))-(x*dx+y*dy)/u]
    return [v/(iv.sqrt(3)*A*(R/R0-R0/R)/2) for v in tangent]


N=normal();PLANE_SCALE=N[0]+N[3]
CX=N[1]/PLANE_SCALE;CY=N[2]/PLANE_SCALE


def cap(y):
    exp_half=iv.exp(iv.mpf(1)/2);gap=(exp_half-1)/(2*(exp_half+1))
    t=(y-gap)/gap
    if bool(t.a>=1):return iv.mpf(1)
    if not bool(t.a>0) or not bool(t.b<1):raise ValueError('Split cap join')
    return 1/(1+iv.exp(-(1/(1-t)-1/t)))


def tau(r,transition):
    if transition:
        t=2*r/R-1;c=(1-t)**3*(1+3*t+6*t*t)
        minus_cprime=60/R*t*t*(1-t)**2
    else:c=iv.mpf(1);minus_cprime=iv.mpf(0)
    return iv.exp(-r/EPS)*(c/EPS+minus_cprime)/(EPS*ZN)


def heat(x,y,cx,cy):
    return iv.exp(-((x-cx)**2+(y-cy)**2)/(2*ELL*ELL))/(2*iv.pi*ELL*ELL)


def cells(n):
    result=[]
    for low,high in BOX:
        lo,hi=Decimal(low),Decimal(high);width=(hi-lo)/n
        result.append([(iv.mpf([str(lo+i*width),str(lo+(i+1)*width)]),iv.mpf(str(width))) for i in range(n)])
    return result


def calculate(n):
    if n<1 or n&(n-1):raise ValueError('Use a power-of-two subdivision')
    start=time.monotonic();grid=cells(n)
    volume=iv.mpf(1)
    for axis in grid:volume*=axis[0][1]
    external_cap=cap(Y0)
    @lru_cache(None)
    def observation(i):
        r=grid[0][i][0]
        weight=tau(r,True)/iv.sqrt(r)*(r/R0-R0/r)/2*external_cap
        return forward(r,X0,Y0),weight
    @lru_cache(None)
    def source(j,k,l):
        r,x,y=[grid[axis][idx][0] for axis,idx in [(1,j),(2,k),(3,l)]]
        point=forward(r,x,y);u,X,Y=point
        plane=(1/PLANE_SCALE-PLANE_SCALE*(u*u+(X-CX)**2+(Y-CY)**2))/(2*u)
        return point,tau(r,False)/iv.sqrt(r)*cap(y),plane
    @lru_cache(None)
    def center(m,nc):
        s,phi=grid[4][m][0],grid[5][nc][0]
        rc=iv.exp(-s-iv.mpf(1)/2);den=1+rc*rc+2*rc*iv.cos(phi)
        cx=-2*rc*iv.sin(phi)/den;cy=(1-rc*rc)/den
        omega=2*rc/den
        return cx,cy,omega**3*iv.exp(-s-1/s-1/(2-s))
    @lru_cache(None)
    def heat_pair(k,l,m,nc):
        x,y=grid[2][k][0],grid[3][l][0]
        cx,cy,weight=center(m,nc)
        return weight*heat(X0,Y0,cx,cy)*heat(x,y,cx,cy)
    @lru_cache(None)
    def geometry_kernel(i,j,k,l):
        (uo,xo,yo),ow=observation(i)
        (us,xs,ys),sw,plane=source(j,k,l)
        C=1+((uo-us)**2+(xo-xs)**2+(yo-ys)**2)/(2*uo*us)
        if not bool(C.a>1):raise ValueError('Unresolved Green singularity')
        S=iv.sqrt(C*C-1)
        minus_Gprime=(iv.mpf(1)/2+C/S)/(4*iv.pi*S*S*iv.sqrt(C+S))
        return iv.sqrt(2)*ow*sw*plane*minus_Gprime
    total=iv.mpf(0)
    # At fixed x,y the center and radial integrals factor exactly.
    # The same interval ranges enclose each factor before multiplication.
    for k,l in itertools.product(range(n),repeat=2):
        radial_sum=sum((geometry_kernel(i,j,k,l) for i,j in itertools.product(range(n),repeat=2)),iv.mpf(0))
        center_sum=sum((heat_pair(k,l,m,nc) for m,nc in itertools.product(range(n),repeat=2)),iv.mpf(0))
        total+=volume*radial_sum*center_sum
    paths=['scripts/holographic_bulk_n2_positive_box_factorized.py',
           'scripts/holographic_bulk_n2_positive_box.py',JET,
           'docs/holographic_bulk_n2_sign_certificate_review_20261030.md']
    return dict(subdivision=n,cells=n**6,precision=iv.dps,box=BOX,
        normal=[str(v) for v in N],hemisphere_center=[str(CX),str(CY)],
        hemisphere_radius=str(1/PLANE_SCALE),contribution_interval=str(total),
        contribution_lower_positive=bool(total.a>0),
        all_source_boxes_positive=all(bool(source(j,k,l)[2].a>0) for j,k,l in itertools.product(range(n),repeat=3)),
        elapsed_seconds=time.monotonic()-start,
        input_sha256={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
        scope='Interval enclosure of one fixed original six-dimensional box. No other source region is removed from the full integral; no global negative-region or coefficient-sign certificate.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--subdivision',type=int,default=2)
    parser.add_argument('--output',required=True)
    args=parser.parse_args();out=ROOT/args.output
    if out.exists():raise SystemExit('Refusing report overwrite')
    result=calculate(args.subdivision)
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:json.dump(result,handle,indent=2);handle.write('\n')
    print(json.dumps({k:result[k] for k in ['subdivision','cells','contribution_interval',
        'contribution_lower_positive','all_source_boxes_positive','elapsed_seconds']},indent=2))
