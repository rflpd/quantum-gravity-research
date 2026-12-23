"""Signed spin moments from the full angular orbit with rigorous primary errors."""
import json
import sys
from pathlib import Path
from functools import lru_cache
from flint import arb as R, acb as C, ctx
from einstein_low_spin import selfdual,V

CASE = Path(__file__).resolve().parents[1]/'data/derived/einstein/moments.json'


@lru_cache(None)
def samples(k):
    """Vacuum projections plus absolute uncertainty at b=k/40, fixed precision."""
    ctx.dps = 55
    b = R(k)/40
    L = b+1/(4*b)
    if not 14<=k<=38:
        raise ValueError('outside test')
    a = R(21)/4
    p = 2*R.pi()
    # L >= 1 by AM-GM including k=20.
    mass = L*(V(L)+selfdual()*(-p*(L-1)*R(11)/4).exp())-V(1/L)
    def integral(func):
        return (2*C.integral(func,0,R(1)/2,abs_tol=R('1e-20'),
                              rel_tol=R('1e-32')).real)
    def primary(x,analytic):
        den = b*b+x*x
        if not den.real>0:
            return C(R('nan'))
        return (-p*(b/den-1/L)*R(11)/4).exp()/den.sqrt(analytic=analytic)
    err = (mass*integral(primary)).upper()
    if not err.is_finite() or not err>0:
        raise ArithmeticError('primary')
    q0 = (-p*b).exp()
    direct = [(p*a*b).exp()*x for x in [1+q0*q0,-q0,0]]
    def coeff(j):
        def vac(x,analytic):
            den = b*b+x*x
            if not den.real>0:
                return C(R('nan'))
            y = b/den
            q = (-p*y).exp()
            return (j*p*x).cos()*(p*a*y).exp()*(1+q*q-2*q*(p*x/den).cos())/den.sqrt(analytic=analytic)
        value = integral(vac)-direct[j]
        if not value.is_finite():
            raise ArithmeticError('vacuum')
        return value+R(0,err)
    return tuple(coeff(j) for j in range(3))


def moment_ratio(m,q):
    # q^2 coefficients are exact Python integers. No rounding for cancellations.
    sq = [0]*(2*len(q)-1)
    for i,x in enumerate(q):
        for j,y in enumerate(q):
            sq[i+j] += x*y
    s0 = sum(v*t for v,t in zip(sq,m[:-1],strict=True))
    s1 = sum(v*t for v,t in zip(sq,m[1:],strict=True))
    if s0>0 and s1>0:
        return s1.lower()/s0.upper()
    return R(0)


def moments(j,start,h,n):
    if j not in range(3) or h not in (1,2) or not 1<=n<=7:
        raise ValueError('invalid parameters')
    return [samples(start+i*h)[j] for i in range(2*n)]


def check(case):
    out = []
    for j,(start,h,q) in enumerate(case):
        if any(type(x) is not int for x in q):
            raise ValueError('exact coefficients only')
        m = moments(j,start,h,len(q))
        ratio = moment_ratio(m,q)
        if not ratio>0:
            raise ArithmeticError('unverified ratio')
        out.append(R(21)/4-ratio.log()*20/(R.pi()*h))
    if len(out)!=3:
        raise ValueError('missing spin')
    return out


def search():
    import numpy as np
    from scipy.linalg import eigh,hankel
    best = [float('inf')]*3
    cases = [None]*3
    for j in range(3):
        for h in (1,2):
            for n in range(1,8):
                for k in range(14,39-(2*n-1)*h):
                    m = moments(j,k,h,n)
                    x = np.array([float(i.mid()) for i in m])
                    if np.any(x<=0):
                        continue
                    x = x/x[0]
                    mat = hankel(x[:n],x[n-1:-1])
                    shifted = hankel(x[1:n+1],x[n:])
                    try:
                        _,q = eigh(shifted,mat)
                    except np.linalg.LinAlgError:
                        continue
                    q = [round(z*1e18) for z in q[:,-1]/max(abs(q[:,-1]))]
                    ratio = moment_ratio(m,q)
                    if ratio>0:
                        cap = 5.25-20*float(ratio.log())/(np.pi*h)
                        if cap<best[j]:
                            best[j] = cap
                            cases[j] = [k,h,q]
    return cases


if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--search':
        data = search()
        with Path(sys.argv[2]).open('x') as fp:
            json.dump(data,fp,indent=2)
            fp.write('\n')
    else:
        data = json.loads(CASE.read_text())
    print(data)
    print([x.str(12) for x in check(data)])
