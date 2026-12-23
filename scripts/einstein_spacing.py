"""E18. Uniform local estimates for the even angular lift of a spin row."""
from flint import arb as R,ctx
from einstein_inverse import require,certified


def check():
    certified()   # E17 supplies the moment and density bounds.
    pi = R.pi()
    D = R(160)
    # Worst endpoint, n=floor(D/10), h=pi/n. Normalized convolution
    # of an arc has at most 6n+1 bounded complex Fourier coefficients.
    rate = 3-R('0.3')*R(7).log()
    cost = 3*D**6*(-rate*D).exp()
    require(rate*D>6 and cost<1,'moment amplification')
    require((1+6*D/10)<D,'coefficient count')
    minimum = (2/pi)**6
    require(240/minimum<4096 and (R(400)/3+1)/minimum<4096,'local mass')
    require(1/(5*minimum)<4,'kernel tail')
    error = 2*2*2*4096*3*(1+16*R(3)/2)+1
    require(error<3000000,'two endpoints two measures')
    return dict(cost=cost,minimum=minimum,bound=error)


def fejer_coeff(n):
    """Exact power coefficients of n² K_n(y), using cos(theta)=2y-1."""
    if type(n)!=int or n<1:
        raise ValueError('size')
    out = [n]+[0]*(n-1)
    prev,cur = [1],[-1,2]
    for k in range(1,n):
        for i,v in enumerate(cur):
            out[i] += 2*(n-k)*v
        nxt = [0]*(len(cur)+1)
        for i,v in enumerate(cur):
            nxt[i] -= 2*v
            nxt[i+1] += 4*v
        for i,v in enumerate(prev):
            nxt[i] -= v
        prev,cur = cur,nxt
    return out


if __name__=='__main__':
    print(check())
