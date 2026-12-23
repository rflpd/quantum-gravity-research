"""E5. Solve the four new high-energy equations, then correct all dimensions."""
from pathlib import Path
import json
import sys
from flint import arb as R,arb_mat as M,ctx
from modular_integer_search import features,vacuum
from modular_integer_verify import parse

ROOT = Path(__file__).resolve().parents[1]/'data/derived/einstein'


def channels(d,j):
    u = (d-R(21)/4+j)/2
    v = u-j
    def term(l,r):
        return ((-2*R.pi()*(l*u+r*v)).exp()+(-2*R.pi()*(l*v+r*u)).exp())/2
    f,g = [],[]
    for l,r in ((R(1)/17,R(16)),(R(1)/17,R(8)),(R(1)/18,R(8)),(R(1)/8,R(1)/8)):
        a,b = term(l,r),term(1/l,1/r)/(l*r).sqrt()
        f.append(a-b)
        g.append(R.pi()*((1/l+1/r)*b-(l+r)*a))
    return f,g


def initial(tail=None):
    old,_ = parse(json.loads((ROOT/'paired.json').read_text()))
    # Shifted energy 336 for the diagonal. Bracket the other moments
    # in both spin J and distance v above the chiral threshold.
    extra = [(R(336)+R(21)/4,0)]
    for j,v in ((720,R(1)/200),(720,R(1)/16),(900,R(1)/16)):
        extra.append((R(21)/4+j+2*v,j))
    terms = [(R(0),0,1),(R(1),1,-2),(R(2),0,1)]
    def total(points):
        return [sum(row) for row in zip(*[[n*x for x in channels(d,j)[0]]
                    for d,j,n in points],strict=True)]
    rhs = M(4,1,total(terms+old))
    if tail is not None:
        rhs += M(4,1,tail).mid()
    mat = M([channels(d,j)[0] for d,j in extra]).transpose()
    counts = mat.solve(-rhs).entries()
    print('initial counts',[x.str(8) for x in counts],flush=True)
    pts = list(old)
    for (d,j),n in zip(extra,counts):
        unit = 2 if j else 1
        value = (n/unit+R(1)/2).floor().unique_fmpz()
        if value is None or value<=0:
            raise ArithmeticError('no positive rounded high counts')
        pts.append((d,j,unit*int(value)))
    vec = M(126,1,vacuum().entries()+total(terms))
    if tail is not None:
        vec += M(126,1,[0]*122+tail).mid()
    return pts,vec


def solve(path,tail=None):
    ctx.dps = 820
    pts,vac = initial(tail)
    centers = [d for d,j,n in pts]
    for k in range(10):
        rows,ders = [],[]
        for d,j,n in pts:
            f,g = features(d,j)
            a,b = channels(d,j)
            w = n*(-2*R.pi()*d).exp()
            rows.append([w*x for x in f]+[n*x for x in a])
            ders.append([w*x for x in g]+[n*x for x in b])
        f = M(126,1,[sum(row) for row in zip(*rows)])+vac
        jac = M(ders).transpose()
        step = jac.mid().solve(-f.mid(),algorithm='approx').entries()
        mx = max(abs(s) for s in step)
        print(k,'max update',mx.str(8),flush=True)
        pts = [((d+s).mid(),j,n) for (d,j,n),s in zip(pts,step,strict=True)]
        if not all(abs(d-c)<R('0.001') for c,(d,j,n) in zip(centers,pts)):
            raise ArithmeticError('large step')
        if mx<R('1e-500' if tail is None else '1e-210'):
            data = dict(radius='1e-350' if tail is None else '1e-160',points=[[d.str(480,radius=False),j,n] for d,j,n in pts])
            if tail is not None:
                data['extension'] = 'paired-ceil-64-v1'
            with path.open('x') as fp:
                json.dump(data,fp,indent=2)
                fp.write('\n')
            return
    raise ArithmeticError('step limit')


if __name__=='__main__':
    solve(Path(sys.argv[1]))
