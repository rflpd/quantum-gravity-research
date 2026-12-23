"""Krawczyk-style contraction and direct Fourier inequalities for integer data."""
from pathlib import Path
import json
import sys
from flint import arb as R,ctx
from modular_integer_verify import parse,decimal,verify,column
from einstein_correlated import SHORT,LONG,KERNEL,limits


def certify(packet,ks):
    ctx.dps = 820
    if ks not in (SHORT,LONG) or tuple(packet['ks'])!=ks:
        raise ValueError('wrong grid')
    size = 122+3*len(ks)
    pts,r = parse(packet,size)
    box = R(0,r.upper())
    if not all(j>=0 and (not j or n%2==0) and d+box-j>=R(21)/4 for d,j,n in pts):
        raise ValueError('spin, count or support')
    p = 2*R.pi()
    def projected(d,j,n,basis,derivative=False):
        raw = column(d,j,n,basis,derivative)
        # Vacuum descendants are already included in the definition of m_j.
        for k in ks:
            beta = p*k/40
            v = (n*(-beta*(d-R(21)/4)).exp()/(2 if j else 1)
                 if d>7 and j<=2 else R(0))
            raw.extend(v*(-beta if derivative else 1) if s==j else R(0) for s in range(3))
        return raw
    rhs = [R(0)]*122+[-decimal(x) for x in packet['targets']]
    proof = verify(packet,size,projected,rhs)
    ratios = []
    for k in ks:
        centers,e,f = limits(k)
        delta = [sum(n*(-p*k*(d+box-R(21)/4)/40).exp() for d,j,n in pts if j==s)
                 /(2 if s else 1)-centers[s] for s in range(3)]
        ratios.extend(abs(x)/e for x in delta)
        ratios.append(abs(sum(x*y for x,y in zip(delta,KERNEL,strict=True)))/f)
    if not all(x<1 for x in ratios):
        raise ArithmeticError('Fourier band')
    return dict(**proof,bands=len(ratios),max_ratio=max(x.upper() for x in ratios).str(9))


if __name__=='__main__':
    packet = json.loads(Path(sys.argv[1]).read_text())
    print(certify(packet,tuple(packet['ks'])))
