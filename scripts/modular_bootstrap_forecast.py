"""Fixed short-tail forecast and comparisons. Run before generating the holdout."""
from pathlib import Path
import json
import sys
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap'
SOURCE = ROOT/'tail-320.json'
FUTURE = ROOT/'holdout-320.json'
FIRST = ROOT/'forecast-p200.json'


def fit(rows, end, fixed=None, spacing=10):
    x = [mp.mpf(p)/64 for p in range(end-5*spacing,end+1,spacing)]
    y = [mp.mpf(rows[p]) for p in range(end-5*spacing,end+1,spacing)]

    def model(k,s):
        z = [mp.exp(-k*t**s) for t in x]
        zm,ym = sum(z)/6,sum(y)/6
        a = sum((t-zm)*(v-ym) for t,v in zip(z,y))/sum((t-zm)**2 for t in z)
        d = ym-a*zm
        r = [v-d-a*t for v,t in zip(y,z)]
        g = [t*u**s*e for t,u,e in zip(z,x,r)]
        return d,a,sum(g),sum(t*mp.log(u) for t,u in zip(g,x))

    k0 = mp.log((y[0]-y[1])/(y[-2]-y[-1]))
    def init(s):
        return k0/(x[-2]**s-x[0]**s)
    if fixed is None and spacing>10:
        # Solve the same least squares equations in two scalar steps.
        # Normalize by the first exponential to avoid a spurious small
        # gradient as k tends to infinity on a long tail.
        def opt(s):
            def g(k):
                return model(k,s)[2]*mp.exp(k*x[0]**s)
            return mp.findroot(g,(init(s)*mp.mpf('0.6'),init(s)*mp.mpf('1.5')),
                               solver='anderson',maxsteps=70)
        def g2(s):
            k=opt(s)
            return model(k,s)[3]*mp.exp(k*x[0]**s)
        s=mp.findroot(g2,(mp.mpf('0.45'),mp.mpf('0.75')),solver='anderson',maxsteps=70)
        k=opt(s)
    elif fixed is None:
        s0 = mp.mpf('0.57')
        k,s = mp.findroot(lambda k,s: model(k,s)[2:],(init(s0),s0),maxsteps=80)
    else:
        s=mp.mpf(fixed)
        k=mp.findroot(lambda k: model(k,s)[2],(mp.mpf('0.01'),mp.mpf('30')),solver='bisect',maxsteps=240)
    d,a,_,_=model(k,s)
    if not (0<s<2 and 0<k<30 and a>0 and d<min(y)):
        raise ArithmeticError(('unphysical fit',end,k,s))
    def pred(p):
        return d+a*mp.exp(-k*(mp.mpf(p)/64)**s)
    result = dict(D=d,k=k,s=s,A=a)
    if spacing==10:
        result.update(at220=pred(220),at240=pred(240))
    result['rms'] = mp.sqrt(sum((v-pred(64*t))**2 for t,v in zip(x,y))/6)
    return {key:mp.nstr(val,28) for key,val in result.items()}


def estimates(rows,end):
    return {str(s):fit(rows,end,s) for s in (None,'0.5','1')}


def main():
    mp.mp.dps=60
    rows = {r['P']:r['gap'] for r in json.loads(SOURCE.read_text())['history']}
    if max(rows)!=200:
        raise ValueError('wrong starting data')
    first=estimates(rows,200)
    if not FIRST.exists():
        if FUTURE.exists():
            raise ValueError('preserve the original forecast')
        FIRST.write_text(json.dumps(first,indent=2)+'\n')
    if first!=json.loads(FIRST.read_text()):
        raise ArithmeticError('changed forecast')
    print(first)
    if '--score' in sys.argv:
        actual = json.loads(FUTURE.read_text())
        rows.update({r['P']:r['gap'] for r in actual['history']})
        fits = {str(end):estimates(rows,end) for end in (200,220,240)}
        errors = {str(p):abs(mp.mpf(first['None'][f'at{p}'])-mp.mpf(rows[p])) for p in (220,240)}
        final=mp.mpf(fits['240']['None']['D'])
        errors['published']=abs(final-mp.mpf('8.086588'))
        errors['drift']=abs(final-mp.mpf(fits['220']['None']['D']))
        report=dict(fits=fits,errors={k:mp.nstr(v,15) for k,v in errors.items()},
                    passed=bool(max(errors.values())<=mp.mpf('5e-7')))
        print(report['errors'], report['passed'])
        (ROOT/'forecast-score.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':
    main()
