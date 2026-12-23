"""Enclose the c=64 thermal P=40 root and test mixed crossing witnesses."""
from math import comb, factorial
import json
from flint import arb, arb_mat, arb_poly, ctx
from modular_bootstrap_fast import ROOT

P = 40
N = P//2


def basis(alpha, maximum):
    powers = [(-4*arb.pi())**k/factorial(k) for k in range(maximum+1)]
    return [arb_poly([comb(m+alpha,m-k)*powers[k] for k in range(m+1)])
            for m in range(1,maximum+1,2)]


def vacuum(poly, angular=False):
    a = arb(63)/12
    q = (-2*arb.pi()).exp()
    value = arb(0)
    for l in (0,1):
        for r in (0,1):
            t, j = l+r-a, l-r
            value += (-q)**(l+r)*poly(t)*(2*j*j-t*t if angular else 1)
    return value


def enclose(row, thermal):
    if row['P']!=P:
        raise ValueError('order')
    v = [vacuum(b) for b in thermal]
    deriv = [b.derivative() for b in thermal]

    def jac(x):
        ts,ws = x[:N],x[N:]
        return arb_mat([[w*d(t) for t,w in zip(ts,ws,strict=True)] + [b(t) for t in ts]
                        for d,b in zip(deriv,thermal,strict=True)])

    def f(x):
        return arb_mat([[vi+sum(w*b(t) for t,w in zip(x[:N],x[N:],strict=True))]
                        for vi,b in zip(v,thermal,strict=True)])

    x = [arb(z).mid() for z in row['levels_t']+row['weights']]
    for _ in range(4):
        delta = jac(x).solve(f(x))
        x = [(v-delta[i,0]).mid() for i,v in enumerate(x)]
    box = [v*arb('1 +/- 1e-220') for v in x]
    if not all(v>0 for v in box) or not all(u<v for u,v in zip(box[:N-1],box[1:N])):
        raise ArithmeticError('invalid primal')
    # Interval Newton with all Jacobian entries evaluated over the full box.
    correction = jac(box).solve(f(x))
    if not all(b.contains_interior(v-correction[i,0]) for i,(v,b) in enumerate(zip(x,box))):
        raise ArithmeticError('Newton inclusion failed')
    return box[:N],box[N:]


def angular_separator(ts,ws):
    tests = basis(4,P-3)
    coeff = arb_mat([[b(t) for b in tests] for t in ts[:-1]]).solve(
        arb_mat([[int(i==13)] for i in range(N-1)]))
    pol = sum((coeff[i,0]*b for i,b in enumerate(tests)),arb_poly([0]))
    a = arb(63)/12
    margin = vacuum(pol,True)
    losses = []
    for i,(t,w) in enumerate(zip(ts,ws)):
        factor = pol(t) if i in (13,N-1) else arb(0)
        if i in (13,N-1) and not (factor>0 or factor<0):
            raise ArithmeticError('unclear endpoint')
        worst = min(-t*t*factor,(2*(t+a)**2-t*t)*factor)
        losses.append(-worst)
        margin += w*worst
    if not margin>0:
        raise ArithmeticError(('separation',margin.str(10)))
    return pol,losses,margin


def construct(ts,ws,thermal,losses,margin):
    # The first thermal polynomial has weighted derivative one at t_1.
    # The second lifts the worse spin endpoint at each node.
    deriv = [b.derivative() for b in thermal]
    system = arb_mat([[b(t) for b in tests] for tests in (thermal,deriv) for t in ts])
    rhs = [[0,loss/margin+1/(2*N*w)] for loss,w in zip(losses,ws)]
    rhs.extend([[1/ws[0] if i==0 else 0,0] for i in range(N)])
    coeff = system.solve(arb_mat(rhs))
    base,adjust = [sum((coeff[i,j]*b for i,b in enumerate(thermal)),arb_poly([0]))
                   for j in range(2)]
    quotient = base
    for t in ts+ts[1:]:
        quotient, rem = divmod(quotient,arb_poly([-t,1]))
        if not rem[0].contains(0):
            raise ArithmeticError('root check')
    shifted = quotient(arb_poly([ts[0],1]))
    if shifted.degree()!=P or not all(v>0 for v in shifted.coeffs()):
        raise ArithmeticError('thermal sign')
    return base,adjust


def positive(poly,start,ts):
    # Cover [start, infinity) with transformed intervals.
    end = (ts[-1]+1).mid()
    tail = poly(arb_poly([end,1]))
    if tail.degree()!=2*P-1 or not all(v>0 for v in tail.coeffs()):
        raise ArithmeticError('tail sign')
    breaks = [start]+[t.mid() for t in ts[1:]]+[end]
    todo = [(a,b,0) for a,b in zip(breaks,breaks[1:])]
    visited = 0
    while todo:
        a,b,depth = todo.pop()
        if not b>a:
            raise ArithmeticError('interval order')
        # (1+u)^degree p(a+(b-a)/(1+u)), 0 <= u < infinity
        local = poly(arb_poly([a,b-a]))
        transformed = arb_poly(list(reversed(local.coeffs())))(arb_poly([1,1]))
        if local.degree()!=2*P-1:
            raise ArithmeticError('degree')
        if all(v>0 for v in transformed.coeffs()):
            visited+=1
            continue
        mid = ((a+b)/2).mid()
        if poly(mid)<0 or depth>=100:
            raise ArithmeticError(('positivity',depth,mid.str(20),poly(mid).str(8)))
        todo.extend([(a,mid,depth+1),(mid,b,depth+1)])
    return visited


def check_mixed(ts,ws,thermal,ang,losses,margin,eps):
    a = arb(63)/12
    base,adjust = construct(ts,ws,thermal,losses,margin)
    target = ((ts[0]+a-eps/(4*N))*10**45).floor().unique_fmpz()
    if target is None:
        raise ArithmeticError('threshold')
    start = arb(target)/10**45-a
    if not start<ts[0]:
        raise ArithmeticError('no strict advantage')
    plain = base+eps*adjust
    angular = ang*(eps/margin)
    vac = vacuum(plain)+vacuum(angular,True)
    if not vac>0:
        raise ArithmeticError(('vacuum',vac.str(10)))
    t = arb_poly([0,1])
    counts = [positive(plain+h*angular,start,ts) for h in (-t*t,2*(t+a)**2-t*t)]
    return dict(mixed_upper_numerator=str(target),denominator=str(10**45),
                improvement=(ts[0]-start).str(15),vacuum=vac.str(15),pieces=counts)


def main():
    ctx.dps=650
    row = json.loads((ROOT/'high-p100.json').read_text())['selected'][1]['high']
    thermal = basis(0,2*P-1)
    ts,ws = enclose(row,thermal)
    print('Thermal gap', (ts[0]+arb(63)/12).str(65),'weight',ws[0].str(8))
    ang,losses,margin = angular_separator(ts,ws)
    print('Separation',margin.str(25))
    result = check_mixed(ts,ws,thermal,ang,losses,margin,arb('1e-14'))
    report = dict(c=64,P=P,digits=ctx.dps,epsilon='1e-14',
                  thermal_gap=(ts[0]+arb(63)/12).str(65),
                  separation=margin.str(25),**result)
    print(result)
    (ROOT/'mixed-p40.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
