# Actual Fixed-Cap Join Protocol

October 4, 2026. Prospective, before join numerics. Continue the active
bulk-reconstruction goal from the disjoint Euclidean exchange. Compute
the actual compact-source join, not another source-free oscillator.

## Definitions

Use complete corrected TT kernel and observation-first ordering from the
exchange review. For observation (T,rx,Yx)=(.2,2.4,.35), initially use
the finite initial-slice rectangle r in[1.2,6],Y in[-2,2]. Retain the
tensor indices and source-side Lorentzian raising explicitly.

The exact finite cap endpoint pair is

```text
J_eta = i integral rho d rho dY
        [U(T-i eta)^{tb} partial_b F(+i eta)
         -U(T+i eta)^{tb} partial_b F(-i eta)].
```

The common-initial-data regulated proxy instead uses partial_b F(0).
Compute BOTH, not assuming equality at finite eta. The actual reflection
source has Ft(0)=0 but not Ft(+i eta)=0. Under a well-defined distributional
boundary value, convergence of smooth source jets can justify a common
limit; numerical equality at a few eta is not that proof.

Use eta=.12,.08,.04 initially, Gauss orders32,64,96 on the rectangle.
Require finest successive-grid agreement1e-5 relative in tensor norm,
with1e-12 absolute floor. Record nonconvergence without changing targets.
Then use local light-cone-adapted integration if uniform grids fail, with
that change prospectively specified. Do not label finite-rectangle or
finite-eta values as the physical removed-limit result.

## Actual Source Evaluation

The source is globally angularly uniform, so independently reduce its
angular integral before spatial quadrature. In global embedding variables

```text
U=((1+a^2)r coshY+(1-a^2)sqrt(r^2-1)cosht)/(2a),
V0=sqrt(r^2-1)sinht,
V2=U^2+V0^2-1,
A_plusminus=U cosh(s+.5) +/- i V0 sinh(s+.5),
F=integral_0^2 ds j(s) sum_plusminus
     (2A^2+V2)/(16(A^2-V2)^(5/2)),
j(s)=exp(-s-1/s-1/(2-s)), a=tan(pi/8).
```

Derive gradients by differentiating this expression, keeping complex
source time. Check against the existing plane-source sum with BOTH bra
and ket terms, not twice a real part at complex time. Use global orders
32,64,96 and plane orders(32,64),(64,128) at several interior points,
including t=0,+i*.08 and realt=.2. Require1e-7 relative norm agreement,
and check derivatives independently by high-precision differentiation.
No source profile or normalization is adjustable.

## Tensor and Physical Controls

Check generic observation kernel against the archived fixed-observation
implementation, high-precision differentiation, trace and conjugation.
Both endpoint fluxes must have their Wick factors translated before
combination. Use all six symmetric observation components. Retain
quadrature errors, source convergence and failed evaluation branches.

For T<arccoth(rx), the initial-slice causal ball is compact away from the
Rindler horizon and conformal boundary. Assess this geometric reduction
independently before using it to localize the distributional calculation.
Increasing rectangles at finite eta is a different test, not automatic
justification for interchanging infinite-domain and eta limits.

The selected causal fold, surface matching, full same-order interacting
ledger, state map, feasibility and total unfitted comparison remain open.
A nonzero finite-regulator join neither proves a nonzero physical join
nor a discovery. Freeze source/code/review receipts in a replayable report.

## First Uniform-Grid Failure and Composite Repair

The first uniform rectangle rules do not meet the frozen1e-5 refinement
bound. Preserve their32,64,96-point outputs. The source's independent
global/plane values and gradients agree to3e-14 at the selected points;
the local generic kernel agrees with the archived implementation.
The failure is therefore treated as unresolved spatial quadrature, not
evidence for a removed-limit join. Before further runs split r at
1.2,1.5,1.8,2.2,2.7,3.5,4.5,6 and Y at
-2,-1,-.5,-.1,.1,.35,.6,.9,1.3,2. Use16,24,36 Gauss nodes per panel,
without changing the integration rectangle or refinement criterion.
Retain all outputs. Only converged finite-regulator values may feed the
later limit study; a failed case remains failed if these rules do not
resolve it.

## Prospective Regulator Refinement

The composite rules meet the original rectangle-refinement criterion at
eta=.12,.08,.04, including both exact endpoints and frozen-initial-data
versions. They differ substantially at finite eta. Next evaluate the
SAME rectangle and panels at eta=.02,.01 with orders36,54,80 per panel;
require successive-grid agreement1e-5 as before. A further eta=.005 is
allowed only after those controls pass, with a new prospective resolution
choice, not by silently reporting an unconverged extrapolation.

The global-source32-node gradient misses1e-7 at the real-time control
point (1.08888e-7). Preserve it as a failed coarse check. The64-to96
refinement is below6e-13 and the64-node plane/global comparison below3e-14;
production remains64, with the original targets unchanged.

## Second Spatial Failure and Prospective Causal Polar Chart

The eta=.02 composite54-to80 refinement passes (<1e-7 tensor norm),
but eta=.01 fails (about5e-4). Do not proceed to.005 with that rectangle
rule or describe its.01 output as converged. Preserve both cases.

For the compact-support distributional test, introduce a real initial-H2
polar chart about the observation's projected center:

