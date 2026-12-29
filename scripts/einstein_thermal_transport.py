"""Certified displacement from any full modular solution at y=1/2."""
from pathlib import Path
import json

import numpy as np
from flint import arb as R, acb as Z, acb_mat as M, ctx

DATA = Path(__file__).resolve().parents[1]/'data/derived/einstein/thermal457.json'
DEN = 4**80
Q = 96
SIDE = [94, 75, 76, 89, 65, 55, 28, 14]
WEIGHTS = SIDE+[5]+SIDE[::-1]


def require(test, msg):
    if not test:
        raise ArithmeticError(msg)


def read(path=DATA):
    require(ctx.prec > 180, 'insufficient precision for dyadic input')
    items = json.loads(path.read_text())
    seen = set()
    rows = []
    for e, j, count in items:
        require(type(j) is int and type(e) is str and type(count) is str
                and e.isdecimal() and count.isdecimal(), 'integer data')
        tick, w = int(e), int(count)
        require(0 <= j and max(11*DEN//4, j*DEN) <= tick <= 160*DEN, 'support')
        require(w > 0 and (not j or w%2 == 0), 'paired counts')
        require((tick,j) not in seen, 'duplicate')
        seen.add((tick,j))
        rows.append((R(tick)/DEN, j, w))
    require(0 < sum(w for t,j,w in rows) <= 2**(66+14*80), 'copy bound')
    return rows


def vacuum(y):
    p = 2*R.pi()
    return (p*21*y/4).exp()*(1-(-p*y).exp())**2


def thermal_bound():
    p, g = 2*R.pi(), R(11)/4
    cap = R(5)*10**14
    budget = -sum(w*(2*p*t-1)*(-p*t).exp()
                  for k,w in [(0,1),(1,-2),(2,1)] for t in [R(k)-R(21)/4])
    require(0 < budget/(2*p*g-1) < cap, 'derivative cap')

    def scalar(b):
        b = b.lower()
        require(b > 0, 'height')
        if b >= 1:
            return cap*(-p*g*(b-1)).exp()
        return (vacuum(1/b)+cap)/b-vacuum(b)

    def asymmetric(a,b):
        # Lower each height before evaluating a positive sum.
        low, high = sorted((a.lower(), b.lower()))
        candidates = [scalar(low).upper()]
        for r in [high]+[R(n)/10 for n in (10,13,15,17,18,19)]:
            if low <= r and r <= high:
                v = (p*21/8*(1/low+1/r)).exp()
                candidates.append(((v+scalar(1/r))/(low*r).sqrt()).upper())
        return min(candidates)
    return scalar, asymmetric


def reference(k):
    """Normalized vacuum prediction and a joint l1 error across all residues."""
    p, y, u = 2*R.pi(), R(1)/2, R(k)/25
    scalar, bound = thermal_bound()
    base = 2*vacuum(R(2))-vacuum(y)
    require(base > 0, 'normalization')

    def chiral(z):
        return (p*21*z/8).exp()*(1-(-p*z).exp())

    values, errors = [], []
    for i in range(Q):
        x = R(i if i < Q//2 else i-Q)/Q
        a, b = Z(y,u-x), Z(y,u+x)
        scale = a.sqrt()*b.sqrt()
        values.append((chiral(1/a)*chiral(1/b)/scale-chiral(a)*chiral(b))/base)
        errors.append(bound((1/a).real,(1/b).real)/abs(scale)/base)
    error = sum(e*e for e in errors).sqrt()+2*scalar(R(2))/base
    return [z/Q for z in Z.dft(values)], error


def differences(rows):
    p = 2*R.pi()
    heat = [(t,j,w*(-p*t/2).exp()) for t,j,w in rows]
    total = sum(m for t,j,m in heat)
    result, errors = [], []
    for k in range(len(WEIGHTS)):
        ref, error = reference(k)
        v = [Z(0) for _ in range(Q)]
        for t,j,m in heat:
            z = m/(2*total)*Z(0,-p*t*k/25).exp()
            v[j%Q] += z
            v[(-j)%Q] += z
        diff = [a-b for a,b in zip(v,ref,strict=True)]
        if k == 0:
            require(all(z.imag.contains(0) for z in diff), 'real diagonal')
            diff = [Z(z.real) for z in diff]
        result.append(diff)
        errors.append(error)
    return result, errors


def trace_lower(block):
    """Use floating eigenvectors only to propose a dual contraction."""
    x = np.array([[complex(z) for z in row] for row in block])
    d, v = np.linalg.eigh(x)
    candidate = (v*np.sign(d))@v.conj().T
    b = M([[Z(float(z.real),float(z.imag)) for z in row] for row in candidate])
    gram = b.conjugate().transpose()*b
    bound = max(sum(abs(z) for z in row).upper() for row in gram.tolist()).sqrt()
    # Trace duality also permits a non-Hermitian test matrix.
    gain = sum((b[i,j].conjugate()*z).real
               for i,row in enumerate(block) for j,z in enumerate(row))
    return gain/max(R(1),bound.upper())


def transport(rows):
    diff, errors = differences(rows)
    n = len(WEIGHTS)
    roots = [(R(w)/sum(WEIGHTS)).sqrt() for w in WEIGHTS]
    cost = sum(x*y*errors[abs(i-j)] for i,x in enumerate(roots)
               for j,y in enumerate(roots))/2
    gain = R(0)
    for residue in range(Q):
        def entry(i,j):
            z = diff[abs(i-j)][residue]
            return roots[i]*roots[j]*(z if i >= j else z.conjugate())
        gain += trace_lower([[entry(i,j) for j in range(n)] for i in range(n)])/2
    # Symmetric frequencies about i=8 give a real overlap after centering.
    # Every cosine stays positive and decreases up to |delta t|=1/20.
    overlap = sum(w*w*(R(i-8)/250).cos_pi() for i,w in enumerate(roots))
    require(0 < overlap < 1, 'overlap')
    drift = (1-overlap**2).sqrt()
    distance = gain-cost
    lower = (distance-drift)/(1-drift)
    # Fold both measures to canonical signed representatives and unfold.
    # Bound the unknown |J|>=48 tail by averaging the two chiral boosts.
    u, p = R(28)/100, 2*R.pi()
    d = R(1)/4-u*u
    base = 2*vacuum(R(2))-vacuum(R(1)/2)
    require(1/(R(1)/2+u)>1, 'cold boost')
    outside = 2*(-p*u*48).exp()*((p*21/8/d).exp()+5*10**14)/(d.sqrt()*base)
    total = sum(m*(-p*t/2).exp() for t,j,m in rows)
    trial = sum(m*(-p*t/2).exp() for t,j,m in rows if j >= 48)/total
    spin_tv = (sum(abs(z) for z in diff[0])+errors[0])/2+outside+trial
    return spin_tv, gain, cost, drift, lower


if __name__ == '__main__':
    with ctx.workdps(90):
        values = transport(read())
        for label,value in zip(('signed spin TV upper','witness lower','moment cost',
                                'shift allowance','mismatch lower'), values, strict=True):
            print(label,value.str(15))
