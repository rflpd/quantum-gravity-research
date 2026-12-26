"""E80. Interval proof for families of integer spectra on finite crossing rows."""
import json
from flint import arb as R, arb_mat as M, arb_poly as P, ctx
from einstein_strip import (GAP, ROOT, SHIFT, budget, column, constant, derivative,
    equation, harmonics, high, low, pairs, samples, term, vacuum)
from einstein_low_spin import selfdual
from einstein_rank import thermal

EXTRA = [(210,1900),(220,1840),(165,2100),(230,1800),
         (185,2200),(150,2400),(250,1600),(170,2000)]
LOCKED = {0, 1, 125, 128, 131, 132, 134, 135}
MASS = 5*10**17


def tests():
    return samples()+[(R(i)/1000, R(j)/1000, 0) for i,j in EXTRA]


def row_norm(A):
    return max(sum(abs(A[i,j]) for j in range(A.ncols())).upper() for i in range(A.nrows()))


def anchors(rows):
    pts, ids = json.loads((ROOT/'two-nodes.json').read_text())
    active = [pairs()[i] for i in ids]
    extra, p = tests(), 2*R.pi()
    def col(t,j):
        return (column(rows,t,j)+[equation(t,j,s) for s in extra]
                +[term(t,j,l,r,0) for l,r in active])
    base = [(R(i)/32+(R('1e-7') if i>=96 else 0),j) for i,j in pts]
    if len(base)!=140 or len(ids)!=7 or len(rows)!=118:
        raise ValueError('dimensions')
    if pts[:2]!=[[88,0],[88,1]] or any(type(j)!=int or j<0 or not t>max(3,j)+R('1e-16')
                                          for t,j in base[2:]):
        raise ValueError('anchor support')
    B = M([col(t,j) for t,j in base]).transpose()
    Q = B.inv()
    norm = (-p*SHIFT).exp()
    rhs = M([[-z] for z in vacuum(rows)+[constant(x) for x in extra]]
            +[[norm*budget(l,r)*R('.99995')] for l,r in active])
    w = (Q*rhs).entries()
    t,j = R('8.5'),4
    v = (Q*M([[x] for x in col(t,j)])).entries()
    amount = min((a/(4*abs(b))).lower() for a,b in zip(w,v,strict=True) if not b.contains(0))
    data = [(u,k,a-amount*b) for (u,k),a,b in zip(base,w,v,strict=True)]+[(t,j,amount)]
    if not all(a>0 for _,_,a in data):
        raise ArithmeticError('anchor weights')
    return data, Q, ids


