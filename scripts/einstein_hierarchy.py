"""E51. Construct individual columns of the finite integer feasibility test."""
from math import isqrt
from flint import arb as R, ctx
from einstein_tail import mass


def sizes(n):
    """Cutoff in t, grid denominator, count cap, coefficient denominator."""
    if type(n) is not int or n<1:
        raise ValueError('order')
    k = 70+2*n
    s = 1+isqrt(k-1)
    cap = 1 << (44*s)
    return k,1 << (3*n+58),cap,cap << (n+3)


def budgets(n):
    k,grid,cap,den = sizes(n)
    p,a = 2*R.pi(),R(21)/4
    b = R(2)/(1+isqrt(k-1))
    count = mass(b)*(p*b*k).exp()
    # Relative to 2^(-n), using radius 1/3 in both Cayley variables.
    factor = R(3)/2*6**n*(-p*a).exp()
    tail = factor*mass(R(1)/4)*(-p*k/4).exp()
    motion = factor*mass(R(1)/2)*2*p/grid
    rounding = R(cap+4)*2**n/den
    if not (count<cap and tail<0.25 and motion<0.25 and rounding<0.25):
        raise ArithmeticError('budget')
    return tail,motion,rounding


def chiral(x,n):
    """Laguerre polynomials of parameter -1/2 by three-term recurrence."""
    v = [R(1),R(1)/2-x]
    for j in range(1,n):
        v.append(((2*j+R(1)/2-x)*v[j]-(j-R(1)/2)*v[j-1])/(j+1))
    return v


def jets(t,j,n):
    """Unrounded per-copy rows. Also used on the four vacuum inputs."""
    p = 2*R.pi()
    scale = (-p*(t+R(21)/4)).exp()
    l,r = chiral(p*(t+j),n),chiral(p*(t-j),n)
    return [scale*l[i]*r[d-i] for d in range(1,n+1,2) for i in range(d+1)]


def rounded(n,atoms):
    """Round a short signed sum such as the vacuum, term by term."""
    den = sizes(n)[3]
    bits = den.bit_length()+64
    while True:
        with ctx.workprec(bits):
            out = [0]*sum(d+1 for d in range(1,n+1,2))
            for t,j,sign in atoms:
                for i,x in enumerate(jets(R(t),j,n)):
                    y = x*den
                    k = (y.mid()+R(1)/2).mid().floor().unique_fmpz()
                    if k is None or not abs(y-R(k))<1:
                        break
                    out[i] += sign*int(k)
                else:
                    continue
                break
            else:
                return out
        bits *= 2


def column(n,index,j):
    """Index in units of the dyadic t mesh. Return integer coefficients."""
    k,grid,_,_ = sizes(n)
    if type(j) is not int or type(index) is not int or not (
            max(11*grid//4,abs(j)*grid)<=index<=k*grid):
        raise ValueError('column outside shifted support')
    with ctx.workprec(index.bit_length()+10):
        t = R(index)/grid
    return rounded(n,[(t,j,1)])


def vacuum(n):
    with ctx.workprec(64):
        return rounded(n,[(R(u+v)-R(21)/4,u-v,(-1)**(u+v))
                          for u in (0,1) for v in (0,1)])


if __name__=='__main__':
    ctx.dps = 100
    for n in (1,23,199):
        print(n,'cut, grid bits, count bits',sizes(n)[0],
              *(z.bit_length()-1 for z in sizes(n)[1:3]),
              'scaled errors',*(x.str(6) for x in budgets(n)))
