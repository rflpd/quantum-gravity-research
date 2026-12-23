"""E8. Certified envelopes for diagonal crossing and a discrete infinite extension."""
from pathlib import Path
from flint import arb as R,ctx
from einstein_tail import mass

ROOT = Path(__file__).resolve().parents[1]/'data/derived/einstein'
FIRST = 948
STOP = 6400  # first omitted spin
CHANNELS = ((17,16),(17,8),(18,8),(8,None))


def diagonal_bound():
    # For any full spectrum. E2 rows after weighting by exp(-2 pi Delta).
    b = R(1)/14
    p = 2*R.pi()
    t = R(FIRST)
    m = mass(b)
    # Bound all Laguerre polynomials by 2^163 (1+4pi t)^159,
    # times at most 3 t^2. For ST, z<=2p*t. Use b'=3/4 for all rows.
    if not p*(R(3)/4-b)>161/t:
        raise ArithmeticError('maximum is not controlled')
    poly = R(2)**163*(1+2*p*t)**159*3*t*t
    return m*(-p*(R(3)/4-b)*t).exp()*poly


def pair(j):
    # n in [real value,real value+1]. No rounding floating-point counts.
    if type(j) is not int or j<FIRST:
        raise ValueError('spin')
    v = 1/R(j).sqrt()
    D = (R(8)*j/21).sqrt()
    n = (R.pi()*21*D/2).exp()/(64*D)+R('0.5','0.5')
    return v,n


def beyond(cut):
    # sqrt(j) below tangent at cut. Bounds one orientation at min temperature.
    rate = 2*R.pi()*(R(21)/2).sqrt()
    growth = rate*R(cut).sqrt()
    slope = growth/(2*cut)-2*R.pi()*55555/1000000
    if not slope<0:
        raise ValueError('summation cutoff too early')
    return (growth-2*R.pi()*cut*55555/1000000).exp()/(1-slope.exp())


def temps():
    return [(1/R(i),R(k) if k else 1/R(i)) for i,k in CHANNELS]


def low_error():
    # For the constructed series use a direct count bound without assuming S.
    # n_j <= exp(2pi sqrt(2aj)) <= exp(j) for j>=948.
    p = 2*R.pi()
    if not p*(R(21)/2).sqrt()<R(FIRST).sqrt():
        raise ArithmeticError('count growth')
    # t=j+2v<j+1. Pair, use polynomial domination for all low rows.
    j = R(FIRST)
    poly = R(2)**163*(1+2*p*(j+1))**159*3*(j+1)**2
    slope = 1-p*3/4+161/j
    if not slope<0:
        raise ArithmeticError('tail')
    return 2*poly*((1-p*3/4)*j).exp()/(1-slope.exp())


def sums(pairs,cut=STOP):
    """P(l,r) of the added tail only, signed spins included."""
    p = 2*R.pi()
    if not FIRST<cut<=10000:
        raise ValueError('cut')
    # Use 0.055555, strictly below 1/18, to include endpoint inputs.
    if any(not (l>R(55555)/1000000 and r>R(55555)/1000000) for l,r in pairs):
        raise ValueError('temperatures')
    factors = [((-p*l).exp(),(-p*r).exp(),-p*(l+r)) for l,r in pairs]
    power = [(x**FIRST,y**FIRST) for x,y,_ in factors]
    totals = [R(0)]*len(pairs)
    for j in range(FIRST,cut):
        v,n = pair(j)
        for i,(x,y,k) in enumerate(factors):
            a,b = power[i]
            totals[i] += n*(a+b)*(k*v).exp()
            power[i] = a*x,b*y
    eps = 2*beyond(cut)
    return [x+R(0,eps.upper()) for x in totals]


def added(cut=STOP):
    pairs = temps()
    vals = sums(pairs+[(1/l,1/r) for l,r in pairs],cut)
    return [vals[i]-vals[i+4]/(l*r).sqrt() for i,(l,r) in enumerate(pairs)]


if __name__=='__main__':
    ctx.dps = 400
    print('universal low',diagonal_bound().str(10),'constructed low',low_error().str(10))
    print('remainder per orientation',beyond(STOP).str(10))
    print('four added rows',[v.str(12) for v in added()])
