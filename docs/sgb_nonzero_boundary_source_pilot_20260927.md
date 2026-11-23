# Exact Nonzero-Boundary Source Pilot

## Completed Batch

The previous boundary-identity pilot was concrete progress but had no sources.
This batch independently constructed sources at six frozen training indices:
0,864,1727,1989,2204,2312. The target remains c=1,k=1/10 with its algebraic true
horizon R=1+sqrt(1-a^2), not the rounded production radius p.

Source protocol, frozen before evaluation:
`docs/sgb_nonzero_boundary_source_protocol.json`.

## Exact Algebraic Construction

At the production rational spin and coordinates, the Kerr background entries
are rational. The target metric perturbation and its derivatives lie in
Q(t), where t^2=d=1-a^2. Symbolically differentiate the metric first, then
reduce each of its112 entries to h0+t*h1 with exact rational coefficients.

Reduction uses polynomial inversion modulo t^2-d. Every entry checks the
exact polynomial identity numerator-(h0+t*h1)*denominator == 0 modulo t^2-d.
Thus all672 pilot entries reconstruct exactly; no numerical tolerance is used
for this identity. The positive square-root branch selects the outer horizon.
An integer-square-root check of the reduced rational numerator/denominator
confirms d is positive and not a rational square for this spin.

Apply the existing exact rational tangent-Ricci implementation separately to
h0 and h1, then combine their sources as source0+t*source1 by linearity. The
report retains both exact rational coefficients of all eight source components
and all112 metric entries at each point. No source is obtained from a fitted
spectral coefficient vector or design matrix.

## Controls And Numerical Comparison

Six exact controls cover a rational constant, t, t^2, t^3,1/(1+t), and a
conjugate product. All pass. A deliberately corrupted reciprocal decomposition
fails the reconstruction identity as required.

The independent numerical route differentiates the analytic scalar fields
using mpmath, applies the production jet-to-metric map, and computes complex-step
Ricci. All six points have nonzero exact sources and pass:

- Source agreement at60 serialized digits between100/120-digit evaluations
  and the recombined exact algebraic result.
- Maximum normalized metric-derivative difference:2.904e-101, rounded upward.
- Maximum normalized source difference:7.333e-95, rounded upward.
- Both errors satisfy the preselected1e-70 gate. Normalization is
  abs(actual-exact)/(1+abs(exact)), not pure relative error for tiny values.

Build65702 and full reconstruction replay19085 both exited0; the complete
report matches exactly. The two routes share geometry and index conventions,
so this is not external physical validation or an independent theory result.

## Artifacts

`scripts/sgb_quadratic_source_algebra.py`: exact reduction and controls.
`scripts/sgb_nonzero_boundary_source_pilot.py`: source construction/comparison.
Report: `data/derived/sgb-nonzero-boundary-source-pilot-v1/report.json`.
SHA256:
`fc74ced279dcd402043c82c8bfe8262f0a22439adce920de628365130521a815`.
All source/metric coefficient pairs, precision outcomes and provenance hashes
are retained. Existing targets, scripts and earlier failures remain unchanged.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_source_pilot.py --verify
```

## Next Batch

Build/replay the full2313-point cache with32 workers and exact agreement with
these six pilot records. Preserve exact quadratic coefficient pairs and d,
not a misleading rational-only source format. For the subsequent RHS, verify
binary64 rounding at two independent high precisions before using cached
decimal values. Freeze the fitting/weight-audit protocol before any new fit.

Only the six-point source pilot is qualified here. No fit, proof of exact
constrained-map representation, general boundary qualification or physical
source prediction exists for this target yet. The parameter c remains an
implementation asymptotic parameter, not an established electric/ADM charge.
No new physics or GR/quantum bridge has been established.
