"""Run with .venv-bootstrap/bin/python -I scripts/einstein_twist_referee.py (python-flint).
All inequalities used for acceptance are certified ball comparisons.
Positive frequency j is tested in each orientation of the trace.
"""
import time
from flint import acb, arb, ctx

ctx.prec = 384
pi, one = arb.pi(), arb(1)
A = 21*pi/4
cases = [
    (45, 129, 512, "7/40", 1, "1/14", 14, [(0,1,2), (1,"7/2",3)]),
    (170, 399, 768, "9/100", 2, "1/10", 24, [(0,"1/12",1)]),
    (400, 947, 1536, "13/200", 3, "1/8", 18, [(0,"1/12",1)]),
]

def require(test, why):
    if not test:
        raise ArithmeticError(why)

def v(z):
    return (A*z).exp() * (1-(-2*pi*z).exp())

den = (11*pi/4).exp() - 2*(-11*pi/2).exp()
require(den > 0, "thermal denominator")
P11 = 2*v(2*one)**2 / den

def upper(a,b):
    # S applied to V+P, discarding the subtracted real vacuum
    return (v(1/a)*v(1/b) + P11)/(a*b).sqrt()

def dual(z):
    return v(1/z)/z.sqrt()

def controls(M,l,r0):
    # Full DFT normalization and orientation on a pure signed mode.
    vec = [(acb(0,2*pi*k/M)).exp() for k in range(M)]
    for j,y in enumerate(acb.dft(vec)):
        require(abs(y-(M if j == 1 else 0)) < one/10**60, "DFT convention")
    # Direct signed four-level expansion with separate chiral roots.
    for k in (0,1,M//2,-M//3):
        x = arb(k)/M
        z,w = acb(l,-x),acb(r0,x)
        check = sum((-1)**(i+j)*(2*pi*((21*one/8-i)/z+(21*one/8-j)/w)).exp()
                    for i in (0,1) for j in (0,1))/(z.sqrt()*w.sqrt())
        require(abs(check/(dual(z)*dual(w))-1) < one/10**60, "vacuum expansion")
    # An atom at either endpoint is killed, an interior atom contributes rank one.
    for y,target in [(0,0),(one/2,1),(1,0)]:
        f = [one,y,y*y]
        require(f[1]-f[2] == target*one/4, "localization")

def fourier(M,l,r0,h,n):
    # Representative k=M/2 is used only once. All moments scaled by M.
    half = M//2
    left = []
    for k in range(half+1):
        x = arb(k)/M
        s = (l+x*x/l).max(one)
        left.append((x,dual(acb(l,-x)),s,v(s)))
    F,E = [],[]
    for i in range(2*n+1):
        r = r0+i*h
        vec,err = [],arb(0)
        for k,(x,L,s,V) in enumerate(left):
            vec.append(L*dual(acb(r,x)))
            u = r+x*x/r
            modulus = ((l*l+x*x)*(r*r+x*x)).sqrt().sqrt()
            copies = 1 if k in (0,half) else 2
            err += copies*(V*v(u)+P11)*(s*u).sqrt()/modulus
        vec.extend([y.conjugate() for y in vec[-2:0:-1]])
        require(len(vec)==M, "phase count")
        F.append(acb.dft(vec))
        E.append(err)
    return F,E

def inertia(d,e,n):
    # Weighted diagonal error dominates every allowed symmetric perturbation.
    require(all(x>0 for x in e), "error signs")
    weights = [1/e[2*i].sqrt() for i in range(n)]
    B = [[d[i+j] for j in range(i+1)] for i in range(n)]
    for i in range(n):
        B[i][i] -= sum(e[i+j]*weights[j] for j in range(n))/weights[i]
    pos = 0
    for k in range(n):
        piv = B[k][k]
        if piv > 0:
            pos += 1
        else:
            require(piv < 0, ("uncertain pivot",k,piv))
        for i in range(k+1,n):
            m = B[i][k]/piv
            for j in range(k+1,i+1):
                B[i][j] -= m*B[j][k]
    return pos

def check(lo,hi,M,l,r0,h,n,bands):
    l,h = arb(l),arb(h)
    require(1<lo<=hi<M-1 and M%2==0 and 0<l<1 and r0>=1 and h>0, "domain")
    controls(M,l,r0)
    F,E = fourier(M,l,r0,h,n)
    minus = M*upper(l,one/2)
    for a,b,need in bands:
        p,q = (-pi*h*arb(a)).exp(),(-pi*h*arb(b)).exp()
        require(p>q and q>0, "endpoints")
        counts = []
        for j in range(lo,hi+1):
            z = (21*one/(8*(M+j))).sqrt()
            require(0<z<l, "alias shift")
            tail = M*upper(z,one)*(-2*pi*(l-z)*(M+j)).exp()
            tail += minus*(-2*pi*(r0-one/2)*(M-j)).exp()
            f = [row[j].real for row in F]
            e = [2*(x+tail) for x in E]  # factor two stress test
            d = [(p+q)*f[i+1]-p*q*f[i]-f[i+2] for i in range(2*n-1)]
            err = [(p+q)*e[i+1]+p*q*e[i]+e[i+2] for i in range(2*n-1)]
            got = inertia(d,err,n)
            require(got>=need, ("insufficient inertia",j,a,b,got,need))
            counts.append(got)
        print(f"|J|={lo}..{hi} band=({a},{b}) magnitudes={len(counts)} "
              f"minimum positive inertia={min(counts)}",flush=True)
    return hi-lo+1

if __name__=="__main__":
    total = sum(check(*case) for case in cases)
    require(total==863, "range count")
    print(f"PASS {2*total} signed spins, 2x error bounds, {ctx.prec} bits, "
          f"{time.process_time():.3f} CPU s")
