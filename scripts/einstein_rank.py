"""Lower bounds on distinct primary dimensions, with no spin pairing assumption."""
from flint import arb as R, acb as C, ctx
from einstein_low_spin import selfdual,V


def positive_count(A):
    """Inertia by symmetric elimination, requiring every pivot to be separated."""
    count = 0
    while A:
        p = A[0][0]
        if not (p>0 or p<0):
            raise ArithmeticError('undecided pivot')
        count += int(p>0)
        A = [[v-row[0]*q/p for v,q in zip(row[1:],A[0][1:],strict=True)]
             for row in A[1:]]
    return count


def inertia(entries):
    # Every actual matrix >= center - diagonal correction by weighted AM-GM.
    n = len(entries)
    err = [[v.rad().upper() for v in row] for row in entries]
    w = [1/err[i][i].sqrt() for i in range(n)]
    lower = [[v.mid() for v in row] for row in entries]
    for i in range(n):
        lower[i][i] -= sum(err[i][k]*w[k] for k in range(n))/w[i]
    return positive_count(lower)


def thermal(y,fixed):
    """Absolute primary bound at real inverse temperature y."""
    p = 2*R.pi()
    if y>=1:
        return fixed*(-p*(y-1)*R(11)/4).exp()
    if not y>0:
        raise ValueError('temperature')
    # min(y,1) also works if interval arithmetic straddles the join.
    y = min(y.lower(),R(1))
    return (V(1/y)+fixed*(-p*(1/y-1)*R(11)/4).exp())/y-V(y)


def low_samples():
    """Exact projectors modulo 128. Keep every alias in the positive measure."""
    fixed = selfdual()
    p,a = 2*R.pi(),R(21)/4
    n = 128
    out = [[] for j in range(14)]
    cos = [[(p*j*k/n).cos() for k in range(-n//2,n//2)] for j in range(len(out))]
    for i in range(14,38):
        b = R(i)/40
        vac = []
        err = R(0)
        for k in range(-n//2,n//2):
            x = R(k)/n
            h = b*b+x*x
            y = b/h
            q = (-p*y).exp()
            vac.append((p*a*y).exp()*(1-2*q*(p*x/h).cos()+q*q)/h.sqrt())
            err += thermal(y,fixed)/h.sqrt()
        q = (-p*b).exp()
        for j,row in enumerate(out):
            sub = (1+q*q if j==0 else -q if j==1 else 0)*(p*a*b).exp()
            row.append(sum(v*w for v,w in zip(vac,cos[j],strict=True))/n-sub+
                       R(0,(err/n).upper()))
    return out


def low_rank(m,d):
    if len(m)!=24 or d>34:
        raise ValueError('cutoff not checked for aliases')
    h = (-2*R.pi()*(R(d)-R(21)/4)/40).exp()
    t = [v-h*u for u,v in zip(m,m[1:])]
    return inertia([[t[i+j] for i in range(12)] for j in range(12)])


def low():
    data = low_samples()
    rows = []
    for d in (15,18,24):
        ranks = [low_rank(m,d) for m in data]
        print('dimension below',d,ranks,2*sum(ranks)-ranks[0],flush=True)
        rows.append(ranks)
    ranks = [low_rank(m,24+j) for j,m in enumerate(data[:10])]
    print('twist below 24',ranks,flush=True)
    return rows,ranks


def projected(d,r,first,last,phases):
    """Projection for positive signed spin, with all non-target modes bounded."""
    n = len(phases)
    if not (2<=first<=last<n//2 and 0<d<=r):
        raise ValueError('projection parameters')
    p,c = 2*R.pi(),R.pi()*21/4
    fixed = selfdual()
    vac = []
    err = R(0)
    for k in range(n//2+1):
        x = R(k)/n
        z,y = C(d,-x),C(r,x)
        u,v = 1/z,1/y
        factor = 1/(z.sqrt()*y.sqrt())
        term = (c*(u+v)).exp()*(1-(-p*u).exp())*(1-(-p*v).exp())
        mult = 1 if k in (0,n//2) else 2
        vac.append(mult*factor*term)
        b = min(u.real.lower(),v.real.lower())
        err += mult*abs(factor)*thermal(b,fixed)
    # Dropping either sign of alias costs at most this total.
    alias = (-p*d*(n-last)/2).exp()*thermal(d/2,fixed)
    rad = (err/n+alias).upper()
    return [sum((v*phases[(k*j)%n]).real for k,v in enumerate(vac))/n+R(0,rad)
            for j in range(first,last+1)]


def mid():
    n = 2048
    phases = [C(0,-2*R.pi()*k/n).exp() for k in range(n)]
    h = R(3)/40
    cut = (-2*R.pi()*h*R(75)/8).exp()
    out = []
    for lo,hi,s in ((10,22,38),(23,49,26),(50,100,18),(101,167,14)):
        d = R(s)/100
        rows = [projected(d,R(3)/5+k*h,lo,hi,phases) for k in range(8)]
        ranks = []
        for row in zip(*rows,strict=True):
            t = [v-cut*u for u,v in zip(row,row[1:])]
            ranks.append(inertia([[t[i+j] for i in range(4)] for j in range(4)]))
        print('mid',lo,hi,min(ranks),[lo+i for i,q in enumerate(ranks) if q<4],flush=True)
        out.extend(ranks)
    return out


def saddle(r,s,panels):
    """E7 rescaled vacuum core, with all omissions bounded from D=8."""
    from einstein_tail import mass
    D = R(8)
    p,c = 2*R.pi(),R.pi()*21/4
    amp = 4*(c/r).exp()/r.sqrt()
    null = 2*amp*(-p*D/(1+4/D)).exp()
    arcs = amp*((-2*c).exp()/c + D*D.sqrt()*(-c*D/2).exp())
    H = r+1/(4*r)
    g = R(17)/64
    if not (r>0 and H>=1 and D*(1-g)*c>2 and D*c>3 and panels>0):
        raise ValueError('uniform estimate')
    dual = D**2*(g*H/r).sqrt()*((c*(H-(1-g)*D)).exp()+mass(R(1)/2)*(-c*D).exp())
    dw = R(2)/panels
    total = R(0)
    s3 = s*s*s
    for i in range(panels):
        w = R(2*i+1,1)*dw/2
        z,y = C(1,-s*w),C(r,s3*w)
        f = (-c*w*w/z+c/y).exp()*(1-(-p/y).exp())
        total += (f/(z.sqrt()*y.sqrt())).real
    return 2*dw*total+R(0,(null+arcs+dual).upper())


def high(panels=512,blocks=16):
    if blocks<1:
        raise ValueError('empty cover')
    nodes = (66,97,158,255)
    h = R(12)/100
    cut = (-2*R.pi()*h*R(75)/8).exp()
    ds = 1/(R(8).sqrt()*blocks)
    ranks = []
    for k in range(blocks):
        s = R(2*k+1,1)*ds/2
        t = {}
        for m in sorted({i+j for i in nodes for j in nodes}):
            r = R(m)/200
            t[m] = saddle(r+h,s,panels)-cut*saddle(r,s,panels)
        ranks.append(inertia([[t[i+j] for i in nodes] for j in nodes]))
    print('D>=8',ranks,flush=True)
    return ranks


if __name__=='__main__':
    ctx.dps = 70
    rows,start = low()
    if rows != [[1]*5+[0]*9,[2]*5+[1]*3+[0]*6,[4]*3+[3]*4+[2]*3+[1]*4]:
        raise ArithmeticError('low dimensions')
    if start+mid()!=[4]*168 or min(high())<4:
        raise ArithmeticError('twist coverage')
