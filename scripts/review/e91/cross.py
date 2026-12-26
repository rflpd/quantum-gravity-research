# Independent consistency check, s=1/y in [0,25].
from flint import arb as R,ctx
from time import process_time
ctx.prec=1800
N=2600
sqr=R(273).sqrt()
def z(n):
    return R(n).zeta() if n<1600 else R(1,3*R(2)**(-n))
# a_n = c_n Gamma(n+1/2) / pi^(n+1/2)
a=[None]
r=(17+sqr)/4
w=(17-sqr)/4
for n in range(1,N+1):
    a.append((((R(21)/2)**n+(R(13)/2)**n)*z(2*n)-2*(r**n+w**n))/(n*z(2*n+1)))
J=R(0)
for n in range(1,221):
    b=2*n+1
    J-=a[n]*2*n*(4*n*n-1)*(z(b)-1-R(2)**(-b)-R(3)**(-b))
print('extension d>=4',J.str(35))
ctx.prec=9900
for d in range(1,4):
    x=R.pi()*25*d*d
    P=[x.sqrt().erf()]
    term=2*(-x).exp()*5*d
    for m in range(1,N+4):
        P.append(P[-1]-term)
        term*=2*x/(2*m+1)
    ctx.prec=1800
    U=R(0)
    for n in range(1,N+1):
        u=2*n+1
        U+=a[n]*u*(-12*P[n+1]+9*(u+2)*P[n+2]-(u+2)*(u+4)*P[n+3])/R(d)**u
    J+=U
    print(d,U.str(35),U.rad().str(8))
    ctx.prec=9900
ctx.prec=1800
x=25*R.pi()
g=10*(-x).exp()
f=5+g
fp=R(5)/2+g*(R(1)/2-x)
fpp=R(5)/4+g*(R(1)/4-2*x+x*x)
theta=6*(8*(f-1)*fpp-4*fp**2-f**2+2*f-1)
print('theta',theta.str(60))
print('check',(J+theta).str(356))
print('cpu',process_time())
# Independent truncation allowances, see verdict.
omitted=(
    3*10*15000*36*R(825)**(N+1)/R(N+1).fac()
    + 2*48*221**2*(R(66)/100)**221 / (1-R(70)/100)
    + 2*68*30**3*18*R(-250).exp()/10
    + R('1e-105')
)
C=J+theta+R(0,omitted)
print('total truncation allowance',omitted.str(6))
print('check with tails',C.str(365))
with open('corrected.log') as file:
    original=next(R(line.split(' ',1)[1].strip()) for line in file if line.startswith('certified '))
assert original.contains(C)
print('inside first enclosure')