```text
K=sqrt(1-(rx^2-1)sinh(T)^2), A=rx/K,
B=sqrt(rx^2-1)cosh(T)/K,
X0=Acosh(chi)+Bsinh(chi)cos(theta),
X2=Bcosh(chi)+Asinh(chi)cos(theta),
X1=sinh(chi)sin(theta),
r=sqrt(1+X2^2), Y=Yx+atanh(X1/X0),
zeta=Kcosh(chi), r dr dY=X2 sinh(chi) dchi dtheta.
```

The light cone is chi=acosh(1/K). Use a smooth radial window identically
one for chi<=.55 and zero for chi>=.8, with standard exp(-1/u) smoothstep
between them. This compact disk is inside the wedge. Its causal support
is untouched. It is a different FINITE-regulator integral from the
rectangle, not permission to overwrite those outputs. Equality of their
removed limits requires distributional support and exterior control.

Split chi at0,.2,chi_null-.1,chi_null,chi_null+.1,.55,.8 (sorted).
Use radial/periodic-angular orders(16,32),(24,48),(36,72) at
eta=.04,.02,.01,.005. Require the SAME1e-5 tensor-norm spatial refinement
between the last two grids. Keep exact cap endpoint and frozeninitial
variants. Validate the chart invariant and Jacobian independently before
interpreting results. Varying the window is a separate future check.

## Prospective Finer Localized Limits

All four polar24-to36 refinements pass1e-5, including eta=.005
(about3.1e-6); the direct rectangle.01 failure remains retained. Next
use radial/angular orders(48,96),(72,144),(108,216) at eta=.0025,.00125.
Use the unchanged window first, then compare the finest result with a
second smooth window identically one through.65 and zero at.95. Both
windows contain the causal ball and remain inside the wedge. A change
in finite-eta value is expected; record its scaling, not exact equality.
No extrapolated value may be called an analytic evaluation or a certified
physical coefficient. Keep1e-5 spatial tolerance; regulator errors and
window errors are separate from spatial-grid error.

## Prospective Direct Actual-Source Cap Ward Check

Validate the endpoint sign against a DIFFERENT integral: actual cap volume
U:H[F] on tau in[.12,2pi-.12],r in[1.8,3],Y in[.1,.6], observation
(.2,2.4,.35), observation tensor leg rr. Evaluate at source time t=-i tau
with no additional observation regulator. In Lorentzian tensor components
the scalar contraction equals the Euclidean one after paired Wick factors.
The radial/Y fluxes use U_L^{ab}partial_bF, whereas the tau flux is
i U_L^{tb}partial_bF. Retain all six faces. Compare volume and boundary
at Gauss orders16,24,36, requiring finest relative disagreement1e-5.
Record the error caused by replacing exact endpoint gradients with F(0).
Differentiate the angularly reduced source to second order analytically
and check its Hessian and scalar equation independently before using it.
This is finite-domain identity validation, not proof of removed limits.

The first cap run stopped before producing a result: the radial face
measure vector was multiplied without its tensor broadcast axis, raising
ValueError for shapes(n,) and(n,3). Add the explicit last axis and rerun
the unchanged calculation. This is an implementation failure, not data.

## Prospective Regulator-Free Finite-Part Evaluation

The independent review derives the complete algebraic discontinuity on
K<=Z<=1, including its canonical half-integer distributional extensions.
Implement its direct tensor coefficients(6), contracted with the actual
initial gradient as in(2), not only timelike pointwise values. Angularly
average the three SMOOTH coefficient functions h_j(Z) multiplying
(1-Z)_+^(-j-1/2), j=0,1,2. This is an independent route without eta.

Approximate each h_j on[K,1] using Chebyshev-Lobatto degree12,20,32, with
periodic angular orders64,96,144. Integrate each polynomial exactly as a
finite part: writing u=1-Z=L v, L=1-K, compute the moments of
T_n(2v-1) v^(-j-1/2) by exact integer polynomial coefficients and rational
moments 1/(k+1/2-j), then multiply by L^(1/2-j). Use Fraction arithmetic
for moment formation, avoiding cancellation of huge floating coefficients.
Require finest-degree tensor agreement1e-6, plus an independently refined
angular grid. Record all individual j contributions and cancellation.
The extrapolation from finite eta is NOT used as an input or fit target.

Compare the resulting fixed limit with each previously converged eta
sequence and both windows, recording the errors divided by eta. The
review's O(eta) estimate has an unevaluated constant; numerical agreement
does not supply a rigorous interval. Validate the spectral integration
on explicit constant/linear/quadratic finite-part moments before claiming
the physical isolated join. Test the review's separate small-T prediction
atT=.1,.05,.025 with the same actual source, keeping any discrepancy.

The direct cap36-point volume/face discrepancy is1.63225e-5, narrowly
FAILS the frozen1e-5 target. Keep that output; add order54 on the same
domain, with the same source order and tolerance. The time faces already
converge, but the cap-volume result must not be declared passed yet.

## Saved-Report Metadata Failure and Repair

All21 mathematical/report gates passed, including the54-point cap check.
The first saved v1 report then failed strict row replay: Python tuples
for rectangle bounds/panels become lists in JSON. The mathematical
values did not change. Preserve v1 and all nine of its provenance input
files under its inputs directory, with the original hashes checked.
Return JSON-native lists for those metadata fields, add regressions for
both the original failure and corrected row replay, and create v2 rather
than overwrite v1. Recompute and replay the full v2 report; preserve all
previously frozen physical targets and failures.
