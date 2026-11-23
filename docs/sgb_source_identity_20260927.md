# Physical Source Identity Check

## Readiness Review

The preceding manufactured-field/boundary batch was concrete numerical-method
progress, not physical-source qualification. This batch inspected the existing
static action/source normalization, rotating conservation checks and source
precision audit rather than adding another manufactured metric target.

The existing rotating source check used finite differences at12 exterior points
and reached a worst final divergence5.73e-11. Its precision audit explicitly
left action derivation, scalar truncation and source differentiation separate.
Static on-equation conservation alone cannot detect every normalization error.

The omitted-heavy-curvature prerequisite remains closed in its recorded domain.
The saved `reach_20260918T165643078214Z.json` still has SHA256
`dca8057335debff589a9eacb62f570b37af2e18422b1de5ed91d671b3a2798e1` and reports
maximum positive normalized envelope1.0530652527629359531e-11, with decision
`RETAIN_AS_VACUUM_CALIBRATION_NOT_AN_ORDER_ONE_DISCOVERY_TARGET`. This was a
saved-result/hash inspection, not a new heavy-field calculation or broader
exclusion. Its original assumptions/remainder limitations remain unchanged.

## New Concrete Test

Frozen protocol: `docs/sgb_source_identity_protocol.json`.
Use the inherited action/source convention and test the predicted identity:

```text
nabla_nu (S_G)_mu^nu = (1/2) partial_mu(theta) [box(theta) + GB]
```

The existing source returns mixed Ricci source S_R, which is trace-reversed
to S_G BEFORE taking its divergence. Derivatives of source components are
computed with mpmath differentiation, then explicit connection terms are added.
This avoids tuning a finite-difference step to obtain agreement.

At fixed spin0.85 and(x,u)=(.027,-.923),(.683,-.923),(.9995,-.997), evaluate:

1. An off-equation scalar theta=1/r+u^2/r^2 with explicit analytic jets. Its
   expected divergence is nonzero, so the test can reject zero output and
   an overall factor-two source error.
2. The saved degree128/angular64 scalar interpolant, with its actual nonzero
   equation residual retained rather than assuming exact on-equation status.

p is the exact production binary64 radial scale; r=p/x is computed at working
precision and x/u use the specified exact decimal inputs. These nominal points
match an earlier audit region but are not identical binary-rounded coordinates.
No scalar coefficients, metric fits, equation weights or cutoffs were changed.

## Results

All six cases pass at80/100 digits. Maximum normalized identity error across
both precisions is4.869100437e-76, below the frozen1e-55 gate. All saved60-digit
divergence and prediction vectors agree across precisions; the1e-50 normalized
cross-precision gate passes. Normalization uses abs(delta)/(1+abs(prediction)).

| Scalar / x | Maximum divergence at100 digits | Scalar equation residual |
| --- | ---: | ---: |
| Off-equation / .027 |9.84095e-11|-3.40928e-7|
| Off-equation / .683 |0.0554089|-0.299979|
| Off-equation / .9995 |1.27114|-2.57758|
| Saved / .027 |1.07318e-22|4.80189e-19|
| Saved / .683 |2.93914e-16|8.00418e-16|
| Saved / .9995 |2.54521e-15|-2.77305e-15|

The zero-divergence prediction and doubled-source controls are rejected at all
three off-equation points by more than the preselected1e-30 threshold. Thus
this is not a zero-versus-zero conservation check. Build47402 and complete
replay15662 exit0 with exact full report equality.

For the fixed saved scalar, its nonzero source divergence agrees with the
predicted scalar-equation remainder. It is not merely numerical differentiation
noise. This does NOT bound amplification into metric errors, certify scalar
truncation, establish global conservation or exclude arbitrary conserved
additions to the source. The check shares geometry/source conventions and is
not a fresh independent variation of the action.

## Decision

No new evidence supports reopening the closed heavy-field reach scan or doing
more source-arithmetic polishing at these points. The physical source passes
this additional necessary consistency check. The next bounded task is a
fixed-baseline n26,L30 physical-source pilot using the validated corrected
design alongside its raw control, not selecting the best synthetic resolution.

Before fitting, freeze the physical source cache/rounding, scalar-input hashes,
source trace/index conventions and diagnostics. Use the saved scalar interpolant
without silently treating it as an exact scalar solution. Measure fresh metric
equation residuals and boundary behavior against the actual physical source;
do not substitute an artificial source or promote the metric directly to a
ringdown model. Keep reserved24 unused until an explicit holdout gate is frozen.

This is known-model consistency progress. No physical rotating metric, new
physics, observational discovery or GR/quantum bridge is established.

## Artifacts

Script: `scripts/sgb_source_identity.py`.
Report: `data/derived/sgb-source-identity-v1/report.json`.
SHA256:
`ba3722a2f914128391821ad6d6db3adeee066d25f7c306fe00e551c9e69c66aa`.
All signed divergence/prediction vectors, scalar residuals, precision records,
negative-control errors and source/input hashes are retained.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_source_identity.py --verify
```
