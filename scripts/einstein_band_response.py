"""Finite rank Schur complement for the spin-even CLM initialization."""
from functools import lru_cache
from math import gcd
import json
import sys
from pathlib import Path

from flint import arb as R, arb_mat as M, arb_poly as Poly, ctx
from einstein_repair import basis, diagonal


@lru_cache(None)
def cosines(m):
    return [(R(2*i)/m).cos_pi() for i in range(m)]


@lru_cache(None)
def sums(j, m):
    roots = cosines(m)
    rs = [(i,pow(i,-1,m)) for i in range(m) if gcd(i,m)==1]
    return tuple(sum(roots[(sign*j*i+inv)%m] for i,inv in rs) for sign in (1,-1))


def direct_ball(j, n):
    A = 4*R.pi()**2*j
    goal = R("1e-133")/R(52)**n
    factor = 4*A**n / R(2*n).fac() / (2*n-1)
    m = 1
    while True:
        error = factor*(A/((2*n+1)*(m+1)**2)).exp()/R(m)**(2*n-1)
        if error < goal:
            break
        m += 1
    total = R(0)
    for k in range(1, m+1):
        z = 2*A.sqrt()/k
        plus,minus = sums(j,k)
        total += (plus*z.bessel_j(2*n)+minus*z.bessel_i(2*n))/k
    return 2*total+R(0,error)


def coefficients(filename, order):
    data = json.loads(Path(filename).read_text())
    assert data["height"] == "0.5" and data["factor"] == 2
    assert data['enclose'] and data['dps']==230 and data['size']==94
    low = data['values']
    assert len(low)==36
    return {j:[R(row[j-1]) for row in low]+[direct_ball(j,n) for n in range(len(low),order)]
            for j in (1,2,3,4,6)}


def moments(lo, hi, n):
    # ∫ t^s dt/t on the scalar row
    def moment(k):
        if not k:
            return (hi/lo).log()
        return (hi**k-lo**k)/k
    return [moment(R(k)/2) for k in range(1,4*n)]


def gram(n, norms):
    G = M(3*n,3*n)
    c = M(1,3*n)
    base = moments(R(0),R(3),n)
    for i in range(n):
        p = max(1,2*i)
        c[0,i] = -base[p-1]/norms[0][i]
        for j in range(n):
            q = max(1,2*j)
            G[i,j] = base[p+q-1]/(norms[0][i]*norms[0][j])
    for spin in (1,2):
        z = (R(3)/spin).acosh()
        H = [z]+[(k*z).sinh()/k for k in range(1,2*n)]
        for i in range(n):
            c[0,spin*n+i] = (4*spin)*H[i]/norms[spin][i]
            for j in range(n):
                G[spin*n+i,spin*n+j] = (H[i+j]+H[abs(i-j)])/(norms[spin][i]*norms[spin][j])
    return G,c


def anchor_gram(n):
    v = moments(R(6),R(9),n)
    exps = [0,1]+list(range(2,2*n,2))
    vals = [(R(9)/6).log()]+[x/R(3)**(i+1) for i,x in enumerate(v)]
    return M(n+1,n+1,[vals[i+j] for i in exps for j in exps])


def extend(x, constant):
    return M(1,x.ncols()+1,[constant]+x.entries())


def probes(n):
    yield 'point',basis(0,R(61)/20,n)
    for hi in (R(61)/20,R(77)/25):
        v = moments(R(3),hi,n)
        yield 'mass '+hi.str(4), [v[max(1,2*i)-1] for i in range(n)]
        yield 'first '+hi.str(4), [v[max(1,2*i)]-R(3).sqrt()*v[max(1,2*i)-1]
                                    for i in range(n)]


def local_polynomial(values, spin, norm):
    # Represent on [-1,1] in t for j>0 and sqrt(t) for j=0.
    lo,hi = R(11)/4,R(3)
    if spin==0:
        lo,hi = lo.sqrt(),hi.sqrt()
    t = Poly([(lo+hi)/2,(hi-lo)/2])
    if spin==0:
        cs = [R(0)]*(2*len(values))
        for i,v in enumerate(values):
            cs[max(1,2*i)] = v/norm[i]
        return Poly(cs)(t)
    x = t*(R(1)/spin)
    prev,cur = Poly([1]),x
    out = prev*(values[0]/norm[0])
    for i in range(1,len(values)):
        out += cur*(values[i]/norm[i])
        prev,cur = cur,2*x*cur-prev
    return out


