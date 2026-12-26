from flint import arb,ctx
from math import factorial
from time import process_time
ctx.prec=160
pi=arb.pi()
p=2*pi
a=arb(34)/25
b=arb(36)/25
h=arb(2)/25
q=(-h*p*11/4).exp()
N=100
# L^2/p^2 and D^2/p^2 have sum 17 and product 4.
s,t=2,17
c=[]
for n in range(1,N+1):
    c.append(p**n*factorial(n-1)*((21**n+13**n)*arb(2*n).zeta()-2*t)
             /factorial(2*n)/arb(2*n+1).zeta())
    assert c[-1]>0
    s,t=t,17*t-4*s
def bounds(y):
    u=sum(v/y**n for n,v in enumerate(c,1))
    z=21*p/y
    tail=4*z**(N+1)*factorial(N)/factorial(2*N+2)/(1-z/(4*(N+1)))
    r=(-pi*y).exp()
    theta=24*r/(1-r)
    return u,u+tail+theta
upper=2*bounds(arb(4))[1]
assert upper < arb(3209986)/1000
print('R(4) upper',upper)
m=128
grid=[bounds(a+h*i/m) for i in range(2*m+1)]
results=[]
for i in range(m):
    x=a+h*i/m
    diff=grid[i+m][0]/grid[i][1]-q
    assert diff>0
    lb=(x+h).sqrt()*grid[i+1][0]*diff
    assert lb>222992521
    results.append(lb)
print('minimum cell bound',min(results))
print('CPU seconds',process_time())
