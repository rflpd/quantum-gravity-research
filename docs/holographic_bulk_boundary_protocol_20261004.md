# Shared Boundary Remainder Protocol

October4,2026. Previous goal turn: PROGRESS, with actual-source global
isolated join, independent review,511tests and28report gates. The active
goal is unchanged. The next obligation is equation24 of the frozen
[global review](holographic_bulk_global_review_20261004.md), not another
claim based on a separately integrated early-time response.

## Analytic Question

At a fixed interior anchor on t=0 and an external smooth compact test
supported at positive boundary times, establish or refute the joint
weak radial limit of the complete causal TT kernel paired with the
advanced scalar Poisson response. Retain mixed radial indices and the
nonzero endpoint contact. Independent review must supply uniform
distribution estimates, not just separated Euclidean falloff.

The finite radial flux in Lorentzian Poincare coordinates(z,t,Y) is

```text
I(e)=e int_(u>0) du dY [C_zz partial_e q_A
                        -C_zt partial_u q_A+C_zY partial_Y q_A].
```

The minus on the source time index comes from the inverse boundary
metric. All displayed C source indices are covariant. This makes explicit
the Lorentz contraction implicit in the previous review's notation.
R(e)=H[q](anchor)-I(e); the inward-boundary term in Phi is -I(e).

## Exact External-Profile Control

Use j(s,Y)=exp(-p s+i kY) for s>0, p>0. This is a decaying Fourier-Laplace
probe, NOT a compact test, NOT a replacement for the fixed Euclidean
prepared state, and NOT by itself a proof for the paper's modular weight.
For u>=0 its advanced bulk scalar is exactly

```text
q_A(u,z,Y)=-Q(z)exp(-p u+i kY),
Q(z)=(pi/4)z lambda^2 K2(lambda z), lambda^2=p^2+k^2.
```

Fix observation(z0,t0,Y0)=(1,0,0). On the future timelike cone set
u=R cosh(theta),Y=R sinh(theta),
R^2=z0^2+e^2-2z0 e Z; du dY=z0 e dZ dtheta.
The causal support has Z<=1, with the same direct/reflected canonical
finite parts as the global batch. Since the observation precedes the
source, C is MINUS the positive-time discontinuity polynomials. Explicit
raw invariant derivatives avoid parallel-propagator poles. All six
observation components(zz,zt,zY,tt,tY,YY) are retained.

Start with(p,k)=(1,0) and(1,.4), cutoffs e=.25,.125,.0625.
For each compare Chebyshev degrees24/36/48 with theta Gauss96/144/216
on[-6,6]; at degree48 independently compare angular288 and limit8.
Require relative tensor refinement1e-4 with1e-12 absolute floor, and
trace diagnostic1e-7. Compare I(e) to the independently differentiated
Bessel H[q] at the anchor WITHOUT fitting any parameter or coefficient.
Record radial and mixed contributions separately. Preserve convergence
failures, wrong order and wrong time-raising sign as diagnostic branches.

Before promotion check the full Poincare tensor against differentiated
invariant/hypergeometric references at separated complex points, and
the closed source jet against independent Bessel differentiation. The
analytic endpoint value in the reflected compactification is zero due
to exp(-p R cosh(theta)); prove that bound rather than sampling it alone.
Derivative/degree convergence and causal-regulator removal are different
checks. Finite-part numerics are not a common-contour proof on their own.

No full-fold, selected-diagram, renormalized orderG or new-physics claim
is permitted from this external-profile control. The independent review
must determine which stronger distributional conclusion is justified.

## First Numerical Failure and Split-Domain Repair

The whole-reflected-halfline polynomial approximation failed severely.
At e=.25,p=1,k=0, degrees24/36/48 give relative target differences
about325/158/124; higher degrees remain unstable and acquire trace noise.
Agreement of the local collapsed contraction with the full tensor at
1.2e-16 rules out that particular implementation difference, but does
not qualify the resulting integrals. These are failed numerical runs,
not evidence against the boundary identity.

Keep that branch. Split reflected support at Z=-2. On[-2,-1] set
w=-1-Z in[0,1], factor w^(-9/2), and use the analytic smooth remainder
P(-1-w)/(2+w)^(9/2). Treat Z<-2 with ordinary nonsingular quadrature
using Z=-2-v/(1-v). This avoids extrapolating a singular-endpoint
polynomial across the essential tail exp(-constant/sqrt(1-v)).
Compare degrees16/24/36, far-tail orders64/96/144 and angular96/144/216;
retain the SAME1e-4 refinement and1e-7 trace gates. Additional arithmetic
or analytic angular integration may be needed; do not loosen thresholds.

The split extended-precision run approaches the target (errors roughly
.139,.068,.033 as e halves), but its small-e trace and degree checks
FAIL. Do not promote it. Replace the rapidity quadrature by the exact
identity int exp(-p R cosh(theta)+ik R sinh(theta))dtheta=2K0(lambda R).
All raw contractions are polynomials of degree at most3 in(time,Y);
parameter derivatives of that identity give their exact moments.
Evaluate the finite-part cosine transform in40-digit arithmetic, with
a60-digit independent precision check. Use degrees16/24/36 and ordinary
far-tail quadrature64/96/144. For the regular tail use
R=sqrt(1+e^2+4e)+v/(1-v),0<v<1, including its exact Jacobian. Double
Gauss nodes in this regular tail are a separate precision limitation.
Check them by independent refinement; do not advertise40 certified digits.

These probes cover the full future Poincare half-space, NOT the original
Rindler-wedge vertex region. They test the local boundary mechanism and
provide independent control of the radial pairing. Even an exact probe
identity would not finish the paper's region-labelled fold. The compact
weak theorem must be localized with its original faces retained.

If the40-digit split calculations pass, vary degree and tail order
independently at e=.0625,p=1,k=.4 and repeat at60digits. Extend e to
.03125 and.015625 at degree36 and tail orders144/216. Retain the same
refinement thresholds; shrinking-cutoff errors are reported, not fitted.

The first independent-tensor control raised a Python scalar-index error
in the archived bitensor helper, which expects a zero-dimensional NumPy
invariant. Pass that representation explicitly; do not change its value
or the frozen helper. No scientific result came from the aborted control.

## Independent Euclidean Mode Control

The summary-only interruption made no further scientific progress. Resume
the saved calculations, do not restart missing handles by assumption.
Add an independent nonsingular Fourier integral of the COMPLETE Euclidean
kernel at source radius e and observation radius1. Pair it with the SAME
radial profile -Q(e) and the Euclidean plane wave exp(ip tau+ikY).
The angular integral is2pi J0(lambda r), with its parameter derivatives
giving polynomial moments. This is distinct from timelike finite parts.

For separated radial positions, the proposed contour relation is
`I_L=-W I_E`, with observation Wick factors W=(1,i,1,-1,i,1)
in(zz,zt,zY,tt,tY,YY) order. Its overall minus is
the observation-earlier causal ordering. Check it, do not normalize to it.
The source Euclidean time derivative is ip*q, not the raised Lorentz p*q.
Compare finite e=.25,.0625,.015625, k=0,.4,p=1 under1e-4 relative
agreement after independent radial quadrature refinement. The compact
weak boundary theorem and original vertex-region labels remain separate.
