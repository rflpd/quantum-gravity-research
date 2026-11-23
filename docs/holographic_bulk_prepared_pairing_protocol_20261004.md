# Actual Distinct-Leg Initial Einstein Pairing

October 4, 2026. Prospective protocol for the next prepared-pairing gate.
Use the unchanged compact cylinder preparation and compact advanced probe,
not a modular derivative of the preparation or an oscillator surrogate.
This is one necessary initial-pairing calculation, NOT the original
two-vertex diagram, its Green-identity defect, or a physical kernel proof.

## Fixed Fields and Conventions

Poincare coordinates (t,z,x), g=z^-2 diag(-1,1,1), orientation dt dz dx.
The original wedge at t=0 is z>0,x>0. Scalar F is the reflection-even,
gapped cylinder source of holographic_bulk_join.py, with BALL=tan(pi/8).
Its angularly integrated representation has

```text
u=[sqrt(2)(1+z^2+x^2-t^2)+2x]/(2z), v=t/z,
F=integral_0^2 ds j(s) sum_+/-
 [2a^2+w]/[16(a^2-w)^(5/2)],
a=u cosh(s+.5) +/- i v sinh(s+.5), w=u^2+v^2-1.
```

Probe q_A and its normalization are unchanged from
holographic_bulk_compact_pair.py: j_P=bump(s;1,.3)bump(b;2,.3).
For the STATE VARIATION and i-commutator convention set
h_E/G=-(3/sqrt(2))H[F], h_R/G=+(3/sqrt(2))H[q_A].
For the mixed insertion instead of state variation, reverse the first
sign. No entropy modular weight is applied.

Use the explicit ordered five-term P current already fixed by the Ward
audit. For A=H[F], B=H[q_A], define
S^{da}=A^{df}B^a_f-B^{df}A^a_f. The earlier Codazzi identity predicts
16piG omega_P(A,B)=div S/2. Compare a DIRECT five-term current (computed
from analytic scalar third jets) with its independently integrated
boundary tensor. Do not define the volume current by differentiating S.
All quantities reported below are divided by G, including k_E*k_R/G^2=-9/2.

## Prospective Checks

1. Derive scalar jets through third order without finite differences.
   Prepared jets use exact differentiated angular integrands and the
   coordinate map; probe jets use derivatives of the delta-root integral.
   Compare values/gradients/Hessians to the existing independent helpers
   and selected third derivatives to high-precision differentiation.
   Require local relative residuals <1e-9 (third derivatives <1e-7).
2. Direct five-term current versus raw-current/2 and div S/2, with both
   fields' TT and Codazzi checks: normalized residuals <1e-9.
3. Finite initial rectangle z in [.65,1.05], x in [1.8,2.2]. Use volume
   and each of four boundary faces independently at orders 24,40,64;
   probe source order256, prepared order64. Compare order64 with probe384
   and prepared96. Finest full identity and each aggregate's quadrature
   and source refinement must be <1e-6, using the current/boundary scale
   for cancellations. Record nonzero finite-region pairing; omit the
   boundary improvement as a negative control, not a changed definition.
4. Exhausted initial-slice boundary controls at z=.2,.1,.05,.025;
   x in [0,4], top z=1.4. Exact probe support kills the other three faces.
   Use x order256/probe512/prepared64, with independent x384 and
   probe768/prepared96 refinements. Require each boundary control <1e-5
   relative refinement. A z^6 bound is an ANALYTIC obligation; numeric
   decay ratios alone cannot establish the full limit. Do not impose a
   nonzero physical diagram or a zero finite-cutoff target.
5. Freeze reports, provenance, all failures, full JSON replay and focused
   tests. Seek internal analytic challenge of the prepared Cauchy map,
   global initial-boundary bounds and meaning of a vanishing pairing.

The compact probe has t=0 support .4<=x<=3.6,z<=1.3 and is identically
zero near the original entangling surface x=0. Its source time gap and
the prepared Euclidean gap suggest F=z^3 f_3+O(z^5),q=z^3 q_3+O(z^5)
with smooth uniform tangential jets on the remaining compact x range.
Then sqrt(-g) S^{z0}=O(z^6). This candidate argument must be independently
challenged before accepting a full bare-pairing zero. It does not imply a
zero source-volume defect, zero selected diagram, or zero full entropy.

## Scope and Next Decision

Only the specified inverse's initial data have been matched. Establish
the finite ORIGINAL cap/fold Green identity with both projector sources
before equating a boundary pairing with the selected double integral.
The nonzero cap join away from the initial slice remains. Keep prepared
RT data, all gauge charges, both stress contractions, ordered regulator
limits and the entire same-order/state-map ledger. Internal agent review
is not external validation or a novelty certification.
