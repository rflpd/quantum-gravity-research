# Complete harmonic kernel from the conserved response and a vector square

2026-10-25, interval6. Parent candidate for independent challenge. The
Euclidean identities below use the established complete-H3 domains.
The proposed causal continuation is kept separate from identification
of the physical cut and the original source's integrated remainder.

## Gauge projection with all coefficients fixed

Use the canonical kappa=8piG and the accepted E_H=E+F^dagger F,
where F(h)=div h-d tr(h)/2. Write Rv=Lie_v g and

```
A=F R=Box-2,          A_v=-A=-Box+2,
F^dagger u=-nabla_(a u_b)+g_ab div(u)/2,
R^dagger J=-2 div J,
P=1-R A^-1 F,        P^dagger=1-F^dagger A^-1 R^dagger.
```

The daggers are Euclidean L2 adjoints here, with all complete-space
faces controlled by the existing Sobolev domains. Thus F P=0,
P R=0 and R^dagger P^dagger=0. In particular P^dagger J is conserved
for every admitted J, although J itself need not be.

Let the earlier Landau-form source inverse be

```
D_L=4kappa U_TT-2kappa g G3 g^dagger,
Gm=(-Box+m)^-1,     m denotes MASS SQUARED.
```

Only its established complete-conserved-source response identity is
needed: E D_L T=2kappa T for conserved T. The full unrestricted
harmonic inverse is

```
D_H=P D_L P^dagger+2kappa R A_v^-2 R^dagger.              (1)
```

Proof: E R=0 and E_H R=F^dagger A. Since F P=0 and
P^dagger J is conserved,

```
E_H(P D_L P^dagger)=2kappa P^dagger,
E_H(2kappa R A_v^-2 R^dagger)
       =2kappa F^dagger A^-1 R^dagger
       =2kappa(1-P^dagger).
```

The sum has the full symmetric delta source. Euclidean domain
uniqueness identifies it with the already qualified tracefree/trace
block inverse. The second term in (1) is not optional: projecting the
Landau response into F=0 alone produces P^dagger, not the identity.
Nor is it an additional physical positive-norm graviton sector.

There is an equivalent gauge-coordinate derivation. Decompose
h=h_perp+Rv, with F h_perp=0. The quadratic gauge term is
<Av,Av>/(4kappa), so v has formal Euclidean covariance
2kappa A_v^-2. Its metric image is exactly the second term of (1).
The transformation Jacobian/ghost determinant is retained by the
same gauge-fixed path integral; it does not change this Gaussian
metric block normalization.

## A formula using existing scalar/vector kernels

Let H denote the scalar Hessian operator and define
B=g-H G4. Then P acts trivially on TT fields, while P(g f)=B f.
Equation(1) is therefore

```
D_H=4kappa U_TT-2kappa B G3 B^dagger
                         +2kappa R A_v^-2 R^dagger.      (2)
```

This is an unrestricted symmetric-source formula, not only a pairing
equivalence. Products G3,G4 share the same scalar realization.
Resolvent identities give

```
G3 G4=G3-G4,
G4 G3 G4=G3-G4-G4^2.
```

Thus (2) can be written without scalar convolutions as

```
D_H=4kappa U_TT-2kappa g G3 g^dagger
 +2kappa[g(G3-G4)H^dagger+H(G3-G4)g^dagger]
 -2kappa H(G3-G4-G4^2)H^dagger
 +2kappa R A_v^-2 R^dagger.                              (3)
```

The squared inverses have a definite analytic continuation prescription:

```
G4^2=-partial_m(-Box+m)^-1|m=4,
A_v^-2=-partial_mu(-Box_vector+mu)^-1|mu=2.               (4)
```

Differentiate the FULL inverse with its domain/normalization held to
the same analytic normalizable family. In particular the vector
derivative is not the square of its causal kernel, and not only the
derivative of one Proca polarization. The old full vector construction
includes both transverse and longitudinal sectors.

Two coefficient checks are useful. Since
div A_v^-1=G4 div and tr R=2 div,

```
tr D_H=-8kappa G4 tr,
F D_H=2kappa A^-1 R^dagger
     =4kappa A_v^-1 div.                                 (5)
```

The trace of the vector-square term cancels the double-divergence
piece of B G3 B^dagger, leaving precisely the accepted harmonic
mass4 trace. For a complete conserved source the vector-square term
vanishes on the source slot and (2)/2 reduces to the fixed gauge
bridge already proved. Windowed sources do not share that vanishing.

## Causal continuation proposed for the SAME operator

For a given matched normalizable reflecting Lorentzian boundary
prescription, replace every inverse in (1)--(3) by its RETARDED
inverse consistently. The right map is then the formal differential
transpose expression using the SAME retarded inverse,

```
P_R=1-R A_R^-1 F,
P_R,right=1-F^dagger A_R^-1 R^dagger.
```

It is not the Hilbert adjoint of P_R, which would switch to advanced
support. The same algebra gives E_H D_H^R=2kappa identity, provided
the admitted retarded Landau/York kernels and their boundary choices
obey the corresponding conserved-source identity. All retarded
compositions preserve causal support on the appropriate past-compact
test domain. Repeat with advanced kernels and then SUBTRACT.

In particular, continuation of a squared inverse is

```
[(G_m^R)^2-(G_m^A)^2]=-partial_m C_m,
[(V_mu^R)^2-(V_mu^A)^2]=-partial_mu C_v,mu,
C_m=G_m^R-G_m^A.
```

It is NOT (G_m^R-G_m^A)^2. If a Wightman realization is obtained by
the same Euclidean analytic boundary value, differentiate that full
analytic family as well. One must not import a positive oscillator
interpretation of the gauge-coordinate square or discard its contact
data. These identities supply a concrete kernel assembly, not by
themselves the boundary/ghost/RT gluing or physical-state theorem.

The old mass3/mass4 scalar and full mass2 vector Poincare causal
constructions are reusable building blocks. The TT/York tensor's
complete branch and domain, and the common analytic mass families
for (4), must be verified before claiming a completed original-source
cut. Retain the known full reflected mass4 branch. No spectral scan,
fit, new source or truncation to free boundary modes is proposed.
