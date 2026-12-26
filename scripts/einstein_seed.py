"""E50 scalar seeds. Use response coefficients already enclosed for E38."""
import json
import sys
from einstein_repair import basis
from flint import arb as R, arb_mat as M, ctx
from einstein_anchor import DATA,contrast
from modular_integer_verify import norm

N = 225
NAMES = ['threshold','edge0','edge1','edge2']+[str(i) for i in range(12,25)]


def bins(n,left=6,right=9):
    """Exact basis integrals against du/u on n equal bins."""
    if not (n>0 and 6<=left<right<=9):
        raise ValueError('seed support')
    def col(i):
        lo = (R(left)+R(i)*(right-left)/n)/9
        hi = (R(left)+R(i+1)*(right-left)/n)/9
        return [(hi/lo).log(),2*(hi.sqrt()-lo.sqrt())]+[(hi**k-lo**k)/k for k in range(1,N)]
    return M([col(i) for i in range(n)]).transpose()


def fixed():
    g = R(11)/36
    return M(N+1,1,[1,g.sqrt()]+[g**k for k in range(1,N)])*R('166e18')


def setup(data,names,intervals,eps):
    V = M([[R(x) for x in data[k][1]] for k in names])
    A = V*intervals
    b = M(len(names),1,[R(data[k][0])-6*int(k=='threshold') for k in names])+V*fixed()
    for i in range(len(names)):
        b[i,0] += R(0,eps*R('2e20'))
        for j in range(A.ncols()):
            A[i,j] += R(0,eps)
    return A,b


def enclose(A,b):
    """Certify the unique solution of Ax=b for every enclosed system."""
    C = A.mid().inv().mid()
    n = A.nrows()
    I = M(n,n)
    for i in range(n):
        I[i,i] = 1
    z = (C*b.mid()).mid()
    q = norm(I-C*A)
    if not q<1:
        raise ArithmeticError('inverse',q.str(6))
    e = norm(C*(b-A*z))/(1-q)
    return M(n,1,[v+R(0,e.upper()) for v in z.entries()]),q,e


def exact(validation):
    ctx.dps = 245
    data = json.loads(DATA.read_text())
    A,b = setup(data,NAMES,bins(17),R('1e-85'))
    target = M(17,1,[0]+[R('1e24')]*3+[R('1e24')/(k+1) for k in range(12,25)])
    w,q,e = enclose(A,target-b)
    assert q<R('5e-25') and e<R('2e25') and norm(w)<R('5e50')
    G,d = setup(validation,['10','11'],bins(17),R('1e-70'))
    # Preserve cancellations by expressing the holdouts in the fitted rows.
    C = G.mid()*A.mid().inv()
    held = d+C*(target-b)+(G-C*A)*w
    print('17 bins, inverse defect, coefficient error',q.str(8),e.str(8))
    return w,dict(zip(['10','11']+NAMES,held.entries()+target.entries(),strict=True))


def seed():
    # Values in 10^22 units. Use the largest threshold coefficient as pivot.
    heights = [876,82226,55496,82226,82226,82226,82226,-82226,
               -82226,-82226,-82226,82226,82226,-50177,-82226,-82226]
    w = M(16,1,[R(h)*10**22 for h in heights])
    data = json.loads(DATA.read_text())
    A,b = setup(data,NAMES,bins(16),R('1e-27'))
    H,z = setup(data,['threshold'],bins(16),R('1e-50'))
    pivot = max(range(16),key=lambda i:abs(H[0,i]))
    w[pivot,0] = -(z[0,0]+sum(H[0,i]*w[i,0] for i in range(16) if i!=pivot))/H[0,pivot]
    assert pivot==0 and H[0,0]>0
    y = (b+A*w).entries()
    return pivot,w,dict(zip(NAMES,y,strict=True))


