"""Propose symmetric integer spectra for the shared Fourier bands."""
import json
import sys
from pathlib import Path
from flint import arb as R,arb_mat as M,ctx
from modular_integer_search import features,vacuum
from einstein_correlated import ROOT,low,limits


def solve(source,out):
    ctx.dps = 1580
    data = json.loads(Path(source).read_text())
    ks = data['ks']
    decimal = [c.mid().str(43,radius=False) for k in ks for c in limits(k)[0]]
    p = 2*R.pi()
    size = 122+len(decimal)
    rhs = M(size,1,[-x for x in vacuum().entries()]+[R(x) for x in decimal])
    # Allow motion toward both sides, even for initial boundary atoms.
    start = [(R(i)/12+(R('1e-10') if i in (96,63+12*j) else 0),j)
             for i,j in data['points']]
    mat = M([features(d,j)[0]+low(d,j,ks) for d,j in start]).transpose()
    pts = []
    for (d,j),w in zip(start,mat.solve(rhs).entries(),strict=True):
        unit = 2 if j else 1
        k = (w*(p*d).exp()/unit+R(1)/2).floor().unique_fmpz()
        if k is None or k<1:
            raise ArithmeticError('bad rounding')
        pts.append((d,j,int(k)*unit))
    ctx.dps = 860
    for it in range(12):
        vals,ders = [],[]
        for d,j,n in pts:
            f,g = features(d,j)
            h = low(d,j,ks)
            w = n*(-p*d).exp()
            vals.append([w*x for x in f+h])
            ders.append([w*x for x in g]+[-p*ks[i//3]/40*w*x for i,x in enumerate(h)])
        res = rhs-M(size,1,[sum(row) for row in zip(*vals,strict=True)])
        step = M(ders).transpose().mid().solve(res.mid(),algorithm='approx').entries()
        mx = max(abs(x) for x in step)
        print(it,'max correction',mx.str(8),flush=True)
        pts = [((d+x).mid(),j,n) for (d,j,n),x in zip(pts,step,strict=True)]
        if not all(abs(d-c)<R('1e-4') and d>8 and d-j>R(21)/4
                   for (d,j,n),(c,_) in zip(pts,start,strict=True)):
            raise ArithmeticError('step outside domain')
        if mx<R('1e-380'):
            packet = dict(ks=ks,targets=decimal,radius='1e-300',points=[
                [d.str(435,radius=False),j,n] for d,j,n in pts])
            with Path(out).open('x') as fp:
                json.dump(packet,fp,indent=2)
                fp.write('\n')
            return
    raise ArithmeticError('iteration cap')


if __name__=='__main__':
    solve(ROOT/f'shared-{int(sys.argv[1])}.json',sys.argv[2])
