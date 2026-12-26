"""E121. Universal primary count ceiling and a single-cell rejection."""
from flint import arb as R, arb_poly as Poly, ctx
from einstein_band import functional, positive_interval


def ceiling():
    """Only the E15 Laguerre inputs enter this universal calculation."""
    with ctx.workdps(1120):
        g,p=R(11)/4,R.pi()*2
        f,v=functional(100,R(3))
        h,w=functional(100)
        assert f(g)<0 and h(g)>0 and w<0<v
        A,B=-v*(8*p).exp()/f(g),-w*(8*p).exp()/h(g)
        G=h*(1/h(g))-f*(1/f(g))
        # Exact root at g from normalization, before interval evaluation.
        q,rem=divmod(G,Poly([-g,1]))
        assert rem[0].contains(0) and positive_interval(q,g,R(3))
        assert positive_interval(p*G-G.derivative(),R(3),R(4))
        assert G(4)>0 and B>A>0
        print('budget',(B-A).str(14))
        result=[]
        for i in range(20):
            t=3+R(i+1)/20
            cost=G(t)*(-p*(t-g)).exp()
            assert cost>0
            result.append(((B-A)/cost).upper())
        print('cumulative ceilings',*(x.str(8) for x in result))
        assert result[7]<R('1.691e22') and result[8]<R('2.719e22')
        return result


def compare(limits):
    from einstein_cell_control import solve, packets, SCALE, row
    from einstein_cell_cost import direct, tables
    with ctx.workdps(230):
        w=solve()
        table=tables()
        for i,j,floor in [(7,1,'2.38e22'),(8,0,'6.67e22')]:
            base,v=row(table,f'{i}/{j}',packets())
            mass=SCALE*(base+sum(x*y for x,y in zip(w,v)))/direct(table,i,j)
            print(i,j,'mass',mass.str(12),'factor',(mass/limits[i]).str(10))
            assert mass>R(floor)>limits[i]


if __name__=='__main__':
    import sys
    if not __debug__:
        raise RuntimeError('enable assertions')
    values=ceiling()
    if '--universal-only' not in sys.argv:
        compare(values)
