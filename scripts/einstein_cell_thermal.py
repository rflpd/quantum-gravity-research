"""E120. A joint thermal budget for the band and observed intervals."""
import json
from flint import arb as R, ctx
from einstein_band import functional, positive_interval
from einstein_cell_cost import CELLS, tables, direct, bound


class Thermal:
    def __init__(self,n=4096):
        self.weights=json.loads(CELLS.with_name('cell-thermal.json').read_text())
        with ctx.workdps(1120):
            h,v=functional(100)
            g,p=R(11)/4,2*R.pi()
            assert v<0 and h(g)>0 and h(4)>0
            assert positive_interval(p*h-h.derivative(),g,R(4))
            assert -v*(8*p).exp()/h(g)<R('2.381e20')
            def floor(t):
                return (h(t)/h(g)*(-p*(t-g)).exp()).lower()
            self.h3=floor(R(3))
            self.right=[floor(3+R(i+1)/20) for i in range(20)]
            self.band=[floor(g+R(i+1)/(4*n)) for i in range(n)]
            assert min(self.right+self.band)>0

    def cell_rates(self,table,y):
        return [R(0)]+[(-y[3*i+j]*direct(table,i,j)/h).upper()
                       for i,h in enumerate(self.right) for j in range(3)]

    def rate(self,p,err):
        # The scalar u(z) lies below its chord. The same decreasing
        # thermal floor at the linear right endpoint covers all spins.
        n=len(self.band)
        d=p.derivative()
        r=R(1)/n
        top=R(0)
        for i,h in enumerate(self.band):
            z=R(2*i+1)/n-1
            v=p(z)+R(0,err+r*abs(d(R(z,r))))
            top=max(top,(v/h).upper())
        return top


if __name__=='__main__':
    ctx.dps=220
    data=tables()
    thermal=Thermal()
    targets={'3/fixed':'2.307e25','3/free':'2.248e25','4/fixed':'8.32e28',
             '4/free':'6.88e28','6/free':'3.37e31'}
    assert thermal.weights.keys()==targets.keys()
    for key in thermal.weights:
        a,mode=key.split('/')
        assert bound(data,int(a),mode,thermal)>R(targets[key])
