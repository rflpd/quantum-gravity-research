"""Check E46 finite controls and test extension with arbitrary high levels."""
import json
from flint import arb as R, ctx
from einstein_first_check import ROOT, domain, verify
from einstein_tail import mass

# Independently list the largest odd radial index in each even harmonic.
MODES = tuple(zip(range(0,21,2),(199,77,17,15,13,11,9,7,5,3,1),strict=True))
SIZE = 187


def extension(packet,cutoff=24):
    """Real part of S at (1+3i)/4. Keep every level below cutoff."""
    fixed,points,r = domain(packet,SIZE)
    cutoff = R(cutoff)
    if not cutoff>8:
        raise ValueError("cutoff must include fixed level")
    box = R(0,r.upper())
    atoms = [(R(0),0,1),(R(1),1,-2),(R(2),0,1),fixed]
    for d,j,n in points:
        if d+box<cutoff:
            atoms.append((d+box,j,n))
        elif not d+box>=cutoff:
            raise ValueError('ambiguous cutoff')
    a,p,b = R(21)/4,2*R.pi(),R(1)/2
    def channel(x,y):
        value = sum(n*(p*j*x).cos()*(-p*y*(d-a)).exp() for d,j,n in atoms)
        tail = mass(b)*(-p*(y-b)*(cutoff-a)).exp()
        return y.sqrt()*value,y.sqrt()*tail
    u,e = channel(R(1)/4,R(3)/4)
    v,f = channel(-R(2)/5,R(6)/5)
    if not abs(u-v)>e+f:
        raise ArithmeticError('extension unresolved')
    return len(atoms)-3,u-v,e+f


if __name__=='__main__':
    for spin in (0,1):
        packet = json.loads((ROOT/f'angular-{spin}.json').read_text())
        if packet['fixed'][1]!=spin:
            raise ValueError('wrong first spin')
        print(verify(packet,MODES),flush=True)
        for cutoff in (R(1025)/16,24):
            count,residual,tail = extension(packet,cutoff)
            print(count,residual.str(12),tail.str(12),flush=True)
