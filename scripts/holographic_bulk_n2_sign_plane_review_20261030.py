#!/usr/bin/env python3
"""Interval verification of the exact original-label n=2 sign plane."""
import json
from mpmath import iv

iv.dps=60

def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def div(z,w):
    d=w[0]**2+w[1]**2
    return ((z[0]*w[0]+z[1]*w[1])/d,(z[1]*w[0]-z[0]*w[1])/d)
def norm(z): return z[0]**2+z[1]**2
def scale(z,c): return (c*z[0],c*z[1])
def P(z): return [1+norm(z),2*z[0],2*z[1],1-norm(z)]
def dot(n,x): return -n[0]*x[0]+sum(n[j]*x[j] for j in (1,2,3))

def normal():
    a=iv.sqrt(2)-1; y=iv.mpf('0.13'); x=iv.sqrt(a*a-y*y)
    s=(iv.sqrt(y*(a-y)),iv.sqrt(y*(a+y)))
    h=((x+s[0])/2,(y+s[1])/2); p=div(h,s)
    dh=scale(mul(h,s),-1); ell=x-s[0]
    dp0=2*(h[0]*dh[0]+h[1]*dh[1])
    dp=[dp0,2*dh[0],2*dh[1],-dp0]
    den=4*a*y*iv.sqrt(norm(p))
    n=[(ell*q-dq)/den for q,dq in zip(P(h),dp)]
    return n

def coefficients(x,y):
    a=iv.sqrt(2)-1; n=normal()
    # Upper-bank root: Im sqrt(zeta^2-a^2)>0, Re=root determined by xy.
    dr=x*x-y*y-a*a; di=2*x*y
    modulus=iv.sqrt(dr*dr+di*di)
    si=iv.sqrt((modulus-dr)/2); sr=x*y/si
    s=(sr,si); z=(x,y); h=((x+sr)/2,(y+si)/2)
    p=div(h,s)
    b0=div((iv.mpf(1),iv.mpf(0)),s)
    b1=div(z,mul(s,s)); b=(b0[0]-b1[0],b0[1]-b1[1])
    k=scale(mul(mul(h,h),h),4/(a*a))
    A=dot(n,P(h)); B=norm(b)*dot(n,P(k))/4
    return A,B,h,k,p,b

def box(xlo,xhi,ylo,yhi,rlo,rhi):
    x=iv.mpf([xlo,xhi]);y=iv.mpf([ylo,yhi]);r=iv.mpf([rlo,rhi])
    A,B,*_=coefficients(x,y); value=A+r*r*B
    status='positive' if value.a>0 else 'negative' if value.b<0 else 'unresolved'
    return dict(box=[xlo,xhi,ylo,yhi,rlo,rhi],A=str(A),B=str(B),numerator=str(value),status=status)

def checks():
    n=normal(); a=iv.sqrt(2)-1;y0=iv.mpf('.13');x0=iv.sqrt(a*a-y0*y0)
    A,B,*_=coefficients(x0,y0)
    # One source label, checked at several radii: both formulations agree.
    x=iv.mpf('.2');y=iv.mpf('.5');r=iv.mpf('.08')
    aa,bb,h,k,p,b=coefficients(x,y); H=1+r*r*norm(b)/4
    U=r*iv.sqrt(norm(p))/H; term=mul(p,(b[0],-b[1]))
    Z=(h[0]-r*r*term[0]/(2*H),h[1]-r*r*term[1]/(2*H))
    target=[(1+U*U+norm(Z))/(2*U),Z[0]/U,Z[1]/U,(1-U*U-norm(Z))/(2*U)]
    residual=dot(n,target)-(aa+r*r*bb)/(2*r*iv.sqrt(norm(p)))
    assert dot(n,n).a<=1<=dot(n,n).b
    assert A.a<=0<=A.b and B.a<=0<=B.b
    assert residual.a<=0<=residual.b
    unresolved=[box('.599','.601','.299','.301','.02','.20'),
                box('.599','.601','.299','.301','.36','.4')]
    samples=[box('.199','.201','.499','.501','0','.4'),
             box('-.001','.001','.129','.131','.02','.4'),
             box('.5999','.6001','.2999','.3001','.02','.20'),
             box('.5999','.6001','.2999','.3001','.36','.4')]
    assert [q['status'] for q in samples]==['positive','negative','positive','negative']
    return dict(normal=[str(v) for v in n],minkowski_norm=str(dot(n,n)),
                witness_A=str(A),witness_B=str(B),identity_residual=str(residual),
                certified_boxes=samples,unresolved_larger_boxes=unresolved,
                scope='Actual-label sign boxes and exact algebra checks; no weighted negative-integral bound.')

if __name__=='__main__':
    print(json.dumps(checks(),indent=2))
