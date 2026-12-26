"""E85. Optional weight discovery. Run einstein_middle.py for the proof."""
import json
from pathlib import Path
import sys
from flint import arb as R,arb_mat as M,ctx

from einstein_middle import phase,points


def chebyshev(x,n):
    a,b=R(1),x
    for _ in range(n):
        yield a
        a,b=b,2*x*b-a


def generate(n,odd):
    p=2*R.pi()
    def feature(x,y):
        scale=y.sqrt()*(-p*y*R(23)/8).exp()
        return [scale*phase(x,j,odd)*k for j in range(int(odd),3)
                for k in chebyshev((4*y-5)/3,n)]
    a=M([[b-c for b,c in zip(feature(x,y),feature(u,v),strict=True)]
         for x,y,u,v in points()])
    target=list(chebyshev(-R(5)/3,n))
    rhs=M([[target[i%n] if k==i//n else 0 for k in range(3-odd)]
           for i in range(n*(3-odd))])
    w=a*(a.transpose()*a).solve(rhs)
    return [[z.mid().str(115,radius=False) for z in r] for r in w.tolist()]


if __name__=='__main__':
    ctx.dps=600
    even,odd=generate(23,False),generate(23,True)
    with Path(sys.argv[1]).open('x') as out:
        out.write('[\n'+',\n'.join(json.dumps(a+b) for a,b in zip(even,odd,strict=True))+'\n]\n')
