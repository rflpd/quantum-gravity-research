# Poincare vacuum continuation of the complete harmonic kernel

2026-10-25, interval6. Parent construction to challenge together with
the [resolvent assembly](holographic_bulk_harmonic_resolvent_candidate_20261025.md).
This proposes a FREE INDEFINITE gauge-fixed metric bidistribution.
It does not identify a positive physical gravitational subregion state
or justify the actual two-angle source's separated continuum products.

## Fixed analytic prescription

For X=(t,x,z), X'=(t',x',z') in the Poincare patch set

```
Z_e=[z^2+z'^2+(x-x')^2-(t-t'-i e)^2]/(2zz'),  e>0,
d_e=arccosh(Z_e),                 x_e=(1+Z_e)/2.
```

Start on Euclidean Z>1 with d>0 and continue along this prescription.
The branch is fixed by that path, not reselected independently for
individual tensor terms. Euclidean time y=e+it gives the time-index
pullback dy=i dt: each lower time index contributes i. In particular
h_L,tt=-h_E,yy and h_L,ti=i h_E,yi. Transform all four metric-kernel
indices, the derivative operators and the integration measures together.

For the existing scalar inverse with mass squared m,

```
G_m^E(d)=exp[-sqrt(1+m)d]/(4pi sinh d),
W_m=lim_(e->0+) G_m^E(d_e),
C_m=i[W_m(X,X')-W_m(X',X)].                              (1)
```

This agrees with the already qualified normalizable Poincare scalar
mode convention. For t>t', writing nu=sqrt(1+m), its ordinary separated
branches are

```
C_m=0                                  for Z>1,
C_m=cos(nu theta)/(2pi sin theta)        for Z=cos theta, 0<theta<pi,
C_m=-sin(pi nu)exp(-nu u)/(2pi sinh u)   for Z=-cosh u, u>0.
```

Reverse the sign for reversed time order. Front distributions are
defined by the SAME analytic boundary value, not by pointwise formulas
at Z=+/-1. The last line cannot be dropped for mass4 (nu=sqrt(5)).
These scalar facts are reused from the full-window review, not reported
as a new scalar propagator result.

Use the FULL normalized rough-vector inverse and its normalizable
analytic mass family V_mu=(-Box_vector+mu)^-1, not just its transverse
Proca part. Equation(4) of the resolvent assembly requires its derivative
at mu=2. The family and its mass-dependent normalization are an explicit
review obligation; the already tested mass2 modes alone do not establish
that derivative.

## The TT factor has a specified branch, not a new homogeneous mode

Use the qualified trace-corrected TT bitensor from
[the original inverse argument](holographic_bulk_inverse_argument_20261004.md)
and its complete [review](holographic_bulk_inverse_projector_review_20261004.md).
It is generated, with x=(1+Z)/2, by

```
g(x)=3(2x-3)/(32pi x^(5/2) sqrt(x-1))
                       -3 hyp2f1(2,4;7/2;1-x)/(10pi).
```

The five tensor coefficients are the already recorded differential
expressions in g,g',g'', with coefficient2 fixed by
G_2=4G_5-3G_4. The earlier literal printed trace-inconsistent expression
remains rejected. The existing script explicitly accepts x>1 only;
it is not a Lorentzian implementation and is not rerun here.

For the proposed analytic continuation, construct the entire five-term
bitensor at complex x_e. Unit normals and parallel propagators are
continued from the SAME complex geodesic. Equivalently use

```
n_a=(nabla_a Z)/sqrt(Z^2-1),
g_(a b')=-nabla_a nabla_b' Z
                         +(nabla_a Z)(nabla_b' Z)/(1+Z),
```

with the same square-root branch. Keep the full tensor sum before
taking a distributional limit; its individual derivative singularities
can cancel. The hypergeometric branch at x<=0 supplies reflected
timelike contributions in addition to the direct x=1 front.

## Complete metric candidate and causal normalization

Apply the analytic boundary-value prescription to the ENTIRE formula

```
D_H^E=4kappa U_TT-2kappa g G3 g^dagger
 +2kappa[g(G3-G4)H^dagger+H(G3-G4)g^dagger]
 -2kappa H(G3-G4-G4^2)H^dagger
 +2kappa R A_v^-2 R^dagger,
```

where H is the Hessian, R is the full Lie derivative, and squared
inverses are the negative MASS-SQUARED derivatives in the resolvent
candidate. Denote the resulting ordered boundary value by W_H and
its i-antisymmetrization by C_H. Do not replace a mass derivative of
W or C by its square. Nor is W_H the sum of positive physical-mode
oscillator covariances: the trace and gauge sectors have an indefinite
metric pairing before BRST reduction.

