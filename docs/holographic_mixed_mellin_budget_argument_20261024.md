# Complex Mellin error components for the finite-source benchmark

2026-10-24. Prospective derivation before evaluating this budget. The
original primary/moving results and six-configuration complex pilot are
unchanged. This supplies exact-arithmetic bounds for the formal tree
inverse, not a complete entropy error certificate or a bulk reconstruction.
Use the branch index and the independently reviewed contour/source mapping.

## Kernel and admissible phases

Fix physical D=3/2, H=1, unit two-point normalization and the existing
minimal Einstein-real-scalar amplitude. On alpha=a+ix, beta=b+iy use
0<a,b<1/2, c3=D-a-b>0. The fixed inverse, excluding the leading pinch
residue, contains Gamma(alpha)^2 Gamma(beta)^2 Gamma(D-alpha-beta)^2,
M(-2alpha,2(alpha+beta)) and exp[(alpha+beta)LU-beta LV], with measure
dx dy/(2pi)^2. LU and LV are continued log sums, not fresh principal
logs of cross-ratio products.

Set p=Im LU, q=Im(LU-LV),
eta=2pi-max(|p|,|q|,|p-q|)>0. The modulus of the frequency phase is
exp(-p x-q y). Let lambda=(max(0,p,q)+min(0,p,q))/2. The diameter of
{0,p,q} is max(|p|,|q|,|p-q|), so each of
|lambda|, |p-lambda|, |q-lambda| is at most pi-eta/2. Consequently

```
exp(-p x-q y)
 = exp[-(p-lambda)x] exp[-(q-lambda)y] exp[-lambda(x+y)].
```

The three crossed log pairs (LU,LV), (LV,LU), (-LU,LV-LU) have the
same eta. Their external magnitude factors for the same a,b are

```
E1=exp[(a+b)Re LU-b Re LV],
E2=exp[(D-b)Re LU+(a+b-D)Re LV],
E3=exp[(D-a)Re LU-b Re LV].
```

## Tilted moments and an absolute integral constant

For a>0 and |k|<pi the beta/Fourier identity, analytically continued
inside its absolutely convergent strip, gives

```
J0(a,k)=integral |Gamma(a+ix)|^2 exp(-kx) dx/(2pi)
       =Gamma(2a)/[2 cos(k/2)]^(2a),
J2(a,k)=integral |a+ix|^2 |Gamma(a+ix)|^2 exp(-kx) dx/(2pi)
       =J0(a+1,k),
J1(a,k)<=sqrt(J0(a,k) J2(a,k)).
```

Rotate the Euler Gamma contour by lambda/2. For z real this proves
|Gamma(c3-iz)|^2 exp(-lambda z)
 <= Gamma(c3)^2/cos(lambda/2)^(2c3).
With g=sin(eta/4), define uniform constants

```
B3=Gamma(c3)^2 g^(-2c3),
J0a=Gamma(2a)/(2g)^(2a),
J2a=Gamma(2a+2)/(2g)^(2a+2),
W=Gamma(2D)/Gamma(D+1)^2,
gap=min(2(a+b),2-2(a+b)),
P=8D^2 W/[Gamma(D)^2 gap],
C0=2D^2 Gamma(2D-1)/Gamma(D)^4,
K(a,b,eta)=B3[P sqrt(J0a J2a J0b J2b)+C0 J0a J0b].
```

The amplitude satisfies |M|<=P|alpha beta|+C0, since the positive
exchange weights sum to W and every exchange pole is separated by gap.
The same bound holds for any positive partial weight sum. Thus K bounds
the absolute integral of one frequency kernel, with its external
factor removed. K*(E1+E2+E3) bounds the three fixed inverse integrals.
At eta=2pi, K reduces exactly to the previous positive-real bound.

## Exchange-pole truncation

N retains m=0,...,N-1, N>=2. The existing D=3/2 proof gives
w_m<=1/(4m^4). Since a+b<1, |2(a+b+i(x+y))-2m|>=2(m-1)>=m for m>=2.
Summing m>=N and comparing with the integral of x^-5 yields
|S-S_N|<=1/[16(N-1)^4]. Replace P in K by
Ptail=8D^2/[16 Gamma(D)^2 (N-1)^4] and omit C0. Multiplication by
E1+E2+E3 gives the continuous inverse truncation bound.

## Infinite lattice mesh

Let the central contour be c and choose 0<r with 0<c-r<c+r<1/2.
The shifted frequency tube has no Gamma or amplitude poles. Phase
control persists on each shifted contour, and uniform decay permits
Poisson summation and contour shifts exactly as in the earlier review.
Set qmesh=exp(-2pi r/h), rho=qmesh/(1-qmesh). With axes
(c-r,c),(c+r,c),(c,c-r),(c,c+r) and the four corners (c+-r,c+-r),

```
mesh <= rho sum_axes K(a,b,eta)*(E1+E2+E3)
      + rho^2 sum_corners K(a,b,eta)*(E1+E2+E3).
```

This is valid for the truncated amplitude too. There is no additional
factor of two: the axes and corners already enumerate all signs.

## Finite lattice window with complex tilt

The old monotonic Gamma-tail proof cannot be reused after multiplying
by exp(-kx). Instead rotate the Euler contour in the sign of x by
omega/2, where omega=pi-eta/4. Put d=eta/4 and gwin=sin(eta/8).
Since |k|<=pi-eta/2, for j=0,2,

```
|Gamma(a+j/2+ix)|^2 exp(-kx)
 <= Aj(a) exp(-d |x|),
Aj(a)=Gamma(a+j/2)^2 gwin^(-2a-j).
```

On the lattice x=kh with retained integers |k|<=n, n=ceil(cutoff/h),
define

```
Dfactor=h/(2pi) coth(dh/2),
Tfactor=h/pi exp[-d(n+1)h]/[1-exp(-dh)],
Dj(a)=Aj(a)*Dfactor, Tj(a)=Aj(a)*Tfactor (j=0,2),
D1(a)=sqrt(D0(a)D2(a)), T1(a)=sqrt(T0(a)T2(a)).
```

These bound the full and omitted one-dimensional weighted sums.
Discrete Cauchy-Schwarz supplies j=1. A union bound on the two omitted
coordinate strips gives the three-channel window error

```
B3*{P[T1(a)D1(b)+D1(a)T1(b)]
      +C0[T0(a)D0(b)+D0(a)T0(b)]}*(E1+E2+E3),
```

evaluated at a=b=c. Counting the intersection twice is harmless.
This compares the infinite and finite lattices; it is not a continuous
tail substituted for a lattice tail.

## What the sum does and does not prove

Triangle inequality compares the exact infinite-pole integral, truncated
continuous integral, truncated infinite lattice, and truncated finite
lattice. Pole+mesh+window bounds these three differences in exact
arithmetic. The separately explicit residue P(L)=2D^2[L coth(L/2)-2]
is common to both sides and cancels from this comparison. Its own
floating-point evaluation error does not cancel numerically and is NOT
bounded here. The source/modular tail must include these residues.

The four source integrations, finite modular quadrature, normalization,
logarithm/Gamma evaluation and roundoff remain separate. High precision
evaluation of bound formulas is not outward interval certification.
No bound on the finite-G difference quotient, interacting bulk state,
physical area operator or higher-G remainder follows from this result.
Large windows may require a phase-factored implementation to avoid
underflow/overflow in the old separately exponentiated kernel. A small
exact-arithmetic bound alone does not qualify that implementation.
