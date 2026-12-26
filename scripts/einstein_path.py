"""Exact integer replay of two branches in the E51 hierarchy."""
from collections import Counter
from fractions import Fraction
import json
from einstein_hierarchy import sizes, column, vacuum
from einstein_first_check import ROOT


def branch(packet,n):
    """Truncate and round up the centers and the four towers, with no extras."""
    cutoff,grid,_,_ = sizes(n)
    out = Counter()
    def add(t,j,c):
        if t>cutoff:
            return
        i = -(-t*grid//1)
        if j:
            if c%2:
                raise ValueError('unpaired count')
            out[i,j] += c//2
            out[i,-j] += c//2
        else:
            out[i,0] += c
    for d,j,c in [packet['fixed']]+packet['points']:
        add(Fraction(d)-Fraction(21,4),j,c)
    for j in range(cutoff+1):
        for k in range(10,14):
            add(Fraction(j+k)-Fraction(21,4),j,2 if j else 1)
    return out


def parent(atoms,n):
    """Project order n+1 to order n without changing signed spins."""
    cutoff,grid,_,_ = sizes(n)
    ratio = sizes(n+1)[1]//grid
    out = Counter()
    for (i,j),c in atoms.items():
        k = (i+ratio-1)//ratio
        if k<=cutoff*grid:
            out[k,j] += c
    return out


def score(atoms,n):
    _,_,cap,den = sizes(n)
    if sum(atoms.values())>cap or any(type(x) is not int or x<=0 for x in atoms.values()):
        raise ValueError('counts')
    total = vacuum(n)
    for (i,j),count in atoms.items():
        col = column(n,i,j)
        for k,c in enumerate(col):
            total[k] += count*c
    return Fraction(max(map(abs,total))<<n,den)


def replay(spin):
    packet = json.loads((ROOT/f'orbit-{spin}.json').read_text())
    prev = None
    results = []
    for n in range(1,24):
        atoms = branch(packet,n)
        if prev is not None and parent(atoms,n-1)!=prev:
            raise ArithmeticError('parent',n)
        results.append(score(atoms,n))
        prev = atoms
    if max(results[:-1])>1 or results[-1]<=1:
        raise ArithmeticError('unexpected outcome')
    return max(results[:-1]),results[-2],results[-1]


if __name__=='__main__':
    for spin in (0,1):
        print(spin,*map(float,replay(spin)),flush=True)