There is a direct local normalization condition independent of a
physical-polarization count. With S=1-g tr/2, S^-1=1-g tr in three
dimensions, the action operator factors as

```
E_H=(1/2) S P,
P=-Box-2+2g tr,
D_H^E=4kappa P_E^-1 S^-1.                               (2)
```

P is a normally hyperbolic bundle operator in Lorentzian signature.
In local Gaussian normal coordinates its positive second-time-
derivative coefficient is the identity. Thus the retarded fundamental
solution of E_H D_H^R=2kappa delta and its causal difference require

```
C_H|_(Sigma x Sigma)=0,
nabla_n C_H|_(Sigma x Sigma)
        =4kappa (I_sym-g tensor g) delta_Sigma.           (3)
```

The tensor identity is at coincidence with both source indices placed
consistently; for non-unit time use the lapse conversion. Equation(3)
is the full six-component harmonic canonical jump, NOT the TT projector
or the physical boundary-sector mode norm. The trace gives -8kappa
times the scalar jump, as required by the harmonic trace block.

The assembled Euclidean inverse has the corresponding local elliptic
parametrix: the leading flat scalar singularity 1/(4pi distance) times
4kappa S^-1. A valid analytic continuation of that complete inverse
must reproduce (3), retaining all derivative contacts. This is a
specific test of the proposed branch/state identification; a separated
point equation check cannot replace it.

For compact interior separated spacelike points, Z>1. The Euclidean
invariant functions and their consistently continued real Lorentzian
tensor structures have no discontinuity there. This gives causal
support for their antisymmetric boundary value, provided the stated
full analytic families have distributional boundary values. Their
finite-power/logarithmic singularities give a route to local finite-order
distribution bounds. The original noncompact source, endpoint angular
shifts and RT current traces still need their separate combined bounds.
One must not infer those bounds from ordinary real-time compact tests.

If (1)--(3), the full vector/TT domains and the same reflecting boundary
condition are established, causal uniqueness identifies this C_H with
the retarded-minus-advanced local harmonic kernel. Its WHOLE-slice
Green cut then uses omega_H=omega_EH+omega_gf with this canonical jump.
The physical EH cut requires the same source/constraint/ghost and
edge conversion as before; its gauge flux cannot simply be dropped.

## Relation to the original source and outstanding proof obligations

This chooses the analytic branch from the ORIGINAL fastest-falloff
Euclidean vacuum filling. It does not introduce a new thermal state,
boundary charge sector or alternative scalar mass. AdS-Rindler use
must follow from its angular continuation and tensor transport, with
the same right-cut generator as the two-angle source construction.
The original heat/cap/radial source and fixed C0 remain unchanged.

The free gauge-fixed kernel proposal is more explicit than naming a
Wightman function, but the following are not yet licensed by its name:
the physical BRST/edge realization of the source; the actual cut-current
boundary trace and RT prescription; finite-spectral-cutoff causality;
and interchange of the combined original modular/source/contour limits.
The full geodesic rows are being derived as ordered three-insertion
transfer kernels and must be included on this SAME contour.

The completed [ordered-row construction](holographic_bulk_ordered_geodesic_row_review_20261025.md)
now fixes those three insertion positions and derivatives. It provides
a useful geometric input, not a limit theorem: with d=tanh(.25)/2,
z<=R=.4 and |y|>=d, both scalar endpoints and every point of their
radial metric paths obey

```
rho^2-1=[(a^2-x^2-y^2-z^2)^2+4a^2 y^2]/(4a^2 z^2)
       >=d^2/R^2,
distance_E(point,RT)>=asinh(d/R)>0.
```

This separates the original REAL Euclidean insertions from RT. It
does not separate the induced stress field from RT, or prove a common
continuum limit for individually displaced complex-time contractions.
In particular an analytic continuation of a pointwise spacelike germ
cannot replace the limit of an exponentially growing finite-mode
imaginary-time operator. Keep the ordered transfer construction intact.

The provisional join review also identifies an exact improvement
between the minimal P current normalized by (3) and the covariant
EH+gauge-fixing current. Its RT boundary integral must be retained.
Thus the normal jump alone does not select the finite-region cut form.

No numerical campaign, free-mode re-normalization, fitted coefficient,
entropy result or quantum-gravity discovery is claimed here.
