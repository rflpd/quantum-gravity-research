"""Apply the actual S projection to every E11 atom and solve on fixed support."""
from flint import arb as R,acb as C,arb_mat as M,ctx
import json
import sys
from einstein_correlated import SHORT,LONG,ROOT,limits,KERNEL
from einstein_shared_verify import system


def image(b,m,d,j,w):
    p = 2*R.pi()
    t = d-R(21)/4
    n = w*(p*d).exp()
    def integrand(x,analytic):
        s = b*b+x*x
        if not s.real>0:
            return C(R('nan'))
        return (n*(-p*t*b/s).exp()*(p*j*x/s).cos()*(p*m*x).cos()
                /s.sqrt(analytic=analytic))
    return 2*C.integral(integrand,0,R(1)/2,abs_tol=R('1e-37'),rel_tol=R('1e-51')).real


def check(ks,data=None):
    if data is None:
        data = json.loads((ROOT/f'shared-{len(ks)}.json').read_text())
    mat,rhs,pts = system(data,ks)
    size = len(pts)
    nf = 3*len(ks)
    # Invert the direct system on its RHS and all the Fourier unit vectors.
    rhs_all = M([[rhs[i,0]]+[int(i==122+h) for h in range(nf)] for i in range(size)])
    basis = mat.solve(rhs_all)
    ws = [basis[i,0] for i in range(size)]
    if not all(w>0 or w<0 for w in ws):
        raise ArithmeticError('direct system')
    ctx.dps = 95
    r = M([[basis[i,1+h]/ws[i] for h in range(nf)] for i in range(size)])
    diff = M(nf,1,[c-rhs[122+3*i+m,0] for i,k in enumerate(ks)
                   for m,c in enumerate(limits(k)[0])])
    images = []
    for k in ks:
        for m in range(3):
            images.append([image(R(k)/40,m,d,j,w) for (d,j),w in zip(pts,ws,strict=True)])
        print('integrated',k,flush=True)
    h = M(images)
    ident = M(size,size)
    for i in range(size):
        ident[i,i] = 1
    lhs = ident-r*h
    rhs2 = M(size,1,[1]*size)+r*diff
    # Exact system (I - RH) z = 1 + R (center - decimal target).
    # The new weights are w_i z_i. Validate regularity by an inverse defect.
    pre = lhs.mid().solve(ident,algorithm='approx').mid()
    defect = ident-pre*lhs
    norm = max(sum(x.abs_upper() for x in row).upper() for row in defect.tolist())
    if not norm<1:
        raise ArithmeticError(('inverse defect',norm.str(8)))
    z = (pre*rhs2).mid()
    error = max(v.abs_upper() for v in (pre*(rhs2-lhs*z)).entries())/(1-norm)
    z = M(size,1,[x+R(0,error.upper()) for x in z.entries()])
    if not all(x>0 or x<0 for x in z.entries()):
        raise ArithmeticError(('uncertain sign',error.str(8)))
    physical = [x*w for x,w in zip(z.entries(),ws,strict=True)]
    negative = [i for i,x in enumerate(physical) if x<0]
    out = dict(size=size,negative=len(negative),norm=norm.str(7),error=error.str(7),
               min_ratio=min(z.entries()).str(9),max_ratio=max(z.entries()).str(9))
    if negative:
        i = negative[0]
        out["negative_levels"] = [data["points"][idx] for idx in negative]
        out.update(first_negative=data['points'][i],weight=(ws[i]*z[i,0]).str(10))
    else:
        out['minimum_weight'] = min(x.lower() for x in physical).str(10)
        delta = (h*z).entries()
        ratios = []
        for i,k in enumerate(ks):
            _,e,f = limits(k)
            block = delta[3*i:3*i+3]
            ratios.extend(abs(x)/e for x in block)
            ratios.append(abs(sum(a*x for a,x in zip(KERNEL,block,strict=True)))/f)
        out['max_band_ratio'] = max(x.upper() for x in ratios).str(10)
    return out


if __name__=='__main__':
    for n in sys.argv[1:] or ['2','15']:
        if n=='exchange':
            print(check(LONG,json.loads((ROOT/'exchange.json').read_text())),flush=True)
        else:
            print(check({'2':SHORT,'15':LONG}[n]),flush=True)
