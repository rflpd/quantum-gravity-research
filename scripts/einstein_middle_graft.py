"""E85. Allow any replacement at both ends of the E82–83 examples."""
from flint import arb as R,ctx
from einstein_graft import SHIFT,base,high,low,setup
from einstein_middle import points,recover,weights


def middle(rows):
    data,ratios,_,_=setup(rows,*base())
    mass=[]
    p=2*R.pi()
    for (t,j,w),rho in zip(data,ratios,strict=True):
        u=t+R(0,R('1e-16'))
        if u<3 or u>=120:
            continue
        if not 3<=u<120:
            raise ArithmeticError('ambiguous cutoff')
        # rho*w is the rounded weight at the original, unshifted t.
        mass.append((u,j,rho*w*(p*(SHIFT+t)).exp()))
    print('retained',len(mass),flush=True)
    def trace(x,y):
        vac=(p*SHIFT*y).exp()*(1+(-2*p*y).exp()-2*(-p*y).exp()*(p*x).cos())
        return y.sqrt()*(vac+sum(n*(-p*u*y).exp()*(p*x*j).cos() for u,j,n in mass))
    with ctx.workdps(160):
        return [(trace(u,v)-trace(x,y),R(0)) for x,y,u,v in points()]


if __name__=='__main__':
    ctx.dps=700
    values=middle(low(25)+high())
    out=recover(weights(),values)
    print('implied counts',[(j,v.str(12)) for j,v in out.items()])
    if not out[0]<-R('6.4e44'):
        raise ArithmeticError('middle exclusion')
