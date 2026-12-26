"""E49 interval certificate. Infinite towers plus an arbitrary bounded exterior."""
from math import comb
import json
from flint import arb as R, arb_poly as P, arb_mat as M, ctx
from einstein_first_check import ROOT, domain, polynomials, values
from einstein_angular_check import MODES
from modular_integer_verify import norm
from einstein_tail import mass

SIZE = 228


def channels():
    # Include each representative and its S image, with the sqrt(height) factor.
    for k in (25,30):
        for i in range(21):
            if (k,i)==(30,0):
                continue
            x,b = R(i)/40,R(k)/40
            s = x*x+b*b
            yield ((x,b,1),(-x/s,b/s,-1))


def geometric(q,n):
    """Sum of j^k q^|j| for j>=0, doubling the strictly positive j terms."""
    if not abs(q)<1:
        raise ValueError('geometric series')
    m = [1/(1-q)]
    for k in range(1,n+1):
        m.append(q/(1-q)*sum(comb(k,i)*v for i,v in enumerate(m)))
    return [2*m[0]-1]+[2*v for v in m[1:]]


def angle_sum(x,y):
    p = 2*R.pi()
    q = (-p*y).exp()
    return (1-q*q)/(1-2*q*(p*x).cos()+q*q)


def tower(basis):
    p,a = 2*R.pi(),R(21)/4
    moments = geometric((-p).exp(),199)
    y = R(3).sqrt()/2
    m0,m1,m2 = geometric(-(-p*y).exp(),2)
    j = P([0,1])
    out = [R(0)]*SIZE
    for k in range(10,14):
        c = R(k)-a
        t = j+c
        row = []
        for m,block in basis.items():
            h = sum((-1)**u*comb(m,2*u)*j**(m-2*u)*(2*c*j+c*c)**u
                    for u in range(m//2+1))
            for f in block:
                co = (h*f(t)).coeffs()
                if len(co)>len(moments):
                    raise ArithmeticError('unbounded degree')
                row.append((-p*k).exp()*sum(x*z for x,z in zip(co,moments)))
        def term(x,b):
            return b.sqrt()*(-p*(a+b*c)).exp()*angle_sum(x,b)
        b = R(3)/4
        row.append((term(0,b)-term(0,1/b))/b.sqrt())
        w = (-p*(a+y*c)).exp()
        s = 1/(2*y)-p*c
        row.extend([w*(s*m0-p*m1),
                    w*((s*s-1/(2*y*y))*m0-2*s*p*m1+2*p*p*m2)])
        for pair in channels():
            row.append(sum(sign*term(x,b) for x,b,sign in pair))
        out = [u+v for u,v in zip(out,row,strict=True)]
    return out


def exterior():
    p = 2*R.pi()
    t,b = R(948),R(1)/10
    m = mass(b)
    if not (p*(1-b)>199/t and p*(R(5)/8-b)>2/t):
        raise ArithmeticError('tail monotonicity')
    poly = m*2**240*(1+2*p*t)**199*(-p*(1-b)*t).exp()
    other = m*1000*t*t*(-p*(R(5)/8-b)*t).exp()
    if not (poly<R('1e-1200') and other<R('1e-1200')):
        raise ArithmeticError('exterior')
    return R(0,R('1e-1200').upper())


def atom(d,j,n,basis,derive=False):
    p,a = 2*R.pi(),R(21)/4
    out = values(d,j,n,basis,derive)
    for pair in channels():
        out.append(n*sum(sign*b.sqrt()*(p*j*x).cos()*(-p*(a+b*(d-a))).exp()
                         *(-p*b if derive else 1) for x,b,sign in pair))
    return out


def verify(packet,basis,constant):
    fixed,pts,r = domain(packet,SIZE)
    atoms = [(R(u+v),u-v,(-1)**(u+v)) for u in (0,1) for v in (0,1)]
    atoms.extend([fixed]+pts)
    val = [atom(*z,basis) for z in atoms]
    residual = M(SIZE,1,[sum(row) for row in zip(constant,*val,strict=True)])
    box = R(0,r.upper())
    jac = M([atom(d+box,j,n,basis,True) for d,j,n in pts]).transpose()
    I = M(SIZE,SIZE)
    for i in range(SIZE):
        I[i,i] = 1
    C = jac.mid().solve(I,algorithm='approx').mid()
    L = norm(I-C*jac)
    err = norm(C*residual)
    if not (L<1 and err+L*r<r):
        raise ArithmeticError('box',L.str(15),err.str(15))
    return fixed[1:],(min(d for d,j,n in pts)+box).str(15),L.str(9),err.str(9)


def check(folder=ROOT):
    ctx.dps = 1060
    basis = polynomials(MODES)
    tail = exterior()
    background = [v+tail for v in tower(basis)]
    for j in range(2):
        packet = json.loads((folder/f'orbit-{j}.json').read_text())
        if packet['fixed'][1]!=j:
            raise ValueError('first spin')
        print(verify(packet,basis,background),flush=True)


def reserved(packet,cut):
    """Keep the low levels including the tower. Permit any replacement above."""
    fixed,points,r = domain(packet,SIZE)
    x,b = R(1)/4,R(11)/16
    h = x*x+b*b
    p,a = 2*R.pi(),R(21)/4
    if not 8<cut<948:
        raise ValueError('cutoff')
    atoms = [(R(0),0,1),(R(1),1,-2),(R(2),0,1),fixed]
    for j in range(cut):
        for k in range(10,14):
            if j+k<cut:
                atoms.append((R(j+k),j,2 if j else 1))
    box = R(0,r.upper())
    for d,j,n in points:
        if d+box<cut:
            atoms.append((d+box,j,n))
        elif not d+box>=cut:
            raise ValueError('ambiguous cutoff')
    def channel(z,y):
        return y.sqrt()*sum(n*(p*j*z).cos()*(-p*y*(d-a)).exp() for d,j,n in atoms)
    residual = channel(x,b)-channel(-x/h,b/h)
    u = R(1)/2
    tail = mass(u)*sum(y.sqrt()*(-p*(y-u)*(cut-a)).exp() for y in (b,b/h))
    return residual,tail


def missing(packet,cut,samples):
    """Test one signed sector at a time, allowing everything above cut to vary."""
    from einstein_rank import low_rank
    fixed,points,r = domain(packet,SIZE)
    p,a = 2*R.pi(),R(21)/4
    box = R(0,r.upper())
    absent = []
    for spin,row in enumerate(samples):
        atoms = [(R(spin+k),1) for k in range(10,14) if spin+k<cut]
        for d,j,n in [fixed]+points:
            if j!=spin:
                continue
            if d+box<cut:
                atoms.append((d+box,n//(2 if j else 1)))
            elif not d+box>=cut:
                raise ValueError('ambiguous cutoff')
        m = [v-sum(n*(-p*b*(d-a)/40).exp() for d,n in atoms)
             for b,v in enumerate(row,14)]
        if low_rank(m,cut)>0:
            absent.append(spin)
    return absent


if __name__=='__main__':
    from einstein_rank import low_samples
    check()
    ctx.dps = 150
    data = low_samples()
    for j in (0,1):
        packet = json.loads((ROOT/f'orbit-{j}.json').read_text())
        for cut in (32,24):
            v,t = reserved(packet,cut)
            print('reserved',j,cut,v.str(12),t.str(12),abs(v)>t)
        for cut in (15,18,24):
            print('missing',j,cut,missing(packet,cut,data))
