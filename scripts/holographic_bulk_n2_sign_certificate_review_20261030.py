#!/usr/bin/env python3
"""Outward-interval local fold chart constants; no integral/sign claim."""
import json
import math
import mpmath as mp

mp.iv.dps = 45
iv = mp.iv

class Jet:
    def __init__(self, v, g=None, h=None):
        self.v = v if hasattr(v, '_mpi_') else iv.mpf(v)
        self.g = g if g is not None else [iv.mpf(0) for _ in range(3)]
        self.h = h if h is not None else [[iv.mpf(0) for _ in range(3)] for _ in range(3)]
    @staticmethod
    def variable(v, i):
        g = [iv.mpf(int(j == i)) for j in range(3)]
        return Jet(v, g)
    def __add__(self, other):
        b = other if isinstance(other, Jet) else Jet(other)
        return Jet(self.v+b.v, [self.g[i]+b.g[i] for i in range(3)],
                   [[self.h[i][j]+b.h[i][j] for j in range(3)] for i in range(3)])
    __radd__ = __add__
    def __neg__(self):
        return Jet(-self.v, [-x for x in self.g], [[-x for x in row] for row in self.h])
    def __sub__(self, b): return self+-asjet(b)
    def __rsub__(self, b): return asjet(b)+-self
    def __mul__(self, other):
        b = asjet(other)
        return Jet(self.v*b.v, [self.g[i]*b.v+self.v*b.g[i] for i in range(3)],
             [[self.h[i][j]*b.v+self.g[i]*b.g[j]+self.g[j]*b.g[i]+self.v*b.h[i][j]
               for j in range(3)] for i in range(3)])
    __rmul__ = __mul__
    def unary(self, f, df, ddf):
        return Jet(f(self.v), [df(self.v)*x for x in self.g],
             [[df(self.v)*self.h[i][j]+ddf(self.v)*self.g[i]*self.g[j]
               for j in range(3)] for i in range(3)])
    def inv(self): return self.unary(lambda x:1/x, lambda x:-1/x**2, lambda x:2/x**3)
    def sqrt(self): return self.unary(iv.sqrt, lambda x:1/(2*iv.sqrt(x)), lambda x:-1/(4*x*iv.sqrt(x)))
    def __truediv__(self, b): return self*asjet(b).inv()
    def __rtruediv__(self, b): return asjet(b)*self.inv()

