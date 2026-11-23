# Mixed preparation across the Euclidean cut

2026-10-24. Prospective derivation for the fixed real scalar in AdS3,
L=1, Delta=3/2. This is a new source family, not a relabeling of the frozen
pure double-trace source. It addresses the alternative required after the
[pure-source obstruction](holographic_bilocal_state_results_20261024.md).
All entropy derivatives below require a faithful regulated REDUCED vacuum;
they must not be applied to the rank-one global vacuum density matrix.

## Exact ensemble and normalization

Let P0=|0><0| and |v>=B|0>, with 0<Z=<v|v><infinity. B denotes a
specified ket preparation, including Euclidean ordering where applicable.
The bra is its reflected adjoint. Define

```
W(lambda)=P0+lambda |v><v|,
N(lambda)=1+lambda Z,
P(lambda)=W/N=(1-p)P0+p P1,
P1=|v><v|/Z,  p=lambda Z/(1+lambda Z).
```

This is a positive density matrix for lambda>=0, with the p=1 endpoint
defined directly or as a limit. Orthogonality of v and vacuum is not needed
for the identity. For a free linear scalar insertion it does hold. Every
reduction obeys the same affine identity. Writing rho=Tr_barA P0,
R=Tr_barA |v><v|, d=R/Z-rho gives

```
sigma_lambda'(0)=Z d,  sigma_lambda''(0)=-2 Z^2 d;
sigma_p=rho+p d,       sigma_p''(0)=0.
```

An orthogonal flag provides an explicit purification:
sqrt(1-p)|flag0>|0>+sqrt(p)|flag1>|v>/sqrt(Z).
Its density matrix is regular in p, while this purification has a sqrt(p)
amplitude at zero. It is not a differentiable pure quadratic-source tangent
of the source class excluded in the earlier argument.

The Euclidean density kernel has a polynomial factor 1+lambda V,
V=B_minus B_plus, across the cut. In a regulated functional integral this
can formally be written exp(log(1+lambda V)). The exponent starts
lambda V-lambda^2 V^2/2+..., so a quartic cross-cut countervertex cancels
the second-order term from exponentiating the bilocal vertex. This is a
preparation identity, not a renormalization counterterm or a claim that
log(1+lambda V) is a globally convergent continuum action. Keeping the
polynomial/ensemble definition avoids that extra claim.

