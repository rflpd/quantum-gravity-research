# Fixed numeric component-weight control

## Question and setup

Could recomputing component-RMS normalization at each degree explain the
angular-refinement reversal? Compute the26/26 design norms once, save their
exact binary64 values, and reuse them for angular22/26/30 at radial26.
Keep the source/operator cache, constraint formulation, r^4 scaling and
rcond1e-11 unchanged. Column equilibration still follows each design matrix;
the numeric component weights do not. Degree26 reproduces the reference.

`weights.json` records the eight norms in component order tt,tphi,rr,uu,ru,ur,
phiphi,phit and hashes their generating script/report. Every fit saves both
its native norms and the norms actually used. Exact equality of all used norm
lists is asserted. The two non-reference fits use separate single-threaded
workers after the reference norms are generated.

## Results

| Angular degree | Corrected exterior max, native weights | Corrected exterior max, fixed weights | Corrected horizon max, native | Corrected horizon max, fixed |
|---|---:|---:|---:|---:|
|22|2.33783e-5|2.30982e-5|4.10321e-3|3.97075e-3|
|26|3.21950e-7|3.21950e-7|1.40081e-4|1.40081e-4|
|30|4.02391e-6|4.34959e-6|5.79789e-4|5.91761e-4|

These use identical analytically corrected12-point exterior probes and the
same three horizon angles at offset1e-10. At degree30, fixing weights worsens
the exterior maximum by about8.1% and the horizon maximum by about2.1%.
The degree26 coefficients and checked metrics are unchanged. There is no
restoration of monotonic residual convergence.

The degree-dependent normalization was not merely a common overall scale:
after normalizing native/reference norm ratios by the tt ratio, the degree22
ratios range1..1.313 and degree30 ratios about.826..1. This experiment therefore
does change the relative component weighting. It still leaves the reversal.

## Interpretation

Changing component normalization with degree is not sufficient to explain or
cure the observed reversal on these checks. This does not exclude every
possible weighting pathology or prove another cause. The fits remain full
rank and unqualified. No new physics or acceptable metric convergence is
established; retain both variants and the worsening results.

## Verification

All fit replays, the degree26 reference check, saved-weight comparison, both
horizon scan replays, all three exterior audit replays and the aggregate
comparison replay pass unchanged tolerances.90/110digit horizon runs with
complex steps1e-45/1e-55 agree at saved50-digit precision. Corrected horizon
profiles and fresh exterior tensor evaluations reuse the prior audited helpers.
They are internal numerical cross-checks, not external scientific validation.

## Next bounded batch

Keep the degree30 representation, frozen numeric weights, radial training
nodes and angular coverage fixed. Increase the angular training-node count
from24 to36, generating a separately hashed source/operator cache. Evaluate
against the same corrected horizon/exterior holdouts, never fitting them.
If density improves results, repeat one density control before claiming
convergence. If not, audit source/operator noise and solve sensitivity at the
actual training nodes. Treat near-axis coverage changes as a separate
experiment, not part of this density test. Do not escalate degree again yet.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_weight_angular.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_weight_horizon.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_weight_horizon.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_weight_exterior.py --lmax 22
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_weight_exterior.py --lmax 26
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_weight_exterior.py --lmax 30
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_weight_comparison.py
```

Each accepts `--verify`. Outputs and hashes are in
`data/derived/sgb-fixed-weight-angular-v1`, `sgb-fixed-weight-horizon-v1`,
and `sgb-fixed-weight-exterior-v1` under the same derived-data directory.
Prior variants and failures remain intact.
