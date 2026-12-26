"""E50 regeneration. Recover local polynomial coefficients for the 16-bin example."""
import json
from pathlib import Path
import sys
from flint import arb as R, arb_mat as M, ctx
from einstein_band_response import run, gram, coefficients
from einstein_repair import basis, diagonal
from einstein_seed import N, bins, fixed, seed


def laplace(y):
    p = 2*R.pi()*y
    obs = [(R.pi()/p).sqrt()*(3*p).sqrt().erfc()*(3*p).exp(),1/p]
    for k in range(2,N):
        obs.append((R(3)**(k-1)+(k-1)*obs[-1])/p)
    return obs


def check_bounds(tab):
    norms = [basis(j,R(3),N) for j in range(3)]
    for i in range(3):
        diag = [diagonal(i,j,tab,N) for j in range(3)]
        def bound(obs):
            return sum(abs(diag[j][k]*norms[j][k]*obs[k])
                       for j in range(3) for k in range(N))
        assert bound(basis(i,R(16)/5 if i else R(9),N))<R('1e40')
        if i==0:
            assert bound(laplace(10))<R('1e21')


def compress(l,L,tab):
    check_bounds(tab)
    # Re-evaluate the finite identity l=M-Rl, L=X-RL. This retains
    # the factorial decay in the high-degree interval coefficients.
    n = N
    norms = [basis(j,R(3),n) for j in range(3)]
    G,_ = gram(n,norms)
    outer = basis(0,R(9),n)
    pivot,w,_ = seed()
    assert pivot==0
    ref = w[0,0].mid()
    H = bins(16)
    d = fixed()+H*w.mid()
    A = M([d.entries()[1:],[H[i,0] for i in range(1,n+1)]]).transpose()
    T = L*A
    for i in range(3*n):
        T[i,0] += l[i,0]
    Y = G*T
    vac = [basis(0,-R(21)/4,n),basis(0,-R(13)/4,n),basis(1,-R(17)/4,n)]
    rows = []
    for i in range(3):
        diag = [diagonal(i,j,tab,n) for j in range(3)]
        co = []
        for k in range(n):
            raw = diag[0][k]*(vac[0][k]+vac[1][k])-2*diag[1][k]*vac[2][k]
            row = []
            for r in range(2):
                v = diag[0][k]*outer[k]*A[k,r]
                v -= sum(diag[j][k]*norms[j][k]*Y[n*j+k,r] for j in range(3))
                if r==0:
                    v += raw
                row.append(v.str(105))
            co.append(row)
        rows.append(co)
    validation = {}
    for y in (11,10):
        obs = laplace(y)
        O = M(1,3*n,[x/b for x,b in zip(obs,norms[0],strict=True)]+[0]*2*n)
        validation[str(y)] = [(O*l)[0,0].str(110),['0']+[x.str(110) for x in (O*L).entries()]]
    return dict(reference=ref.str(110),rows=rows,validation=validation)


def generate(source,output):
    ctx.dps = 290
    def inspect(Z,norm,t0,zg,l,L,g,norms):
        with ctx.workdps(265):
            def rounded(a):
                return M([[R(v.str(155)) for v in row] for row in a.tolist()])
            data = compress(rounded(l),rounded(L),coefficients(source,N))
        with Path(output).open('x') as f:
            json.dump(data,f)
            f.write('\n')
    run(source,N,lambda n:(),inspect=inspect)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    generate(*sys.argv[1:])
