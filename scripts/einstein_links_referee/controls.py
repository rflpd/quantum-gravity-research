from pathlib import Path
exec(Path(__file__).with_name('certify.py').read_text().split('\nval=R(0)\nerr=R(0)\nfor j')[0])
from flint import acb as C
assert 2*sum(map(abs,W))<R('1e23')
assert len(edges)==299 and edges[-1]==(12,8,3,1)
# Direct modular images and trigonometric values at both ends.
def direct(j):
    G=[R(0)]*13
    for e,(i,k,c,d) in enumerate(edges):
        a=pow(d,-1,c)
        b=(a*d-1)//c
        assert a*d-b*c==1
        tau=C(E[2*e][2],Y[i])
        assert (c*tau+d).real>0
        image=(a*tau+b)/(c*tau+d)
        assert image.imag.overlaps(Y[k]) and image.real.overlaps(E[2*e+1][2])
        G[i]+=W[e]*(T*j*tau.real).cos()
        G[k]-=W[e]*(T*j*image.real).cos()
    if j<23:
        assert all(g.contains(0) for g in G)
    else:
        assert all((G[i]*Y[i].sqrt()*(-T*j*Y[i]).exp()).overlaps(F[j][i]) for i in I)
    return G
for j in range(23):direct(j)
report('low modes, omitted constant and geometry pass')
# Convolution counts, including threshold and saturation.
cdf={}
for q in range(1,6):
    dist=[1]
    for _ in range(q*q):
        nxt=[0]*(len(dist)+q-1)
        for l,u in enumerate(dist):
            for d in range(q):nxt[l+d]+=u
        dist=nxt
    for t in range(-1,len(dist)+1):
        cdf[q,t]=R(sum(dist[:t+1]))/sum(dist)
        assert prob(q,t).overlaps(cdf[q,t])
report('CDF pass')
for j,m in [(23,0),(32,1),(66,5),(253,4),(370,17),(419,19)]:
    G=direct(j)
    n=32+8*isqrt(2**j.bit_length())+m*m
    v,r=block(j,m,n)
    vv=R(0)
    rr=R(0)
    weights=R(0)
    for l in range(n):
        t,w=R.legendre_p_root(n,l,weight=True)
        s=m+(1+t)/2
        assert s>m and s<m+1 and w>0
        weights+=w/2
        X=(j+s*s).sqrt()
        K=sum(g*y.sqrt()*(-T*y*(j+2*s*s)).exp() for g,y in zip(G,Y))
        D=C(0)
        for q in range(1,6):
            if q**4>j+m*m:continue
            P=cdf[q,min(j+m*m-q**4,q*q*(q-1))]
            for h in range(q):
                if gcd(h,q)>1:continue
                phase=C(0,-T*pow(h,-1,q)/q).exp()
                def H(u):return (A*u/q).cosh()-phase*(B*u/q).cosh()
                D+=P/q*C(0,-T*j*h/q).exp()*H(X)*H(s).conjugate()
        assert D.imag.contains(0)
        vv+=2*K*4*(w/2)*D.real/X
        rr+=4*abs(K)
    assert weights.contains(1) and vv.overlaps(v) and rr.overlaps(r)
    report('literal block pass',j,m,n)
