# Post-Boundary Join and Full-Contour Protocol

October 4, 2026. Continue the ACTIVE bulk-reconstruction goal. The last
turn is progress: the actual isolated pre-boundary join was evaluated,
but does not cover the full selected modular range. No stage completion
below substitutes for the selected causal fold, surface term or ledger.

## Full Kernel Continuation

An in-memory hypergeometric reduction gives, with x=(1+Z)/2,
S=sqrt(x)sqrt(x-1), R=log(sqrt(x)+sqrt(x-1)), d=x(x-1),

```text
g=3(2x-3)/(32pi x^2 S)-3(4d+3)/(64pi d^2)
  +9(2x-1)R/(64pi S^5).
```

Separate square roots and the continued logarithm matter; S is NOT
arbitrarily replaced by the principal sqrt(d). Five50-digit reference
checks, including negative-real-x boundary neighborhoods, and derivatives
through second order agree with the archived hypergeometric definition.
For physical upper Z+i0 and T>0, the post-antipodal discontinuity is
`iDisc g=9Z/[2(Z^2-1)^(5/2)]` on Z<-1. It is absent from the earlier
algebraic-only domain formula. Test complete bitensors, not only g.

Use raw mixed invariant derivatives M=partial partial'Z instead of a
parallel propagator with1/(1+Z) poles. Exact algebra reduces the five
coefficients to polynomials in Z times g,g_x,g_xx; no artificial poles
remain. Verify equivalence with the existing complete inverse away from
the cuts and compare complex regulators against high-precision g.

## Post-Boundary Coordinates

At observation(T,rx,Yx), let ax=sqrt(rx^2-1), B=axcoshT and
kappa=sqrt(ax^2 sinh(T)^2-1)>0. On the initial H2 slice use

```text
X0=(B sqrt(kappa^2+Z^2)cosh(theta)-rx Z)/kappa^2,
X2=(rx sqrt(kappa^2+Z^2)cosh(theta)-B Z)/kappa^2,
X1=sqrt(kappa^2+Z^2)sinh(theta)/kappa,
r=sqrt(1+X2^2), Y=Yx+atanh(X1/X0),
r dr dY=X2/kappa dZ dtheta.
```

For all Z<=1,theta real the source lies in the right wedge. Independently
differentiate the Jacobian and check the invariant. At fixed Z and large
theta use invariant-derived stable radial gradients, avoiding subtraction
of nearly equal large terms. Assess noncompact tails independently.

## Two Canonical Finite-Part Sectors

The direct sector is -1<Z<1; the additional sector is Z<-1. The complete
raw-basis coefficients are smooth polynomials times the respective common
weights `(1+Z)^(-9/2)(1-Z)^(-5/2)` and `(Z^2-1)^(-9/2)`.
Their half-integer distributional extensions are fixed by the analytic
kernel. Verify that no rational/parallel-basis pole or delta contact has
been lost. Do not separately integrate only pointwise timelike functions.

On[-1,1], exact Chebyshev moments follow by analytic continuation of beta
integrals. Integer powers times half-integer gamma values can be computed
as rational multiples of pi; moments with a gamma-denominator pole are
zero, not divergent. Check low moments symbolically.

For Z<-1 set v=(-1-Z)/(-Z), giving Z=-1/(1-v). The weight and Jacobian
become `v^(-9/2)(1-v)^7/(2-v)^(9/2)`. The smooth coefficient is evaluated
on[0,1], with its limit at v=1 established analytically before assigning
an endpoint value. Integrate the singular factor by exact rational
finite-part moments, not an eta fit.

Use the ACTUAL frozen source from the join batch. First evaluate T=.6,
rx=2.4,Yx=.35 with theta in[-8,8], Chebyshev degrees12,20,32 and angular
Gauss orders64,96,144. Require last-degree relative tensor agreement1e-4
with1e-12 absolute floor. Then compare theta limits12,16 with angular
orders216,288, at degree32; require1e-4 last-tail refinement. Preserve
both sector contributions and any cancellation. Failures remain failures;
improved evaluation requires a prospective repair, not looser thresholds.

Independent regulator checks and a second post-boundary observation are
next if this succeeds. A nonzero or converged isolated post-boundary
value does not prove the full shared-contour product or canonical cut.
The independent review must challenge that distinction and provide the
constraint/projector terms in the full-range identity before promotion.

## First Degree Failure and Evaluation Checks

The initial degree20-to32 tensor change is about.0033, failing1e-4.
The theta12-to16 tail check passes. Preserve these grids; refine degree
to48 and64 at theta limit16 and angular288, with the same1e-4 target.
Check angular order384 independently at degree48. If floating-point
finite-part amplification prevents convergence, retain that failure and
increase arithmetic precision, not the tolerance.