def asjet(x): return x if isinstance(x, Jet) else Jet(x)
def cmul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cdiv(a,b):
    d=b[0]*b[0]+b[1]*b[1]
    return ((a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d)
def cconj(a): return (a[0],-a[1])
def det(m):
    return sum(m[0][j]*(m[1][(j+1)%3]*m[2][(j+2)%3]-m[1][(j+2)%3]*m[2][(j+1)%3]) for j in range(3))
def inverse(m):
    d=det(m)
    return [[(m[(j+1)%3][(i+1)%3]*m[(j+2)%3][(i+2)%3]-m[(j+1)%3][(i+2)%3]*m[(j+2)%3][(i+1)%3])/d for j in range(3)] for i in range(3)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def quad(u,h): return sum(u[i]*h[i][j]*u[j] for i in range(3) for j in range(3))
def bounds(x):
    return [math.nextafter(float(x.a),-math.inf),math.nextafter(float(x.b),math.inf)]
def upperabs(x):
    a,b=bounds(x); return math.nextafter(max(abs(a),abs(b)),math.inf)

def geometry(values):
    r,x,y=[Jet.variable(v,i) for i,v in enumerate(values)]
    a=iv.sqrt(2)-1
    dr=x*x-y*y-a*a; di=2*x*y
    modulus=(dr*dr+di*di).sqrt()
    sr=((modulus+dr)/2).sqrt(); si=((modulus-dr)/2).sqrt()
    root=(sr,si); z=(x,y)
    h=((x+sr)/2,(y+si)/2)
    quot=cdiv(z,root); hp=((1+quot[0])/2,quot[1]/2)
    root3=cmul(cmul(root,root),root)
    hpp=cdiv((Jet(-a*a/2),Jet(0)),root3)
    b=cdiv(hpp,hp)
    H=1+r*r*(b[0]*b[0]+b[1]*b[1])/4
    U=r*(hp[0]*hp[0]+hp[1]*hp[1]).sqrt()/H
    term=cmul(hp,cconj(b))
    Z=(h[0]-r*r*term[0]/(2*H),h[1]-r*r*term[1]/(2*H))
    k=r*r*(3*a*a)/(4*(dr*dr+di*di))
    return [U,Z[0],Z[1]],k-1

def certificate(radius='0.000001'):
    a=iv.sqrt(2)-1; y0=iv.mpf('0.13')
    p0=[4*y0/iv.sqrt(3),iv.sqrt(a*a-y0*y0),y0]
    E0,k0=geometry(p0)
    rows=[]
    for indices in [(0,1,2),(0,2,1),(1,2,0)]:
        i,j,l=indices
        F0=[E0[i],E0[j],k0]
        M0=[f.g for f in F0]
        rows.append((abs(float(det(M0).mid)),indices,M0))
    _,(i,j,l),M0=max(rows,key=lambda row:row[0])
    midpoint=mp.matrix([[float(v.mid) for v in row] for row in M0])
    pre=midpoint**-1
    A=[[iv.mpf(repr(float(pre[i,j]))) for j in range(3)] for i in range(3)]
    rad=iv.mpf(radius)
    E,k=geometry([p+iv.mpf([-1,1])*rad for p in p0])
    F=[E[i],E[j],k]; M=[f.g for f in F]; Mi=inverse(M)
    u=[Mi[t][2] for t in range(3)]
    correction=[quad(u,f.h) for f in F]
    acc=[-dot(row,correction) for row in Mi]
    wss=quad(u,E[l].h)+dot(E[l].g,acc)
    errors=[[iv.mpf(int(r==s))-dot(A[r],[M[t][s] for t in range(3)]) for s in range(3)] for r in range(3)]
    eta=max(upperabs(sum(abs(v) for v in row)) for row in errors)
    anorm=max(upperabs(sum(abs(v) for v in row)) for row in A)
    rr=p0[0]+iv.mpf([-1,1])*rad
    yy=p0[2]+iv.mpf([-1,1])*rad
    tt=5*rr-1
    cutoff=1-10*tt**3+15*tt**4-6*tt**5
    cutoff_r=-150*tt**2*(1-tt)**2
    zlower=1-iv.exp(-5)
    tau=25*iv.exp(-25*rr)*(25*cutoff-cutoff_r)/zlower
    gap=(iv.exp(iv.mpf('.5'))-1)/(2*(iv.exp(iv.mpf('.5'))+1))
    tc=(yy-gap)/gap
    cap=1/(1+iv.exp(-(1/(1-tc)-1/tc)))
    density_per_mass=iv.sqrt(2*iv.pi)*tau/iv.sqrt(rr)*cap/(2*iv.pi*iv.mpf('.16')**2)**2
    return dict(source_center=[bounds(x) for x in p0],source_radius=radius,
       projected_target_indices=[i,j],remaining_target_index=l,
       target_center=[bounds(E0[i].v),bounds(E0[j].v),bounds(k0.v)],
       determinant=bounds(det(M)),W_ss=bounds(wss),contraction_bound=eta,
       inverse_preconditioner_norm=anorm,
       sufficient_q_halfwidth=float(radius)*(1-eta)/(2*anorm),
       tau_using_normalization_lower_bound=bounds(tau),
       actual_cap=bounds(cap),effective_label_density_per_center_mass=bounds(density_per_mass),
       scope='Interval derivative bounds on one original-source box; no global preimage exclusion or sign certificate.')

if __name__=='__main__':
    rows=[certificate(r) for r in ['0.000001','0.00001','0.0001']]
    chosen=rows[1]
    assert chosen['determinant'][1] < -22
    assert chosen['W_ss'][0] > .03
    assert chosen['contraction_bound'] < .05
    assert chosen['inverse_preconditioner_norm'] < 1.55
    assert chosen['effective_label_density_per_center_mass'][1] < 1.5e-5
    print(json.dumps(dict(chosen_box_checks_pass=True,rows=rows),indent=2))
