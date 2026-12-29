"""Verify the finite tests, including two choices of real angle representatives."""
import json
from flint import arb as R, ctx
from einstein_rectangle80 import SQUARE, heat, trace, vacuum
from einstein_thermal_transport import DEN, Q, read, require


def fitted_tests(rows):
    require(heat(rows) < R('.284'), 'heat caps')
    H = trace(vacuum()+rows)

    def image(x,y):
        d = x*x+y*y
        return H(-x/d,y/d)/d.sqrt()

    def defect(x,y):
        return abs(H(x,y)-image(x,y))

    roots = [(R(2*i+1)/160).cos_pi() for i in range(80)]
    peak = max(defect(x/10,1+y/20).upper() for x in roots[:40] for y in roots)/2**44
    require(peak*DEN < 2**26, 'grid')
    print('80 grid', peak.str(12))

    for k in (43,50,49):
        y = R(k)/100
        total = H(R(0),y)
        errs = [defect(R(i)/Q,y)/total for i in range(Q)]
        # Evenness covers the negative representatives by reflection only.
        centered = max(v.upper() for v in errs[:49])
        print('height',k,'scalar',errs[0].str(10),'centered peak',centered.str(10),
              'unshifted last',errs[-1].str(10))
        if k in (43,50):
            require(errs[0] < R('2e-48'), 'scalar fit')
        if k == 50:
            require(centered < R('2e-48') and errs[-1] > 450000, 'angular fit')
        if k == 49:
            require(R('.0229') < errs[48] <= centered < R('.023'), 'neighbor')
    y = R(46)/100
    probe = defect(R(31)/1000,y)/H(R(0),y)
    require(R('.0321') < probe < R('.0322'), 'independent point')
    print('independent point',probe.str(12))

    v = json.loads(SQUARE.read_text())
    require(len(v)==29 and all(type(a) is int for a in v), 'polynomial')
    c = [0]*57
    for i,a in enumerate(v):
        for j,b in enumerate(v):
            c[i+j] += a*b
    direct = R(0)
    for t,j,w in rows:
        if j%Q in (5,Q-5):
            z = (-2*R.pi()*t/100).exp()
            direct += w*z**29*sum(a*z**i for i,a in enumerate(v))**2/2
    require(direct > 0, 'charge')
    centered, unshifted = R(0), R(0)
    for i in range(Q):
        x = R(i)/Q
        value = (10*x).cos_pi()/Q*sum(b*image(x,R(k+29)/100) for k,b in enumerate(c))
        unshifted += value
        if i <= 48:
            centered += value*(1 if i in (0,48) else 2)
    ratios = [(direct-r)/direct for r in (centered,unshifted)]
    print('square, centered and unshifted',*(r.str(12) for r in ratios))
    require(abs(ratios[0]) < R('2e-48') and ratios[1] < -7*10**8, 'representatives')


if __name__ == '__main__':
    with ctx.workdps(130):
        fitted_tests(read())
