# Q1024 Component Refinements

Preserve the first Q1024 pilot. Recompute base using source64,
transition128, eta multiplier1, low-radial192 and base q/k bands.
Independently change source80, transition256, eta multiplier2,
low-radial256. Also run jointly finer q bands and k orders48,128.
No other settings change in independent tests. Require each relative
response change<1e-4; require recomputed baseline agreement<1e-8.

Three processes, four BLAS threads each via launch environment.
Retain every coupled momentum term. Report analytic q/k tail and
exact-arithmetic series bounds separately from empirical differences.
Passing numerical gates is not a rigorous total error certificate.
After this audit, return the prescribed metric derivative to its actual
state/action ledger; do not label it an entropy correction or time-join
canonical momentum.
