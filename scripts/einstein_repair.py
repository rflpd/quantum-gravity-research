"""CLM even-spin band repair. Midpoint numerical diagnostics, not proof."""
import argparse
import json
from math import gcd
from pathlib import Path

from flint import arb as R, arb_mat as Mat, ctx


def ksum(j, m):
    return sum(((2*R(j*r+pow(r,-1,m)))/m).cos_pi()
               for r in range(m) if gcd(r,m) == 1)


def direct(j, n, cutoff):
    # Fourier coefficients of source spin one at ±j.
    out = R(0)
    for m in range(1, cutoff+1):
        z = 4*R.pi()*R(j).sqrt()/m
        out += (ksum(j,m)*z.bessel_j(2*n) + ksum(-j,m)*z.bessel_i(2*n))/m
    return 2*out


def high_coeffs(j, start, stop, digits):
    # Evaluate orders >= start directly, reducing the denominator
    # cutoff with increasing order. The truncation is diagnostic.
    import math
    out = [R(0) for _ in range(stop-start)]
    for i,n in enumerate(range(start,stop)):
        log0 = (digits*math.log(10)+2*n*math.log(2*math.pi*math.sqrt(j))
                -math.lgamma(2*n+1))/(2*n-1)
        cutoff = max(1, math.ceil(math.exp(log0)))
        out[i] = direct(j,n,cutoff)
    return out


def tables(filename, order, digits, maxspin=3):
    low = [[R(x) for x in row] for row in json.loads(Path(filename).read_text())['values']]
    return {j:[row[j-1] for row in low]+high_coeffs(j,len(low),order,digits)
            for j in range(1,2*maxspin+1)}


def basis(j, t, order):
    if j == 0:
        # The zeroth slot carries the rank-one constant, absent for vacuum inputs.
        return [t.sqrt() if t>0 else R(0)] + [t**n for n in range(1,order)]
    x = t/j
    vals = [R(1),x]
    for i in range(2,order):
        vals.append(2*x*vals[-1]-vals[-2])
    return vals


def diagonal(i, j, table, order):
    # Average over both signs of a nonzero input spin.
    if i and j:
        return [((-1)**n if n else R(1)/2) *
                sum(table[i*j//(d*d)][n] for d in range(1,gcd(i,j)+1) if gcd(i,j)%d == 0)
                for n in range(order)]
    k = max(i,j)
    out = [R(12 if k==0 else 0)]
    for n in range(1,order):
        ds = (R(2*n).zeta() if not k else
              sum(R(d)**(-2*n) for d in range(1,k+1) if k%d==0))
        out.append((2 if k else 1)*(-(2*R.pi())**2*(2*k if k else 4))**n * ds /
                   (R(2*n).fac()*R(2*n+1).zeta()))
    return out


def nodes(size, spin):
    # Per-sign densities, combined integration weights for ±spin.
    for i in range(size):
        x, wt = R.legendre_p_root(size,i,weight=True)
        q = (1+x)/2
        if spin is None:
            yield 6+3*q, wt*3/(2*(6+3*q))
        elif spin == 0:
            yield 3*q*q, wt/q
        else:
            t = spin+(3-spin)*q*q
            yield t, 2*wt*R(3-spin).sqrt()/(t+spin).sqrt()


def block(rows, order):
    return Mat(len(rows),order,[v for row in rows for v in row])


def combine(rows):
    return Mat(len(rows),len(rows[0]),[x for row in rows for x in row])


def project(table, order, size, targets):
    # columns: -MWK, -R(g), -R(anchor inputs)
    band = {j:list(nodes(size,j)) for j in range(3)}
    outer = list(nodes(size,None))
    g = R(11)/4
    vac = [(0,-R(21)/4),(0,-R(13)/4),(1,-R(17)/4)]
    outs = [(k,t) for k in band for t,_ in band[k]]+targets
    ins = [(k,t) for k in band for t,_ in band[k]]+vac+[(0,g)]+[(0,t) for t,_ in outer]
    values = [basis(k,t,order) for k,t in ins]
    diagonals = {(i,j):diagonal(i,j,table,order) for i in range(4) for j in range(3)}
    # Multiply the low-rank factors in blocks, avoiding subtraction in floats.
    matrix = {}
    for i in range(4):
        left = [(a,t) for a,t in outs if a==i]
        if not left:
            continue
        v = block([basis(i,t,order) for _,t in left],order)
        right = block([[a*b for a,b in zip(row,diagonals[i,j])]
                       for row,(j,_) in zip(values,ins)],order)
        matrix[i] = iter((v*right.transpose()).tolist())
    rows = [next(matrix[i]) for i,_ in outs]
    N = 3*size
    weights = [wt for j in band for _,wt in band[j]]
    cw = [wt*[-1,2,4][i//size] for i,wt in enumerate(weights)]
    kernel = [[a*w for a,w in zip(row,weights)] for row in rows]
    for i in range(N):
        kernel[i][i] += 1
    e = [[row[N]+row[N+1]-2*row[N+2],row[N+3]]+row[N+4:] for row in rows]
    A = combine(kernel[:N]).mid()
    rhs = combine(e[:N]).mid()
    seed = A.solve(-rhs).mid()
    trace = (Mat(1,N,cw)*seed).entries()
    trace[1] -= 1
    zeta = [-1+x for x in trace[2:]]
    norm = sum(z*z*wt for z,(_,wt) in zip(zeta,outer))
    psi = [z*wt/norm for z,(_,wt) in zip(zeta,outer)]
    raw = combine(e[N:]).mid()+combine(kernel[N:]).mid()*seed
    answer = []
    for (k,t),row in zip(targets,raw.tolist()):
        if k==0 and 6<=t<=9:
            raise ValueError("scalar direct anchor density also needed here")
        anchor = sum(v*w for v,w in zip(row[2:],psi))
        answer.append((row[0]+(6-trace[0])*anchor, row[1]-trace[1]*anchor))
    return trace[:2],norm,answer


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('table')
    ap.add_argument('--size',type=int,default=48)
    ap.add_argument('--order',type=int,default=142)
    ap.add_argument('--digits',type=int,default=68)
    ap.add_argument('--dps',type=int,default=160)
    args = ap.parse_args()
    ctx.dps = args.dps
    tab = tables(args.table,args.order,args.digits)
    targets = [(j,R(3)+R(q)/100) for j in range(4) for q in (0,1,5,10,25,50,100,200)]
    trace,norm,ans = project(tab,args.order,args.size,targets)
    print('threshold',*(x.str(15) for x in trace),'norm',norm.str(15))
    for (j,t),(f,g) in zip(targets,ans):
        print(j,float(t),float(f),float(g),float(-f/g),float(f+g*10**20*R('1.66')))


if __name__ == '__main__':
    main()
