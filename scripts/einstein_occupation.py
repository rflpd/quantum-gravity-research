"""E122. Force primary mass strictly inside a prescribed open interval."""
from flint import arb as R, arb_poly as Poly, ctx
from einstein_band import interpolate,nodes


def occupation(a,b,order=60,edge=False):
    with ctx.workdps(10*order+160):
        a,b=R(a),R(b)
        other=[R(x) for x in nodes(order)[1:]]
        assert len(other)==order//2-2 and R(11)/4<=a<b<other[0]
        roots=[a,b]
        if edge:
            assert a>R(11)/4
            roots.insert(0,R(11)/4)
        f,v=interpolate(roots+other,other)
        if not v>0:
            print('vacuum test failed',v.str(12))
            return None
        # z in [-1,1]. Normalize by the vacuum, bound the largest
        # possible negative contribution of one primary on [a,b].
        p=2*R.pi()
        m,d=(a+b)/2,(b-a)/2
        poly=f(Poly([m,d]))*(-1/v)
        with ctx.workdps(150):
            n=1024
            r=R(1)/n
            maxima=[]
            for i in range(n):
                z=R(R(2*i+1)/n-1,r)
                maxima.append((poly(z)*(-p*(m+d*z+R(21)/4)).exp()).upper())
            top=max(maxima)
            assert top>0
            count=(1/top).lower()
            print(order,a.str(5),b.str(5),'minimum',count.str(12),flush=True)
            return count


def sharpen():
    """Replay the E122 referee improvement with the lead interpolation."""
    with ctx.workdps(1160):
        g,a,b=R(11)/4,R(94)/25,R(237)/50
        other=[R(x) for x in nodes(100)[1:]]
        assert len(other)==48 and b<other[0]
        f,v=interpolate([g,a,b]+other,other)
        p=2*R.pi()
        # Bracket the referee's critical point independently. Prove
        # the sign on both exterior intervals by positive coefficients.
        from einstein_band import positive_interval
        l=R('3.8733379850593501972435039727886953279123469370550')
        lo,hi=l-R('1e-48'),l+R('1e-48')
        d=f.derivative()-p*f
        assert v>0 and a<lo<hi<b
        assert positive_interval(-d,a,lo) and positive_interval(d,hi,b)
        z=lo.union(hi)
        cost=-f(z)*(-p*(z+R(21)/4)).exp()
        assert cost>0
        count=v/cost
        floor=386092497315645051420887
        print('critical interval bound',count.str(35))
        assert floor<count<floor+1
        return floor+1


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for a,b,target in [('2.75','3.95','1.32e20'),('2.8','4','2.05e20'),
                       ('3','4.3','2.55e20'),('3','4.5','3.38e21')]:
        assert occupation(a,b)>R(target)
    assert occupation('3.75','4.75',100,True)>R('4.81e23')
    assert occupation('3.76','4.74',100,True)>R('3.83e23')
    print('integer minimum',sharpen())
