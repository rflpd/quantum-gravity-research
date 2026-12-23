"""Bernstein replay of the four angular inequalities, adapted from E42 referee."""
from math import comb, factorial
from pathlib import Path
import json

from flint import arb as A, ctx

ROOT = Path(__file__).resolve().parents[1]/"data/derived/einstein"


def shift(p,a):
    return [sum(p[i]*comb(i,h)*a**(i-h) for i in range(h,len(p))) for h in range(len(p))]


def bern(p):
    n = len(p)-1
    return [sum(p[h]*comb(i,h)/comb(n,h) for h in range(i+1)) for i in range(n+1)]


def check(b,depth=0):
    if all(x>0 for x in b):
        return 1
    if depth>=32 or b[0]<0 or b[-1]<0:
        raise ValueError(b[0],b[-1])
    left,right = [],[]
    while b:
        left.append(b[0])
        right.append(b[-1])
        b = [(x+y)/2 for x,y in zip(b,b[1:])]
    return check(left,depth+1)+check(right[::-1],depth+1)


def replay(name):
    data = json.loads((ROOT/f'rotation-{name}.json').read_text())
    co = list(map(A,data['coefficients']))
    # B[d][k] multiplies t^d (j/t)^k.
    B = [[A(0) for _ in range(9)] for _ in range(22)]
    i = 0
    T,U = [1],[0,1]
    for m in range(5 if name=='interior' else 9):
        if m%2==0:
            for n in range(1,22-2*m,2):
                for r in range(n+1):
                    b = co[i]*comb(n+2*m,n-r)*(-4*A.pi())**r/factorial(r)
                    for k,v in enumerate(T):
                        B[m+r][k] += v*b
                i += 1
        T,U = U,[2*x-y for x,y in zip([0]+U,T+[0,0])]
    assert i==len(co)

    def poly(j):
        p = [A(0)]*22
        for d,row in enumerate(B):
            for k in range(0,min(8,d)+1,2):
                p[d-k] += row[k]*j**k
        return p

    q = (-2*A.pi()).exp()
    vac = sum(weight*sum(a*(A(-21)/4+l)**i for i,a in enumerate(poly(j)))*q**l
              for j,l,weight in [(0,0,1),(1,1,-2),(0,2,1)])
    r = A({'lower':'0.839','upper':'-0.853','interior':'0.82','classical':'0.94'}[name])
    sign = {'lower':1,'upper':-1}.get(name,0)
    if sign:
        vac += sign*2*q+r*(1-q)**2
    assert vac<0
    R = 40
    cols = []
    for l in range(5):
        p = [-row[2*l] for row in B]
        if l==1:
            p[2] += A(sign) if sign else -r
        if l==0 and sign:
            p[0] -= r
        cols.append(shift(p,A(R)))
    assert all(v>0 for row in zip(*cols) for v in bern(row))
    pieces = 0
    for j in range(R):
        low = max(A(11)/4,A(j))
        if sign:
            parts = [(low,A(R),sign*j*j-r)]
        else:
            h = A(j)+(A(1) if name=='interior' else A(1)/12)
            stop = A(R) if name=='interior' else A(39)/4
            parts = [(low,min(h,stop),-r*j*j),(max(low,h),stop,(1-r)*j*j),
                     (max(low,stop),A(R),-r*j*j)]
        for a,b,k in parts:
            if a>=b:
                continue
            f = [-x for x in poly(j)]
            f[0] += k
            pieces += check(bern([x*(b-a)**i for i,x in enumerate(shift(f,a))]))
    return vac,pieces


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ctx.prec = 300
    for name in ('classical','interior','lower','upper'):
        v,n = replay(name)
        print(name,v.str(12),n)