The closed/raw and old SciPy/hypergeometric bitensors differ by about
2e-5 in one post-antipodal test. Do NOT choose one merely by convenience.
Compare both with the independently differentiated50-digit full kernel
at three complex observation/source cases (early, Z about-2, Z about-4).
Require1e-9 relative accuracy for the candidate implementation; preserve
the original branch's errors. Earlier code was not qualified on this
new post-antipodal domain and must not be silently rewritten in its
archived reports.

For an independent removed-regulator control use the Fermi strip
theta in[-4,4],Z in(-infinity,1.3]. It contains both causal cuts; it is
not the full angular integral. Integrate the full COMPLEX closed kernel
at eta=.02,.01,.005,.0025, not its sharp algebraic discontinuity. Split Z
at-1.2,-1,-.8,0,.8,1,1.2,1.3, with a rational map for the negative tail.
Use32,48,72 Gauss nodes per radial panel and angular96. Keep the actual
source-side Lorentzian raising and measure. Require last-grid1e-4
relative tensor agreement. Compare with an independently calculated
finite-part value on the same theta strip, without fitting either result.
Regulator convergence and spatial quadrature are separate checks.

## Floating-Point Amplification Repair

The degree48-to64 change passes1e-4, but the trace residual worsens from
about1e-6 to5e-6, so this is NOT accepted as stable spectral convergence.
Retain the ordinary-double branch. Evaluate the smooth source and direct
time-row contraction in extended precision, using the analytic global
initial derivative F_U and an explicit Chebyshev cosine transform with
extended-precision pi. Form rational moments in that same precision.
Recheck degrees32,48,64 at theta limit16/angular288 and angular384 at48.
Require the unchanged1e-4 refinement and an added1e-7 trace diagnostic.
Check the collapsed contraction against the original tensor implementation
away from cuts. If precision remains inadequate, use arbitrary precision;
do not count a noisy polynomial sequence as a physical result.

The first collapsed-contraction control failed by10%-16%: it used
sinh(Y-Yx) where the derivative convention requires sinh(Yx-Y).
Keep the wrong-parity branch as an explicit diagnostic, reverse that
sign consistently, and rerun the unchanged local and spectral checks.
The first extended-grid values are invalid implementation diagnostics,
not physical results. No numerical target or source sign is adjusted.

## Prospective Boundary-Arrival Chart

At T=arccoth(rx), use horospherical coordinates with0<Z<=1,w real:

```text
X0=[rx^2(1+w^2)+Z^2]/(2rx Z),
X2=[rx^2(1+w^2)-Z^2]/(2rx Z), X1=w,
r=sqrt(1+X2^2), Y=Yx+atanh(X1/X0),
r dr dY=X2/Z dZ dw.
```

This rescales the noncompact coordinate with Z; a fixed unscaled
coordinate quadrature would miss the widening boundary region as Z->0.
The wedge contains the whole causal support. There is no Z<-1 sector
at this exact time. Assess the source-contracted asymptotic at Z->0
before assigning the spectral endpoint value; the candidate bound is
O(Z) after full w integration, with an integrable O(w^-2) tail.
Map w=v/(1-v^2),v in(-1,1). Check invariant and Jacobian independently.

Evaluate degrees16,24,36 with noncompact-coordinate Gauss orders96,144,216.
Use the unchanged1e-4 refinement and1e-7 trace criteria. At fixed degree36
check angular order288. Validate the radial endpoint by sampling
Z=.1,.03,.01,.003 at angular216/288; do not infer a uniform bound only
from those samples. The full contour/canonical identity remains open.

## Failed Critical Endpoint and Analytic Repair

The proposed vanishing critical endpoint failed: degree16,24,36 gives
Jtt approximately .158,.238,.357, despite a tiny trace residual. Angular
refinement is stable. The radial smooth coefficient approaches a nonzero
constant. The zero endpoint branch is retained as an explicit diagnostic.
Independent review (25)-(26) identifies the expanding angular region and
its nonzero limit, agreeing with the parent's rescaled T5 calculation.

Write Csrc=sum_j w_j(2ch_j^2+1)/(8sh_j^5),
L=[(1+a^2)cosh(Yx)+1-a^2]/(2a), A=Csrc/L^3, N=rx^2-1.
The actual rescaled angular smooth endpoint is
`-15 A/rx * (1,1/N,0,1/N^2,0,0)` in the usual six components.
This follows from the leading T5 contraction and the exact integral
of1/(1+w^2); it is not fitted to an extrapolated numerical join value.
Use this endpoint in the SAME16/24/36 and216/288 refinement checks,
and verify the endpoint asymptotic against decreasing positive Z.
Do not use trace alone as a convergence certificate.

For a second post-arrival observation use T=.8 with unchanged rx,Yx.
Compare degrees32/48/64, angular288/384 and theta limits12/16 under
the same1e-4 refinement and1e-7 trace thresholds. This is an additional
sample, not a uniform-in-time error bound or full modular integration.
