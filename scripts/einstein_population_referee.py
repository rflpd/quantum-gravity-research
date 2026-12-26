"""Isolated replay. Run from project root under Python with python-flint."""
if not __debug__:
    raise RuntimeError('Enable assertions')
import json, math, time
from flint import arb as A, arb_poly as Poly, ctx
ctx.prec=320
start=time.monotonic()
X=Poly([0,1])
one=Poly([1])
tau=2*A.pi()
offset=A(21)/4
N=23
cases=json.load(open("data/derived/einstein/population.json"),parse_float=A)
assert len(cases)==14
T=[one,X]
for m in range(2,N+1):
    T.append(2*X*T[-1]-T[-2])
lag={}
for m in range(N+1):
    for n in range((m+1)%2,N-m+1,2):
        lag[m,n]=Poly([math.comb(n+2*m,n-i)*(-2*tau)**i/math.factorial(i) for i in range(n+1)])

def radius(q):
    return sum(map(abs,q.coeffs()[1:]),A(0)).upper()

def prove(p,a,b,depth=0):
    assert a<=b
    c=(a+b)/2
    q=p(X*((b-a)/2)+c)
    if q[0]>radius(q):return 1
    if q[0]<=0 or depth>90:
        raise ValueError((a,b,c,q[0]))
    return prove(p,a,c,depth+1)+prove(p,c,b,depth+1)

def peak(p,a,b):
    # derivative of -exp(-tau Delta)*P, divided by exp(-tau Delta)
    d=tau*p-p.derivative()
    def val(t):
        return -p(t)*(-tau*(t+offset)).exp()
    def branch(a,b,k):
        h=(b-a)/2
        c=a+h
        q=d(X*h+c)
        r=radius(q)
        if q[0]>r:return val(b)
        if q[0]<-r:return val(a)
        if k>=60:
            err=(abs(q[0])+r)*h*(-tau*(a+offset)).exp()
            return val(c)+A(0,err.upper())
        return branch(a,c,k+1).max(branch(c,b,k+1))
    return branch(a,b,0)

def run(case):
    s=case['spin']
    assert case['signed']==(s!=0)
    lo=case['lower']-offset
    hi=case['cut']-offset
    assert lo<hi<25 and hi>max(A(11)/4,abs(s))
    coeff=iter(map(A,case['coefficients']))
    R={}
    for (m,n),L in lag.items():
        if case['signed'] or m%2==0:
            R[m]=R.get(m,Poly([]))+next(coeff)*L
    assert next(coeff,None) is None
    def spin(j):
        H=[one,Poly([j])]
        for m in range(2,N+1):
            H.append(2*j*H[-1]-X*X*H[-2])
        return sum((H[m]*r for m,r in R.items()),Poly([]))
    V=sum(sign*(-tau*delta).exp()*spin(j)(delta-offset)
          for delta,j,sign in [(0,0,1),(1,1,-1),(1,-1,-1),(2,0,1)])
    assert V>0,V
    vacuum=A(0)
    for l in (0,1):
        for r in (0,1):
            value=direct(case,l+r-offset,l-r)
            assert value.overlaps(spin(l-r)(l+r-offset))
            vacuum+=(-1)**(l+r)*(-tau*(l+r)).exp()*value
    assert vacuum>0 and vacuum.overlaps(V)
    shifted={m:r.left_shift(m)(X+25) for m,r in R.items()}
    tail=0
    for k in range(N+1):
        angular=sum((T[m]*r[k] for m,r in shifted.items()),Poly([]))
        try:tail+=prove(angular,A(-1),A(1))
        except ValueError as e:raise ValueError('tail',k,e)
    finite=0
    for j in range(-25,26):
        a=max(A(11)/4,A(abs(j)))
        p=spin(j)
        try:
            if j==s:
                if a<lo:finite+=prove(p,a,lo)
                finite+=prove(p,hi,A(25))
                U=peak(p,max(a,lo),hi)
            else:finite+=prove(p,a,A(25))
        except ValueError as e:raise ValueError('finite',j,e)
    assert U>0,U
    ratio=V/U
    bound=ratio.lower().floor().unique_fmpz()
    assert bound>0 and V>U*bound and V<U*(bound+1)
    print("PASS",finite,tail,V.str(10),U.str(10),format(int(bound),","),format(int(bound+1),","))

# Independent auxiliary checks of the Fourier eigenvalue and vacuum.
# Exact Fourier check in a=2*pi*p_L^2 and b=2*pi*p_R^2, a+b=4*pi*t.
# Gaussian times a^i maps to Gaussian times (-1)^i He_{2i}(sqrt(a)).
from flint import fmpq_mat, fmpq
D=fmpq_mat(N+1,N+1)
for i in range(N+1):
    for j in range(i+1):
        D[j,i]=fmpq((-1)**j*math.factorial(2*i),
                    2**(i-j)*math.factorial(i-j)*math.factorial(2*j))
for (m,n),L in lag.items():
    M=fmpq_mat(N+1,N+1)
    for i in range(n+1):
        factor=fmpq((-1)**i*math.comb(n+2*m,n-i),math.factorial(i))
        # Real part of (sqrt(a)+i sqrt(b))^(2m) times (a+b)^i.
        for j in range(m+i+1):
            v=sum((-1)**k*math.comb(2*m,2*k)*math.comb(i,j-k)
                  for k in range(max(0,j-i),min(m,j)+1))
            M[m+i-j,j]=v*factor
    assert D*M*D.transpose()==-M,(m,n)
print('Exact Fourier test passed for',len(lag),'modes')

def direct(case,t,j):
    # Independent angular binomial and three-term Laguerre evaluations.
    total=A(0)
    coeff=iter(map(A,case['coefficients']))
    for m in range(0,24,1 if case['signed'] else 2):
        angular=sum((-1)**k*math.comb(2*m,2*k)*(t+j)**(m-k)*(t-j)**k
                    for k in range(m+1))/2**m
        prev,cur=A(0),A(1)
        for n in range(24-m):
            if (m+n)%2:
                total+=next(coeff)*angular*cur
            prev,cur=cur,((2*n+1+2*m-2*tau*t)*cur-(n+2*m)*prev)/(n+1)
    return total
print("case J lower cut status finite_leaves tail_leaves V sup strict_ratio_lower_bound multiplicity")
for i,case in enumerate(cases):
    print(i+1,case['spin'],float(case['lower']),float(case['cut']),end=' ')
    run(case)
print('seconds',time.monotonic()-start)
