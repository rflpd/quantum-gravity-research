"""E82–83. Integer completions of finite tests for arbitrary paired tails."""
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_two import (ROOT, SHIFT, budget, column, constant, contraction,
    equation, high, low, pairs, ranges, selfdual, term, tests, thermal, vacuum)
from einstein_two_cap import base, fixed

CUT = 1024
LOG_LIMIT = 510


def tail(l,r):
    # Dominate each signed term after aligning the smaller temperature.
    delta = min(min(l,r)-R(1)/16, max(l,r)-R(3)/8)
    if not delta > 0:
        raise ArithmeticError('uncontrolled trace')
    return (LOG_LIMIT-2*R.pi()*delta*CUT).exp()


def radial(m,f):
    # |T_{m/2}| <= 1. Monomial times the relative exponential decreases.
    p=2*R.pi()
    if not f.degree()+m < p*R(5)/8*CUT:
        raise ArithmeticError('polynomial degree')
    return sum(abs(x)*R(CUT)**(i+m) for i,x in enumerate(f.coeffs()))*(
        LOG_LIMIT-p*(SHIFT+R(5)/8*CUT)).exp()


def setup(rows,B,V):
    nodes,ids,locked=json.loads((ROOT/'graft-nodes.json').read_text())
    if len(nodes)!=141 or len(set(ids))!=6 or set(ids)&{40,53} or len(rows)!=118:
        raise ValueError('dimensions')
    extra=tests()+[(R(1)/5,R(9)/5,0)]
    active=[pairs()[i] for i in ids]
    pts=[(R(i)/32+(R('1e-7') if i>=96 else 0),j) for i,j in nodes]
    if nodes[:2]!=[[88,0],[88,1]] or any(type(j)!=int or j<0 or
            not max(3,j)+R('1e-16')<t<127 for t,j in pts[2:]):
        raise ValueError('anchor domain')
    def col(t,j):
        return (column(rows,t,j)+[equation(t,j,s) for s in extra]+[fixed(B,j)(t)]
                +[term(t,j,l,r,0) for l,r in active])
    inv=M([col(t,j) for t,j in pts]).transpose().inv()
    norm=(-2*R.pi()*SHIFT).exp()
    rhs=[-z for z in vacuum(rows)+[constant(s) for s in extra]+[V]]
    rhs.extend(norm*budget(l,r)*R('.99995') for l,r in active)
    w=(inv*M([[v] for v in rhs])).entries()
    split=R(97)/8,3
    response=(inv*M([[v] for v in col(*split)])).entries()
    amount=min((a/(4*abs(b))).lower() for a,b in zip(w,response,strict=True) if not b.contains(0))
    w=[a-amount*b for a,b in zip(w,response,strict=True)]+[amount]
    pts.append(split)
    if not all(x>0 for x in w):
        raise ArithmeticError('anchor weights')
    bounds=[radial(m,f) for m,f in rows]
    for l,r,x in extra:
        d=l*r+x*x
        bounds.append(norm*(tail(l,r)+tail(r/d,l/d)/d.sqrt()))
    bounds.append(sum(radial(2*i,f) for i,f in enumerate(B)))
    bounds.extend(norm*tail(l,r) for l,r in active)
    change=(inv*M([[R(0,x.upper())] for x in bounds])).entries()+[R(0)]
    data=[(t,j,c) for (t,j),c in zip(pts,w,strict=True)]
    print('largest relative tail change',max(abs(c/a).upper() for c,a in zip(change,w)).str(8),flush=True)
    return data,ranges(data,change),extra,set(locked)


def ceilings(data,ratios):
    norm=(-2*R.pi()*SHIFT).exp()
    def upper(l,r):
        cost=sum(w*rho.upper()*term(t,j,l,r,0) for (t,j,w),rho in zip(data,ratios,strict=True))
        return cost*(R.pi()*(l+r)*R('1e-16')).exp()/norm+tail(l,r)
    dual={40:(170,2000),53:(175,2250)}
    slack=[]
    for i,(l,r) in enumerate(pairs()):
        if i in dual:
            key=dual[i]
            x,y,z=tests()[-1 if i==40 else 1]
            for a,b in [(l,r),(x,y)]:
                if z or tuple(int((1000*q).unique_fmpz()) for q in (a,b))!=key:
                    raise ArithmeticError('dual row')
            v=1-upper(1/l,1/r)/thermal(1/r,selfdual())
        else:
            v=1-upper(l,r)/budget(l,r)
        if not v>0:
            raise ArithmeticError('budget',i,v)
        slack.append(v)
    if len(slack)!=205:
        raise ValueError('ceiling count')
    print('minimum slack',min(slack).str(7),flush=True)
    l,r=R(13)/100,R(9)/5
    held=(constant((l,r,0))/norm+upper(l,r))/budget(l,r)
    print('held upper',held.str(8),flush=True)
    if not held<R('-.8'):
        raise ArithmeticError('unused equation')
    return min(slack),held


def packet_norm():
    """Upper bound on the E65 trace norm via its E65 block envelope."""
    p=2*R.pi()
    alpha=p*(2*SHIFT).sqrt()
    # For j>=4096 and m>=32, the consecutive ratios decrease.
    def spin(j):
        return (j+1)*(alpha*R(j).sqrt()-p*j/16).exp()
    def offset(m):
        return (m+1)**2*(2*alpha*(m+1)-p*7*m*m/16).exp()
    def majorant(term,start,end):
        ratio=term(end+1)/term(end)
        if not 0<ratio<1:
            raise ArithmeticError('block ratio')
        return sum(term(i) for i in range(start,end))+term(end)/(1-ratio)
    total=128*majorant(spin,23,4096)*majorant(offset,0,32)
    print('log packet bound',total.log().str(10))
    if not total.log()<LOG_LIMIT:
        raise ArithmeticError('packet norm')
    return total


def verify(rows):
    packet_norm()
    B,V=base()
    data,ratios,extra,locked=setup(rows,B,V)
    with ctx.workdps(100):
        result=ceilings(data,ratios)
    if not all(x>R('.9') for x in ratios):
        raise ArithmeticError('joint contraction domain')
    proof=contraction(rows,data,extra=extra,locked=locked,
                      polynomial=lambda j:fixed(B,j),initial_limit="2e-17")
    return result,proof


if __name__=="__main__":
    ctx.dps=700
    verify(low(25)+high())
