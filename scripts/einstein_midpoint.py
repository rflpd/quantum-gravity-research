"""E21. Sample a finite set of rational vacuum images at midpoint levels."""
from fractions import Fraction
from math import gcd,isqrt
from flint import arb as R,ctx
from einstein_inverse import require


def geometry(j,b,m):
    if (type(j)!=int or j<67200 or type(b)!=int or b not in (2,3)
            or type(m)!=int or m<0):
        raise ValueError('bad level')
    return Fraction(21*(2*m+1)**2,32*b*b*j),isqrt((8*j)//21)


def sums(q,j):
    """Kloosterman sums S(j,0), S(j,1), S(j,-1) via conjugate symmetry."""
    if q==1:
        return [R(1)]*3
    roots = [(2*R.pi()*i/q).cos() for i in range(q//2+1)]
    out = [R(0)]*3
    for m in range(1,q):
        if gcd(m,q)!=1:
            continue
        inv = pow(m,-1,q)
        for i,s in enumerate((0,1,-1)):
            k = (j*m+s*inv)%q
            out[i] += roots[min(k,q-k)]
    return out


def term(j,b,v,q):
    """Contribution to 2 h sqrt(v) G_j(v), before integer rounding."""
    a,p = R(21)/4,2*R.pi()
    h = (a/(2*j)).sqrt()/b
    x = R(v.numerator)/v.denominator
    def cosh(t):
        return ((p*(2*a*t).sqrt()/q).cosh(),(p*((2*a-4)*t).sqrt()/q).cosh())
    left,ln = cosh(j+x)
    right,rn = cosh(x)
    u,w,z = sums(q,j)
    return 4*h/(q*(j+x).sqrt())*(u*(left*right+ln*rn)-w*ln*right-z*left*rn)


def sample(j,b,m):
    v,cut = geometry(j,b,m)
    # Return an integer within one, including values near rounding ties.
    # Higher denominators need fewer digits. The radius test is mandatory.
    with ctx.workdps(60):
        x = R(v.numerator)/v.denominator
        size = int(float(21*((j+x).sqrt()+x.sqrt())/R(10).log()))+5
    for guard in (64,128,256):
        with ctx.workdps(size+guard):
            w = R(0)
            for q in range(1,cut+1):
                with ctx.workdps(size//q+guard):
                    piece = term(j,b,v,q)
                w += piece
            if w.rad()<R('0.25'):
                value = (w.mid()+R(1)/2).floor().unique_fmpz()
                if value is not None and value>0 and abs(w-value)<1:
                    return v,int(value)
    raise ArithmeticError('count unresolved')


def bounds():
    ctx.dps = 80
    a,p,D = R(21)/4,2*R.pi(),R(160)
    c = p*a/2
    alpha,beta = p*(2*a).sqrt(),p*(2*a-4).sqrt()
    require(alpha-beta>1 and (-(alpha-beta)*D*(a/2).sqrt()).exp()<R(1)/4,
            'first denominator')
    ratio = 4608*D**3*(-c*D).exp()
    require(ratio<R('0.5') and c*D>3,'positive midpoint')
    require(a/2-16/D**2>1 and 8*p>2*c,'finite-B strip')
    v,cut = geometry(68891,2,0)
    q = cut+1
    require(q==163 and 68891%q!=0 and all(q%k for k in range(2,isqrt(q)+1)),
            'first missing prime')
    for b in (2,3):
        inv_h2 = R(8)*68891*b*b/21
        require(p*inv_h2>4*c,'hot aliasing')
    return ratio


if __name__=='__main__':
    import hashlib
    print('correction fraction',bounds().str(10))
    for j,b in ((67200,2),(68891,3)):
        v,w = sample(j,b,0)
        print(j,b,'v',v,'count digits',len(str(w)),'sha256',
              hashlib.sha256(str(w).encode('ascii')).hexdigest(),flush=True)