def challenge(kind):
    from flint import arb_poly as P
    if kind==16:
        w = P([1,-1])**7
        start = 12
    elif kind==17:
        q = P([14304,-568739,2018845,-2461638,1000000])*R('1e-6')
        w = q*q*P([1,-1])
        start = 10
    else:
        raise ValueError('unknown seed')
    v = (-6*R.pi()).exp()
    a = {i:x for i,x in enumerate(w,start)}
    g = {i:x*v**(19-i)*(R(19)/i).sqrt() for i,x in a.items()}
    g[20] = -sum(g.values())
    a[20] = g[20]*v*(R(20)/19).sqrt()
    assert a[20]>0
    return a,g


def density(table,w):
    from flint import arb_poly as P
    offset = w[0,0]-R(table['reference'])
    assert abs(offset)<1 and norm(w)<R('1e27')
    # Shift sqrt(t) to the unit interval, bounding negative terms separately.
    s = P([R(6).sqrt(),3-R(6).sqrt()])
    def shift(col):
        c = [R(row[col]) for row in table['rows'][0]]
        return P([0,c[0]]+[c[i//2] if i%2==0 else 0 for i in range(2,2*N)])(s)
    main,slope = shift(0),shift(1)
    lower = (main[0]+sum(min(R(0),v.lower()) for v in main.coeffs()[1:])-
             abs(offset)*sum(abs(v) for v in slope.coeffs())-norm(w)-2)
    assert lower>R('2e30')
    signs = []
    for j,row in enumerate(table['rows']):
        vals = basis(j,R(16)/5,N)
        def dot(i):
            return sum(R(c[i])*x for c,x in zip(row,vals,strict=True))+R(0,1)
        signs.append(dot(0)+offset*dot(1))
    assert max(signs)<-R('2e24')
    print('anchor lower and outside values',lower.str(8),[x.str(8) for x in signs])
    return lower,signs


def tails():
    # Separate the band-band, band-seed and exterior-seed remainders.
    for product,upper in [(9,-287),(27,-180),(81,-73)]:
        z = 16*R.pi()**2*product
        err = 1000*z**N/R(2*N).fac()/(1-z/((2*N+1)*(2*N+2)))
        assert err<R(10)**upper
    sol = 2*R('1e45')*(R('1e-180')+8*R('1e-287')*R('1e72'))
    assert sol<R('1e-133')
    for y in (10,12):
        rate = 2*R.pi()*y
        h = 16*R.pi()**2*9
        err = 1000*(3*rate).exp()*R(N-1).fac()*(h/rate)**N/R(2*N).fac()
        err /= 1-h/(900*rate)
        budget = R('1e-70') if y==10 else R('1e-85')
        assert err<R('1e-150')
        assert ((-3*rate).exp()+R('1e-100')+err*(1+8*R('1e72'))+
                R('1e21')*sol)<budget


def verify(angular=False):
    ctx.dps = 265
    table = json.loads(DATA.with_name('seed.json').read_text())
    tails()
    _,w,y = seed()
    density(table,w)
    _,z = exact(table['validation'])
    for kind,row in [(16,y),(17,z)]:
        assert all(row['edge'+str(i)]>0 for i in range(3))
        early = [sum(x*row[i] for i,x in contrast(12,k).items()) for k in (1,3,5)]
        assert min(early)>0
        a,g = challenge(kind)
        test = sum(x*row[str(i)] for i,x in a.items())
        assert test<-R('3e15')
        print(kind,'initial', [x.str(8) for x in early],'challenge',test.str(10))
        if angular:
            from einstein_angles import eliminate
            from einstein_wide import tail
            ctx.dps = 260
            cost = eliminate(custom=(20,3,g))
            budget = 10*cost*(6*R.pi()*19).exp()*tail(1/(20+R(842)/1031))
            print('angular norm, budget',cost.str(10),budget.str(10))
            assert cost<R('2.1e73') and budget<R('3.5e-25') and budget<-test


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify('--angular' in sys.argv)
