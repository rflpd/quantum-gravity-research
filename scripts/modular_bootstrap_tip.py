"""Recover the large-c slope from the Dirichlet data on variable slits.

The numerical root search uses neither the special slit length nor the
closed form of the derivative. See the accompanying derivation.
"""
import json
from pathlib import Path
import mpmath as mp
from flint import acb, arb, ctx

ROOT = Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap'


def defect(s):
    u = arb.pi()*s
    d = 4/u.cosh()**2

    def integrand(y,analytic):
        return 1/((1+y)**2-d*y).sqrt(analytic=analytic)

    val = acb.integral(integrand,0,1)
    if not val.is_finite() or not val.imag.contains(0):
        raise ArithmeticError('uncertain integral')
    return u-val.real


def gamma(s):
    return 4/(3*arb.pi())*(2*arb.pi()*(arb.pi()*s).tanh()).sqrt()*defect(s)


def solve(dps):
    ctx.dps=dps
    lo,hi = arb(1)/8,arb(1)
    if not (defect(lo)<0 and defect(hi)>0):
        raise ArithmeticError('no bracket')
    for _ in range(110):
        mid = (lo+hi)/2
        f = defect(mid)
        if f<0:
            lo = mid
        elif f>0:
            hi = mid
        else:
            raise ArithmeticError('unresolved sign')
    if not (defect(lo)<0 and defect(hi)>0):
        raise ArithmeticError('invalid final bracket')
    s = lo.union(hi)
    slope = 1/(arb(1)/12+s*s/3)
    return s,slope


def saddle(s):
    # Independent real quadrature of the original Poisson integral at b=0.
    with mp.workdps(45):
        x = mp.mpf(s.mid().str(42,radius=False))
        a = mp.sinh(mp.pi*x)
        def f(v):
            return mp.acosh(mp.cosh(mp.pi*x)/mp.sqrt(1-v*v))/(a*a+v*v)
        return -4*a*mp.quad(f,[0,mp.mpf('0.5'),1])/(3*mp.pi)


def run():
    results = []
    for dps in (60,100):
        s,slope=solve(dps)
        if results and not (s.overlaps(prior_s) and slope.overlaps(prior_slope)):
            raise ArithmeticError('precision disagreement')
        prior_s,prior_slope=s,slope
        results.append(dict(dps=dps,slit=s.str(36),Lambda=slope.str(36)))
    # Only now compare to published formula and section 6.6 examples.
    if not (s.contains(arb(1).asinh()/arb.pi()) and slope>arb('9.12663')
            and slope<arb('9.12664')):
        raise ArithmeticError('central comparison')
    tips = {}
    for arg,expected in [('0.24','-0.16'),('0.275','-0.02'),('0.285','0.02'),('0.32','0.16')]:
        value=gamma(arb(arg))
        tips[arg]=value.str(16)
        if not abs(value-arb(expected))<arb('0.005'):
            raise ArithmeticError(('tip coefficient',arg,tips[arg]))
    u0 = saddle(s)
    if abs(float(u0)+0.3887)>0.00005:
        raise ArithmeticError(('saddle',u0))
    report=dict(root_runs=results,tip_coefficients=tips,numerical_saddle=mp.nstr(u0,20))
    print(report)
    (ROOT/'slit-tip.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    run()
