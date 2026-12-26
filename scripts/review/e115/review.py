"""Independent E115 replay. Run from the workspace root with the supplied flint path."""
import json,math
from flint import arb as R, arb_poly as P, ctx
ctx.prec=512
def read(name):
    with open('data/derived/einstein/spin-'+name+'.json') as file:
        return json.load(file)
rows=read('12-24')['rows'] | read('points')['rows']
h=166000000000000000000
M=1028000000000000000000
def test(w):
    a={s:R(v) for s,v in w['points'].items()}
    assert all(v>0 for v in a.values())
    for key,val in w['weights'].items():
        i=int(key)
        assert 0<=i<=12 and R(val)>0
        for j in range(13-i):
            s=str(12+i+j)
            a[s]=a.get(s,R(0))+R(val)*((-1)**j*math.comb(12-i,j))
    a['threshold']=R(w['mult'])
    # The same moment row enters several tests. Combine its multipliers first.
    err=sum(abs(v) for v in a.values())*R('1e-27')
    raw=sum(v*R(rows[s]['raw']) for s,v in a.items())-6*a['threshold']
    tip=sum(v*R(rows[s]['tip']) for s,v in a.items())
    polys=[]
    for k in range(3):
        c=P([])
        for s,v in a.items():
            b=rows[s]['spins'][k]
            assert len(b)==225
            c+=P(list(map(R,b)))*v
        # Variable t is sqrt(u/9) for k=0, u/9 otherwise. Threshold shift is constant.
        if k==0:
            p=c(P([0,0,1])) + P([-c[0]-a["threshold"],c[0]])
        else:
            x=P([0,R(9)/k])
            last,now=P([1]),x
            p=last*(c[0]+(0,2,4)[k]*a["threshold"])+now*(c[1]/now(R(1)))
            for i in range(2,225):
                last,now=now,2*x*now-last
                p+=now*(c[i]/now(R(1)))
        polys.append(p)
    return raw,tip,polys,err
def coord(u,k):
    x=R(u)/9
    return x if k else x.sqrt()

def cover(p,k,lo,hi,cap,absolute):
    l,r=coord(lo,k),coord(hi,k)
    def good(v):
        return (abs(v) if absolute else v)<cap
    leaves=0
    for j in range(32):
        # Map [-1,1] onto the j-th closed subinterval of the normalized axis.
        mid=l+(r-l)*(2*j+1)/64
        q=p(P([mid,(r-l)/64]))
        d=q.derivative()
        todo=[(R(0),R(1),0)]
        while todo:
            m,h,depth=todo.pop()
            box=m+R(0,h)
            # A derivative excluding zero places both extrema at endpoints.
            if good(q(box)) or (not d(box).contains(0) and good(q(m-h)) and good(q(m+h))):
                leaves+=1
                continue
            if depth>30 or not good(q(m)):
                raise ArithmeticError(k,mid+m*(r-l)/64,q(m),depth)
            todo.extend((m+s*h/2,h/2,depth+1) for s in (-1,1))
    return leaves

for n,w in enumerate(read('witness')):
    raw,tip,polys,err=test(w)
    print(n+1,'raw',raw.str(17),'tip',tip.str(12),'error',err.str(10))
    B=R('1.005')
    for k,p in enumerate(polys):
        print('outside',k,cover(p,k,6,9,B-err,True))
    if n==0:
        v=polys[1](coord(R(1911)/256,1))
        print('k=1 at u=1911/256', v.str(16))
        assert v-err>R('1.002')
        low=polys[0](coord(2.75,0))+err
        upper=raw+err+h*low
    else:
        low=R(3)
        assert tip+err<low
        for k,p in enumerate(polys):
            print('inside',k,cover(p,k,2.75,3,low-err,False))
        upper=raw+err+M*low
    print('low cap',low.str(15),'upper',upper.str(16),'B',B.str(9),'TV lower',(-upper/B).str(15))
    bound=(65343,33527)[n]*10**24
    assert upper+B*bound<0
    print('certified TV >',bound)
