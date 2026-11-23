# NS5 Mixed Cubic and Boundary Audit Protocol

Frozen after the primary cubic report and before this audit. The primary
report is pinned at b9379bfa48c9fde464f085b23b15b94db66ed8aefe097a8ceb5dc7fe036c0326.
Its accepted thresholds are not changed. This audit tests different
derivative combinations, especially the small corrected v-only response.

At N256,512 evolve v-only inputs (0,0,h,0), h=.02,.01,.005, in raw and
radial-corrected coordinates. Twelve independent cases, up to12processes.
Reuse the primary report's u-only, equal-sign and opposite-sign endpoints.
Global field parity gives the centered mixed third differences

```text
T_002(h) = [q(h,h)-q(h,-h)-2q(0,h)]/h^3,
T_022(h) = [q(h,h)+q(h,-h)-2q(h,0)]/h^3.
```

Here the arguments denote only f_u/f_v coefficients. Use both .01 and .005
to cancel leading h^2 contamination by (4T(.005)-T(.01))/3. Check against
the hierarchy with tolerance max(1e-5,.001*abs(target)). Check the raw and
corrected v-only third derivatives similarly from the .02/.01/.005 nested
amplitudes. Do not infer a tensor correlator from these classical responses.

Independently test the analytic incoming boundary two-form using the full
parent edge current and centered differences of independently integrated
nonlinear boundary fields. Use local coefficients(.02,.01), epsilon1e-5,
N2048,4096 for each leg. This is a one-dimensional derivative audit, not
another bulk grid. Require fine analytic/numerical discrepancy below1e-5
and below the coarse discrepancy. Keep derivative-sensitive errors explicit.

Preserve the primary report unchanged. This reuses its nonlinear integrator
and is NOT a different bulk PDE implementation or external scientific review.
Save a separate replayable report, focused tests, and any failure as evidence.