def envelope(rows,Q,ids):
    # Enclose the entire column after projection, for t in [g,3].
    active = [pairs()[i] for i in ids]
    z = P([R(23)/8, R(1)/8])
    h = harmonics(z,2,12)
    f = [poly(z)*h[m//2][0] for m,poly in rows]
    # Last 22 entries are exponentials. Approximate by Taylor polynomials
    # with a uniform absolute remainder on [-1,1].
    def exp_row(l,r,x):
        u = R.pi()*(2-l-r)/8
        v = term(R(23)/8,2,l,r,x)
        coeff = [v]
        for k in range(1,161):
            coeff.append(coeff[-1]*u/k)
        error = abs(coeff[-1]*u/161)*abs(u).exp()
        coeff[0] += R(0,error.upper())
        return P(coeff)
    for l,r,x in tests():
        d=l*r+x*x
        u=r/d
        f.append(exp_row(l,r,x)-exp_row(u,u if x else l/d,-x/d)*(1/d.sqrt()))
    f.extend(exp_row(l,r,0) for l,r in active)
    size = max(g.degree() for g in f)+1
    coeff = Q*M([[g[i] for i in range(size)] for g in f])
    mass = R(MASS)*(-16*R.pi()).exp()
    out=[]
    for i in range(140):
        response=P([coeff[i,k] for k in range(size)])
        # Include every weighted average over the injected support, and zero.
        v=response(R(0,1))
        out.append(v.union(R(0))*mass)
    return out+[R(0)]


def ranges(data,change):
    p=2*R.pi()
    ans=[]
    for (t,j,w),c in zip(data,change,strict=True):
        unit=(-p*(t+SHIFT)).exp()
        ans.append((w-c+R(0,unit.upper()))/w)
    print('ratios',min(x.lower() for x in ans).str(7),max(x.upper() for x in ans).str(7),flush=True)
    if not all(x>R('.1') and x<2 for x in ans):
        raise ArithmeticError('rounding ratios')
    return ans


def budgets(data,rat,ids):
    p,norm=2*R.pi(),(-2*R.pi()*SHIFT).exp()
    rad=R('1e-16')
    def upper(l,r):
        cost=sum(w*rho.upper()*term(t,j,l,r,0) for (t,j,w),rho in zip(data,rat,strict=True))
        # The injected total is bounded in units N exp(-p Delta).
        return (cost*(R.pi()*(l+r)*rad).exp()+R(MASS)*(-8*p).exp()*
                term(R(23,1)/8,2,l,r,0))/norm
    dual={40:(170,2000),53:(175,2250)}
    slacks=[]
    for i,(l,r) in enumerate(pairs()):
        if i in ids:
            unit=max((-p*(t+SHIFT)).exp()/w for t,j,w in data)
            v=1-R('.99995')*(1+10*unit)*(R.pi()*(l+r)*rad).exp()
        elif i in dual:
            # The indices 40 and 53 are exactly the last and second
            # crossing samples in tests(), respectively. Check the grid.
            u,b=dual[i]
            if (int((1000*l).unique_fmpz()),int((1000*r).unique_fmpz()))!=(u,b):
                raise ArithmeticError('grid index')
            x,y,z=tests()[-1 if i==40 else 1]
            if z or (int((1000*x).unique_fmpz()),int((1000*y).unique_fmpz()))!=(u,b):
                raise ArithmeticError('sample index')
            v=1-upper(1/l,1/r)/thermal(1/r,selfdual())
        else:
            v=1-upper(l,r)/budget(l,r)
        if not v>0:
            raise ArithmeticError('budget',i,v)
        slacks.append(v)
    print('minimum slack',min(slacks).str(7),flush=True)
    if len(slacks)!=205:
        raise ArithmeticError('budget count')
    l,r=R(1)/5,R(9)/5
    # Drop the positive dual primary trace for an upper bound.
    held=(constant((l,r,0))/norm+upper(l,r))/budget(l,r)
    print('held upper',held.str(8))
    if not held < R("-.12"):
        raise ArithmeticError("held failure not separated")
    return slacks,held


def contraction(rows,data,*,extra=None,locked=LOCKED,polynomial=None,initial_limit="4e-18"):
    extra,p=tests() if extra is None else extra,2*R.pi()
    free=[item for i,item in enumerate(data) if i not in locked]
    n=len(rows)+len(extra)+int(polynomial is not None)
    if len(free)!=n or not {0,1}.issubset(locked):
        raise ArithmeticError('movable anchors')
    def jacobian(t,j,w,moving):
        h=R(0,R('1e-16')) if moving else R(0)
        arg=P([t,1])
        angular=harmonics(t+h,j,12)
        values=[]
        for m,f in rows:
            a,b=angular[m//2]
            # Evaluate in powers of displacement to avoid catastrophic
            # cancellation in the high-degree radial polynomials.
            if moving:
                g=f(arg)
                u,v=g(h),g.derivative()(h)
            else:
                u,v=f(t),f.derivative()(t)
            values.append(v*a+u*(b-p*a))
        values.extend(derivative(t+h,j,s) for s in extra)
        if polynomial is not None:
            g=polynomial(j)(arg)
            values.append(g.derivative()(h)-p*g(h))
        scale=w*(-p*h).exp()
        return [x*scale for x in values]
    J=M([jacobian(t,j,w,False) for t,j,w in free]).transpose()
    inv=J.inv()
    def error(t,j):
        unit=(-p*(t+SHIFT)).exp()
        values=column(rows,t,j)+[equation(t,j,s) for s in extra]
        if polynomial is not None:
            values.append(polynomial(j)(t))
        return [unit*x for x in values]
    err=row_norm(inv*M([error(t,j) for t,j,_ in data]).transpose())
    print('initial error',err.str(7),flush=True)
    if not err<R(initial_limit):
        raise ArithmeticError('initial error')
    with ctx.workdps(210):
        H=M([jacobian(t,j,w,True) for t,j,w in free]).transpose()
        contraction_bound=row_norm(inv*(H-J))
    print('derivative variation',contraction_bound.str(7),flush=True)
    if not contraction_bound<R('.01'):
        raise ArithmeticError('derivative variation')
    return err,contraction_bound


def held_polynomial(data,ratios):
    """E79 is a further equality for a full spectrum. Drop injected positives."""
    from einstein_two_cap import base,fixed
    B,residual=base()
    radius=R(0,R('1e-16'))
    for (t,j,w),ratio in zip(data,ratios,strict=True):
        f=fixed(B,j)
        residual+=w*ratio*(-2*R.pi()*radius).exp()*f(P([t,1]))(radius)
    print('E79 residual lower',residual.lower().str(8),flush=True)
    if not residual>R('.005'):
        raise ArithmeticError('held polynomial')
    return residual.lower()


def verify(rows):
    data,Q,ids=anchors(rows)
    ratios=ranges(data,envelope(rows,Q,ids))
    with ctx.workdps(100):
        slack,held=budgets(data,ratios,ids)
    gap=held_polynomial(data,ratios)
    return contraction(rows,data),held,gap


if __name__=='__main__':
    ctx.dps=700
    verify(low(25)+high())