def run(filename,n, probe_family=probes, collect=None, inspect=None, observe=None, inspect_operator=None):
    assert n == 225
    tab = coefficients(filename,n)
    print("coefficients ready",flush=True)
    norms = [basis(j,R(3),n) for j in range(3)]
    outer = basis(0,R(9),n)
    g = M(n,1,[x/y for x,y in zip(basis(0,R(11)/4,n),outer)])
    D = M(3*n,3*n)
    X = M(3*n,n)
    source = M(3*n,1)
    vacuum = [basis(0,-R(21)/4,n), basis(0,-R(13)/4,n), basis(1,-R(17)/4,n)]
    diags = [[diagonal(i,j,tab,n) for j in range(3)] for i in range(3)]
    def mwk(i,k):
        return (diags[i][0][k]*(vacuum[0][k]+vacuum[1][k]) -
                2*diags[i][1][k]*vacuum[2][k])
    for i in range(3):
        for k in range(n):
            ii = i*n+k
            for j in range(3):
                D[ii,j*n+k] = diags[i][j][k]*norms[i][k]*norms[j][k]
            X[ii,k] = norms[i][k]*diags[i][0][k]*outer[k]
            source[ii,0] = norms[i][k]*mwk(i,k)
    G,c = gram(n,norms)
    A = D*G
    for i in range(3*n):
        A[i,i] += 1
    print("inverting",flush=True)
    inv = A.inv()
    U = inv*D
    bound = 1+8*sum(abs(x) for x in U.entries())
    print("inverse bound",bound.str(6),flush=True)
    L = inv*X
    l = inv*source
    assert bound < R("1e45")
    assert sum(abs(v) for v in L.entries()) < R("1e72")
    assert sum(abs(v) for v in l.entries()) < R("1e72")
    t0 = -(c*l)[0,0]
    zeta = -c*L
    zg = (zeta*g)[0,0]-1
    Z = extend(zeta,-1)
    J = anchor_gram(n)
    norm = (Z*J*Z.transpose())[0,0]
    print("thresholds",t0.str(20),zg.str(20),"norm",norm.str(20))
    assert norm>R("2e-32") and norm<R("3e-32")
    eps = R(0,"1e-50")
    # Uniform tails and implications for linear forms in the accompanying proof.
    norm += R(0,"1e-64")
    edge = [diagonal(j,3,tab,n) for j in range(3)]
    e = M(3*n,1,[edge[j][k]*norms[j][k] for j in range(3) for k in range(n)])
    Le = inv*e
    assert sum(abs(v) for v in Le.entries()) < R("1e72")
    ze = 4-(c*Le)[0,0]
    if inspect_operator is not None:
        inspect_operator(U, Le, l, c, G, norms, diags, edge, mwk)
    cU = (c*U).entries()
    zs = [local_polynomial(cU[i*n:(i+1)*n],i,norms[i]) for i in range(3)]
    if inspect is not None:
        inspect(Z, norm, t0, zg, l, L, g, norms)
    for name,obs in probe_family(n):
        Y = M(1,3*n,[norms[i][k]*diags[i][0][k]*obs[k] for i in range(3) for k in range(n)])
        assert sum(abs(v) for v in Y.entries()) < R("1e21")
        direct = M(1,n,[obs[k]*diags[0][0][k]*outer[k] for k in range(n)])
        mass = sum(obs[k]*mwk(0,k) for k in range(n))
        T = Y*G
        raw = mass-(T*l)[0,0]
        resp = direct-T*L
        bg = (resp*g)[0,0]
        P = extend(resp,0)
        if observe is not None:
            observe(name, raw, P)
        cross = (Z*J*P.transpose())[0,0]
        b2 = (P*J*P.transpose())[0,0]
        print(name,"raw",raw.str(16),"bg",bg.str(16),"cross",cross.str(16),"b2",b2.str(10))
        assert b2 < R("1e26")
        cross += R(0,"1e-36")
        H = cross/norm
        base = raw+R(0,"1e-28")+(6-t0+eps)*H
        edge_b = sum(edge[0][k]*obs[k] for k in range(n))-(T*Le)[0,0]
        shift = R(0,"1e-28")+eps*H
        ed = edge_b-ze*H+shift
        print("spin 3 at 3",ed.str(12))
        cols = (Y-T*U).entries()
        polys = []
        for i in range(3):
            b = local_polynomial(cols[i*n:(i+1)*n],i,norms[i])
            slope = b-([ -1,2,4 ][i]-zs[i])*H
            polys.append(slope+shift)
            val = slope(R(-1))+shift
            intervals = [slope(R((2*q+1)/256-1,1/256))+shift for q in range(256)]
            print("spin",i,"slope",val.str(12),"band upper",max(x.upper() for x in intervals).str(12),
                  "high count",(base+238092118394845613385*val).str(10))
        if collect is not None:
            collect(name, base, ed, polys)
        for count in (0,143515137983883399729,238092118394845613385):
            full = raw+R(0,"1e-28")+count*(bg+R(0,"1e-28"))+(6-(t0+eps)-count*(zg+eps))*cross/norm
            print(count, full.str(18))
            if name=="point":
                assert full < -R("2.7e25")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    ctx.dps = 285
    run(sys.argv[1],int(sys.argv[2]))
