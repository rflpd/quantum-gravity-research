"""E84. Recover signed counts below a cutoff from the complementary trace."""
from math import isqrt
from flint import arb as R, acb as C, ctx


def samples(n):
    return R(n)/(1+n*n),R(1)/(1+n*n)


def kernel(n,j,t):
    x,y=samples(n)
    return y.sqrt()*(-2*R.pi()*t*y).exp()*(2*R.pi()*j*x).cos()


def census(known,cut,k,n,gap=0):
    """known(x,y) includes sqrt(y) and the vacuum, omits all unknown t<cut."""
    m=2*k+1
    if n<=0 or n%(m*m) or not 0<=gap<cut<=k+1:
        raise ValueError('need common modular step and complete spin coverage')
    def mean(b,s):
        x,y=samples(s)
        return (known(R(b)/m+x,y)+known(R(b)/m-x,y))/2
    delta=[mean(b,2*n)-mean(b,n) for b in range(m)]
    out={}
    for j in range(-k,k+1):
        value=sum(z*C(0,-2*R.pi()*j*b/m).exp() for b,z in enumerate(delta))/m
        if not value.imag.contains(0):
            raise ArithmeticError('imaginary defect',j)
        t=R(max(gap,abs(j))).union(R(cut))
        response=kernel(n,j,t)-kernel(2*n,j,t)
        if not response>0:
            raise ArithmeticError('count kernel',j)
        out[j]=value.real/response
    return out


def square_tail(x,y,cut=2):
    """Direct Gaussian sum over r=a+b,s=a-b, r=s mod 2, r²+s²≥4 cut."""
    last=int((R(11)/y.sqrt()).ceil().unique_fmpz())
    if last*last<4*cut:
        raise ValueError('increase truncation')
    decay=R.pi()*y/2
    z=C(-decay,R.pi()*x/2)
    factors=[C(1)]+[2*(z*i*i).exp() for i in range(1,last+1)]
    # Group s by parity and minimum allowed absolute value.
    cache={}
    total=C(0)
    for r,f in enumerate(factors):
        start=0 if r*r>=4*cut else 1+isqrt(4*cut-r*r-1)
        start+=(start-r)%2
        if start not in cache:
            cache[start]=sum(factors[start::2]).conjugate()
        total+=f*cache[start]
    d=last+1
    error=4*(-decay*d*d).exp()/(1-(-decay*(2*d+1)).exp())*(1+(2/y).sqrt())
    # The lattice tail is real by exchange of r and s.
    if not total.imag.contains(0):
        raise ArithmeticError('lattice symmetry')
    return y.sqrt()*(total.real+R(0,error.upper()))


def control(n=36):
    counts=census(square_tail,2,1,n)
    print('lattice counts',[(j,v.str(9)) for j,v in counts.items()])
    if {j:v.unique_fmpz() for j,v in counts.items()}!={-1:2,0:5,1:2}:
        raise ArithmeticError('lattice recovery')
    # By linearity, halving every positive-energy high multiplicity
    # divides each count interval by two. (a,b) and (-a,-b) pair.
    bad=counts[0]/2
    print('half tail, scalar',bad.str(9))
    if not 2<bad<3:
        raise ArithmeticError('integer obstruction')
    return counts


if __name__=='__main__':
    ctx.dps=70
    control()
