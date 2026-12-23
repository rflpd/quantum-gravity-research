"""Eliminate protected spin modes in a finite family of exact modular comparisons."""
import sys
from flint import arb as R, arb_mat as M, ctx


def cosine_modes(x, size):
    c = (2*x).cos_pi()
    out = [R(1)]
    if size > 1:
        out.append(c)
    while len(out)<size:
        out.append(2*c*out[-1]-out[-2])
    return out


def eliminate(spins=15, denominator=1031):
    # y nodes include the three temperatures. All entries are dimensionless.
    s = spins+1
    n = 2*s
    assert 4<=s<=16 and denominator>=1024
    y = [R(14)-R(i)/4 for i in range(n)]
    if s==4:
        y[-1] = R(12)
    q = [14+R(27*l+5)/denominator for l in range(n)]
    assert all(14<z<15 for z in q)
    p = 6*R.pi()
    c12,c13 = (-p).exp()*(R(13)/12).sqrt(), R(-1)
    g = {12:c12,13:c13,14:-c12-c13}
    d = [next((v for z,v in g.items() if t==z),R(0)) for t in y]
    # Solve the first s columns in each high row in terms of the other s.
    low = []
    affine = []
    for i,t in enumerate(y):
        xs = [(t*(z-t)).sqrt() for z in q]
        high = [cosine_modes(x,s) for x in xs]
        low.append([cosine_modes(x/(t*z),s) for x,z in zip(xs,q)])
        left = M(high[:s]).transpose()
        rhs = M([[d[i] if k==0 else R(0)]+[-row[k] for row in high[s:]] for k in range(s)])
        affine.append(left.solve(rhs))
    # Zero the last free weight. The final low constant equation is redundant.
    free = n*s-1
    A = M(free,free)
    b = M(free,1)
    r = 0
    for l in range(n):
        for k in range(s):
            if l==n-1 and k==0:
                continue
            for i in range(n):
                v = low[i][l][k]
                if l<s:
                    b[r,0] -= v*affine[i][l,0]
                    for h in range(s):
                        if i*s+h<free:
                            A[r,i*s+h] = v*affine[i][l,h+1]
                elif i*s+l-s<free:
                    A[r,i*s+l-s] = v
            r += 1
    assert r==free
    print("solving",free,flush=True)
    u = A.solve(b).entries()+[R(0)]
    weights = []
    for i in range(n):
        tail = u[i*s:i*s+s]
        head = (affine[i]*M(s+1,1,[R(1)]+tail)).entries()
        weights.append(head+tail)
    # Independent indexing check using the angles directly, including the
    # omitted equation. The interval solves above establish existence.
    for k in range(s):
        image = [R(0) for _ in q]
        for i,t in enumerate(y):
            original = R(0)
            for l,z in enumerate(q):
                angle = 2*k*(t*(z-t)).sqrt()
                original += weights[i][l]*angle.cos_pi()
                image[l] += weights[i][l]*(angle/(t*z)).cos_pi()
            assert (original-(d[i] if k==0 else 0)).contains(0)
        assert all(entry.contains(0) for entry in image)
    return sum(abs(x) for row in weights for x in row)


if __name__ == '__main__':
    ctx.dps = int(sys.argv[2])
    if not __debug__:
        raise RuntimeError("Enable assertions")
    denominator = int(sys.argv[3]) if len(sys.argv)>3 else 1031
    result = eliminate(int(sys.argv[1]),denominator)
    if int(sys.argv[1])==15 and denominator in (1031,9001):
        assert result < R("2e67" if denominator==1031 else "2e98")
    print("weight one-norm", result.str(14))
