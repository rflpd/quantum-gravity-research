"""E53. Thermal and angular crossing polynomials sharing prescribed double roots."""
import json
from math import comb, factorial
import sys
from flint import arb as R, arb_poly as P, arb_mat as M, ctx
from einstein_band import SRC, nodes, positive_interval
from modular_bootstrap_certificate import cover_halfline
from modular_integer_verify import decimal

T=P([0,1])


def roots(size):
    if size==200:
        data=json.loads(SRC.with_name('tail-320.json').read_text())
        row=data['adjacent'][-1]
        if row['P']!=size:
            raise ValueError('node order')
        raw=row['levels_t'][1:]
    elif size==100:
        raw=nodes(size)
    else:
        raise ValueError('order')
    ts=[decimal(z) for z in raw]
    if not (len(ts)==size//2-1 and ts[0]>3 and all(a<b for a,b in zip(ts,ts[1:]))):
        raise ValueError('nodes')
    return ts


def interpolate(ts,m,modes=None):
    """Eliminate the first 2*len(ts) radial modes via value and slope rows."""
    if modes is None:
        modes = 2 if m==0 else 1
    size = 2*len(ts) + modes
    x = -4*R.pi()
    powers = [x**i/factorial(i) for i in range(2*size)]
    basis = [P([comb(n+2*m,n-i)*powers[i] for i in range(n+1)])
             for n in range(1,2*size,2)]
    rows = [[f(t) for f in block] for block in (basis,[p.derivative() for p in basis])
            for t in ts]
    k=2*len(ts)
    c=M([r[:k] for r in rows]).solve(M([r[k:] for r in rows]))
    return [f-sum(c[i,j]*basis[i] for i in range(k)) for j,f in enumerate(basis[k:])]


def divide(f,ts):
    """Exact interpolation implies divisibility. Remainders only check consistency."""
    for x in ts*2:
        f,r=divmod(f,T-x)
        if not r[0].contains(0):
            raise ArithmeticError('inconsistent root')
    return f


def vacuum(f,m):
    q=(-2*R.pi()).exp()
    total=R(0)
    for l in (0,1):
        for r in (0,1):
            t=R(l+r)-R(21)/4
            total+=(-q)**(l+r)*f(t)*(t*t-2*(l-r)**2 if m==2 else 1)
    return total


def build(size):
    ts=roots(size)
    g=R(11)/4
    G,K=interpolate(ts,0)
    G=G*(1/G(g))
    F=K-G*(K(R(3))/G(R(3)))
    F=F*(1/F(g))
    H,=interpolate(ts,2)
    H=H*(1/(g*g*H(g)))
    if not positive_interval(2*R.pi()*G-G.derivative(),g,R(3)):
        raise ArithmeticError('band monotonicity')
    V=vacuum(G,0)
    if not V<0:
        raise ArithmeticError('normalization')
    A=vacuum(F,0)/V
    U=vacuum(H,2)/V
    C=-V*(16*R.pi()).exp()
    return A,U,C,*(divide(f,ts) for f in (G,F,H)),H


def sign(f,start):
    return cover_halfline(f(T+start))


def exterior(f,quot,G,C,limit,band_cap,outer_cap):
    """Uniform bound on the absolute thermal contribution of a harmonic.

    f is the full radial polynomial including t^m. The omitted angular
    Chebyshev factor has absolute value at most one. quot is f with the
    common squared root product removed.
    """
    from einstein_tail import mass
    b,p,g=R(1)/5,2*R.pi(),R(11)/4
    for s in (-1,1):
        if not (positive_interval(band_cap*G+s*quot,g,R(3)) and
                positive_interval(outer_cap*G+s*quot,R(3),R(limit))):
            raise ArithmeticError('harmonic cap')
    rate=p*(1-b)
    shifted=f(T+limit)
    bound=sum(abs(x)*factorial(k)/rate**k for k,x in enumerate(shifted.coeffs()))
    return mass(b)*(p*g-rate*limit).exp()*bound/C


def exterior_checks(ts,raw_H,G,H,C,U):
    g=R(11)/4
    if not positive_interval(T**2*H-R('.999')*G,g,R(3)):
        raise ArithmeticError('band scalar')
    # The upper band bound is not needed for the pure scalar argument.
    err2=exterior(T**2*raw_H,T**2*H,G,C,100,2,500000)
    pure=(R('.999')-U-err2)/(R('.999')+500000)
    W,=interpolate(ts,4)
    W=W*(1/(g**4*W(g)))
    q=(-2*R.pi()).exp()
    def term(l,r):
        t,j=R(l+r)-R(21)/4,l-r
        return (-q)**(l+r)*(t**4-8*j*j*t*t+8*j**4)*W(t)
    mu=sum(term(l,r) for l in (0,1) for r in (0,1))/(-C*q**8)
    err4=exterior(T**4*W,T**4*divide(W,ts),G,C,100,2,10**12)
    any_spin=(mu-2-err4)/10**12
    print('exterior',*(x.str(12) for x in (err2,pure,mu,err4,any_spin)),flush=True)
    if not (pure>R('1.2e-7') and any_spin>R('9.5e-11')):
        raise ArithmeticError('exterior bound')
    return any_spin,pure


def check(size):
    ctx.dps=10*size+120
    A,U,C,G,F,H,raw_H=build(size)
    g=R(11)/4
    print(size,'A U C',*(x.str(20) for x in (A,U,C)),flush=True)
    sign(G,g)
    sign(H,g)
    D=G-F
    def functional(b,c):
        b,c=R(b),R(c)
        return b*G+c*D-T*T*H, C*(U-b-c*(1-A))
    lower=[]
    if size==100:
        exterior_checks(roots(size),raw_H,G,H,C,U)
        cases=[('.50','3.05')]
    else:
        cases=[('.535','3'),('.56','2.98')]
    for c,cut in cases:
        L,deficit=functional('.736',c)
        sign(L,R(cut))
        sign(L+2*H,g)
        sign(L+R('.265')*G,g)
        lower.append(deficit/R('.265'))
        print('scalar',cut,lower[-1].str(18),flush=True)
    # Charge losses for spin 0 and spin 1 only in their respective windows.
    L,deficit=functional('-.057','1.34')
    sign(L,3)
    sign(L+2*H,R(47)/16)
    sign(L+8*H,g)
    for j,cost in enumerate(('1.058','.793')):
        sign(L+2*j*j*H+R(cost)*G,g)
        lower.append(deficit/R(cost))
    if size==200:
        floors = (9523823278105263879, 2133*10**15, 120*10**18, 160*10**18)
    else:
        floors = (388*10**16, 1043*10**17, 1392*10**17)
    if not all(x>floor for x,floor in zip(lower,floors,strict=True)):
        raise ArithmeticError('published bound')
    print('tradeoff',*(x.str(18) for x in lower[-2:]),flush=True)
    return lower


if __name__=='__main__':
    for size in map(int,sys.argv[1:] or (100,200)):
        check(size)
