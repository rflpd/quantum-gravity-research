"""Infinity- and axis-compatible field coordinates, evaluated without expansion.

H1=-cx/p+x^2 A; H2=-c/2+x B; H3=c(1-x/p)+x^2 C;
H4=H3+x^2(1-u^2)E. Horizon constraints remain to be imposed.
"""
import mpmath as mp
from sgb_spectral_precision_audit import polynomial_jets


def layout(n,lmax):
    if n<2 or lmax<2 or lmax%2:
        raise ValueError('Require n>=2 and positive even lmax>=2')
    m = lmax//2+1
    return ((n-1,m),(n,m),(n-1,m),(n-1,m-1))


def size(n,lmax):
    return 1+sum(r*c for r,c in layout(n,lmax))


def partials(parameters,n,lmax,x,u,p):
    """Return four [value,x,u,xx,xu,uu] arrays with exact input precision."""
    if len(parameters)!=size(n,lmax):
        raise ValueError('Wrong parameter count')
    radial = polynomial_jets(2*x-1,n-1,'chebyshev')
    angular = polynomial_jets(u,lmax,'legendre')
    orders = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    offset,blocks = 1,[]
    for nr,na in layout(n,lmax):
        blocks.append([mp.fsum(mp.mpf(parameters[offset+i*na+j])*2**dx*radial[i][dx]*angular[2*j][du]
                               for i in range(nr) for j in range(na)) for dx,du in orders])
        offset += nr*na
    def times_x(v,power):
        f = x**power
        d = power*x**(power-1)
        dd = mp.mpf(0) if power==1 else mp.mpf(2)
        return [f*v[0],d*v[0]+f*v[1],f*v[2],dd*v[0]+2*d*v[1]+f*v[3],d*v[2]+f*v[4],f*v[5]]
    A,B,C,E = [times_x(v,k) for v,k in zip(blocks,(2,1,2,2))]
    c = mp.mpf(parameters[0])
    A[0] -= c*x/p
    A[1] -= c/p
    B[0] -= c/2
    C[0] += c*(1-x/p)
    C[1] -= c/p
    w = 1-u*u
    axis = [w*E[0],w*E[1],w*E[2]-2*u*E[0],w*E[3],w*E[4]-2*u*E[1],w*E[5]-4*u*E[2]-2*E[0]]
    return [A,B,C,[v+z for v,z in zip(C,axis)]]


def jets(parameters,n,lmax,x,u,p):
    out = []
    for v,dx,du,dxx,dxu,duu in partials(parameters,n,lmax,x,u,p):
        out.extend((v,-x*x/p*dx,du,(x**4*dxx+2*x**3*dx)/p**2,-x*x/p*dxu,duu))
    return out
