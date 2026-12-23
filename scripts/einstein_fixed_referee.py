"""Run with python-flint 0.9.0 and assertions enabled. Both integrations use
the same analytical dual-primary error. All temperatures use q=exp(-2*pi*z).
"""
if not __debug__:
    raise RuntimeError('Enable assertions')
from flint import acb, arb, ctx
ctx.prec = 144
k, A, d, n = 2*arb.pi(), arb(21)/8, arb(1)/19, 948
I = acb(0,1)
def V(z):
    return (k*A*z).exp()*(1-(-k*z).exp())
rho = (-k*arb(3)/2*(8-2*A)).exp()
assert 2*rho < 1
M = (2*V(arb(2))**2-V(arb(1)/2)**2)/(1-2*rho)
scale = k*A/d
def project(r):
    r = arb(r)
    s,t = d/(d*d+arb(1)/4), r/(r*r+arb(1)/4)
    assert 1/s > arb(1)/2 and 1/t > arb(1)/2
    err = (-scale).exp()*(V(1/s)*V(1/t)+M)/(d*r*s*t).sqrt()
    def f(x,analytic):
        a,b = d-I*x,r+I*x
        if not (a.real>0 and b.real>0):
            return acb(arb('nan'))
        return ((k*A/a-scale-I*k*n*x).exp()*(1-(-k/a).exp())*V(1/b)
                /a.sqrt(analytic=analytic)/b.sqrt(analytic=analytic))
    tol=arb(2)**-65
    q = 2*acb.integral(f,0,arb(1)/2,abs_tol=tol,rel_tol=tol).real
    print(r, 'scaled vacuum', q, 'scaled error <=',err)
    return q,err
a,e = project(arb(27)/2)
b,g = project(10)
ratio = (-k*arb(7)/48).exp()
lower = (a-e-ratio*(b+g))*(scale+k*d*n).exp()
print('ratio',ratio,'lower bound',lower)
assert lower > 12525*10**265
def boxes(r, check):
    r=arb(r)
    L=arb(1)/64
    m=2048
    h=L/m
    total=arb(0)
    for j in range(m):
        x=arb(2*j+1,1)*h/2
        z,w=d-I*x,r+I*x
        D=d*d+x*x
        phase=acb(k*A*d/D-scale,k*x*(A/D-n))
        total+=(phase.exp()*(1-(-k/z).exp())*V(1/w)/z.sqrt()/w.sqrt()).real
    tail=4*(k*A*d/(d*d+L*L)-scale+k*A/r).exp()/(d*r).sqrt()
    q=2*h*total+arb(0,tail)
    print('box enclosure',q,'tail',tail)
    assert q.contains(check)
    return q
bound=(boxes(arb(27)/2,a)-e-ratio*(boxes(10,b)+g))*(scale+k*d*n).exp()
print('enclosure of lower bound',bound)
assert bound>12*10**268
R, S, T = arb(27)/2, arb(10), arb(1)/24
def weight(v):
    return (-k*(R+d)*v).exp()-ratio*(-k*(S+d)*v).exp()
assert 0 < weight(0) < 1
assert 0 < weight(T/2) < 1
assert weight(T).contains(0)
assert weight(2*T) < 0
# Escaping unit atom at fixed spin with v=m. |weight| <= ratio exp(-k(S+d)m).
for m in [1,10,100]:
    assert abs(weight(m)) < (-k*S*m).exp()
    assert weight(m)<0
print("kernel controls passed")