Haehl et al., [1904.01584v2](https://arxiv.org/abs/1904.01584v2), section2.3,
eqs(2.6)-(2.8), distinguishes mixed cross-cut sources from pure same-half
sources and warns that sources also change higher coefficients. Our
explicit positive ensemble fixes one such choice, rather than assuming
an arbitrary Hermitian kernel is positive. Its precise density identity
holds beyond free theory if the specified B and norm exist; the free-mode
dictionary below does not thereby extend to order G.

## A smooth compact preparation and a controlled primary limit

Use the existing cylinder normalization
G(T,phi)=[2(cosh T-cos phi)]^(-Delta). Its binomial expansion gives
c_pq^2=(Delta)_p(Delta)_q/(p!q!), omega=Delta+p+q, ell=p-q.
Choose a NEW linear ket insertion, uniform in the angular coordinate,

```
B_T=integral_0^2 ds j(s) integral_0^(2pi) dphi/(2pi) O(-T-s,phi),
j(s)=exp(-s-1/s-1/(2-s)), 0<s<2; zero otherwise; T>0.
I(omega)=integral_0^2 ds j(s) exp(-omega s).
```

Both legs of the resulting mixed rank-one bilocal kernel are smooth and
compact in Euclidean time, with opposite signs of time across the cut.
The angular integral selects p=q=n, not just the lowest radial mode:

```
B_T|0>=sum_(n>=0) A_n exp[-(Delta+2n)T] I(Delta+2n) |n,n>,
A_n=(Delta)_n/n!.
b_n/b_0=A_n exp(-2nT) I(Delta+2n)/I(Delta).
Zbar=Z/|b_0|^2=sum_(n>=0) |b_n/b_0|^2,
F_primary=1/Zbar.
```

This gives an exact affine mixture of the normalized WAVEPACKET. It is
not exactly the primary at finite T: every coefficient is positive. The
global pure-state trace distance from the primary is sqrt(1-F_primary).
The mixed-state trace distance at equal probability p is p times that
quantity; restriction to any subalgebra cannot increase it. This controls
bounded measurements, not unbounded modular energies or entropy Hessians
without further uniform estimates.

For Delta=3/2, A_n=(2n+1)binom(2n,n)/4^n <=2 sqrt(n+1).
Since j>=0, I(Delta+2n)<=I(Delta). With x=exp(-4T), the omitted normalized
norm beyond n=N is therefore bounded analytically by

```
tail_N <= 4 x^(N+1) [(N+2)-(N+1)x]/(1-x)^2.
```

The same exponential dominance controls any fixed polynomial energy moment.
This is a continuum mode-tail estimate; the computed quadrature for I has
convergence evidence, not an interval-certified error. Approaching the
primary by moving a fixed unnormalized source backward makes b0 small:
rescaling b0 to one costs exp(Delta T)/I(Delta). We do not claim a uniform
source-amplitude or interacting perturbation bound in that limit.

An independent normalization route is the direct two-time/one-angle
integral of j(s)j(t)G(2T+s+t,phi), divided by b0^2. It tests the binomial
mode dictionary without using its series in that route.

## Why a bilocal exponential is a different second-order path

For illustration, define explicitly the free, separately Wick-ordered
rank-one cross-cut exponential. If A^dagger|0>=v and [A,A^dagger]=Z, its
unnormalized operator is

```
Wexp(lambda)=sum_(n>=0) lambda^n/n! (A^dagger)^n P0 A^n
            =sum_(n>=0) (lambda Z)^n |n_v><n_v|.
```

For 0<=lambda Z<1, normalization gives a geometric occupation distribution.
This is not the affine vacuum/one-particle ensemble. Wick ordering is part
of this example's DEFINITION; it is not silently identified with the
unrenormalized exponential of an ordinary boundary bilocal source.

More generally write Wexp=P0+lambda R1_global+lambda^2 R2_global/2+...
and let R1,R2 be its reductions, Z=Tr R1, z2=Tr R2. Then

```
sigma_exp'(0)=R1-Z rho,
sigma_exp''(0)=R2-2Z R1+(2Z^2-z2)rho.
```

For the Wick-ordered example, R2_global=|(A^dagger)^2 0><(A^dagger)^2 0|
and z2=2Z^2. Expressed in the ensemble probability coordinate
lambda=p/[Z(1-p)], the exponential's tangent is d but its acceleration is

```
Aexp_p=(R2-z2 rho)/Z^2.
```

For an ordinary time-ordered Gaussian linear insertion, the second ket
instead has the schematic form v2=(A^dagger)^2|0>+c|0>, where c is a
same-half contraction fixed by its regulator and ordering. This changes
R2 and adds vacuum/pair interference. In continuum boundary integrals,
same-half coincident products may require a distributional extension and
counterterms. No numerical c is supplied or inferred here. The abstract
R2 formula remains applicable once those choices are made. The polynomial
ensemble itself has no two insertions on the same half at this order.

## Entropy and gravitational-order accounting

Let K=-log rho, g_rho(u,v)=Tr[u Dlog(rho)[v]], H=g_rho(d,d),
k=Tr(dK). At a faithful finite regulator,

```
D(sigma_p||rho)=p^2 H/2+O(p^3),
S(sigma_p)=S(rho)+p k-p^2 H/2+O(p^3).
D(sigma_lambda||rho)=lambda^2 Z^2 H/2+O(lambda^3),
S(sigma_lambda)=S(rho)+lambda Z k
               +lambda^2[-Z^2 k-Z^2 H/2]+O(lambda^3).
```

For the exponential expressed in p, relative-entropy Hessians agree,
while S_exp''(0)-S_aff''(0)=Tr(Aexp_p K). This statement is about TWO
MIXED paths with the same tangent, not the published pure source. The
second-order preparation countervertex matters to ordinary entropy even
when it cancels from the relative-entropy Hessian.

The normalized cross-cut tangent also gives a useful exact subtraction:

```
Q_p=H/2=Tr[R Dlog(rho)[R]]/(2Z^2)-1/2.
```

This follows from Dlog(rho)[rho]=I and Tr R=Z. The expression is a
regulated operator formula for the needed modular four-insertion kernel;
it is not an evaluated Witten integral. The -1/2 is essential and does
not represent a graviton, surface or renormalization term.

At fixed algebra/regulator let rho(G)=rho+G r, R(G)=R0+G Rg,
Z(G)=Z0+G Zg with Zg=Tr Rg. The physical probability-coordinate tangent
correction is

```
d0=R0/Z0-rho,
d1=Rg/Z0-Zg R0/Z0^2-r.
Qp1=g_rho(d0,d1)+(1/2)(D_rho g)[r](d0,d0).
Qlambda1=Z0^2 Qp1+2Z0 Zg Qp0.
```

Thus omitting the norm response changes the order-G coefficient. Fixed p
and fixed lambda are different prescriptions. The formula needs the
interacting Rg, reference r, dressing/algebra choice and a common scheme;
this batch does not calculate them. The original bare-mass convention,
metric/surface/counterterm/gravitational-entropy obligations are preserved.
No frozen replica number is an input or fit target in the pilot.

## Immediate decision

GO for the explicit mixed ensemble and its bounded-observable primary
approximation, plus tests of the contour/normalization accounting. Keep
the selected published pure-source volume AND surface reproduction as
its own unfinished benchmark. Do not transfer its answer by a change of
source label. Next derive the cross-cut modular four-insertion kernel
with its ordering, then challenge its order-G bulk representation before
launching a production integral. No new-physics or novelty claim follows.
