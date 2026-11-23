# Nullness-only manufactured control

## Fixed diagnostic

For all4projection states, compute exact-horizon error jets relative to the
unchanged manufactured target. Let K=a^2(1-u^2)/(rH^2+a^2u^2) and
D=-deltaH1+K(2deltaH2-deltaH4). Build D,Du,Duu from boundary jets.
Apply only the existing H1profile f(r)D, with
f=3rH^2/r^2-2rH^3/r^3. Its coefficients are fixed by the nullness defect,
not fit to residuals. Check corrected nullness at the horizon directly.

At epsilon=(r-rH)/rH=1e-5,1e-7,1e-9 and3fixed angles, evaluate fresh before/after
equation-error tensors. Lower the mixed tensor's second index with background
g and transform to ingoing coordinates including u-to-theta conversion. Check
the transformed background against the known ingoing Kerr metric and the full
tensor round trip. No original coefficients or fits are changed.

## Results

All100/120precision arrays agree at40digits. Full9point/4state replay matches.
Before-correction scaled mixed arrays match the prior exact-root attribution
records exactly at both precisions. Maximum check errors:

- Background metric transformation:2.3889474448479585e-83.
- Equation tensor round trip:1.5709099088952725e-89.
- Corrected horizon nullness:3.806912755973474e-116.

All are below the fixed1e-60gate. State0representative maxima:

| epsilon | Before epsilon^2-scaled mixed | After epsilon^2-scaled mixed | Before ingoing | After ingoing |
| --- | --- | --- | --- | --- |
| 1e-5 | 1.41580e-13 | 3.70032e-16 | .0115705 | 3.91741e-5 |
| 1e-7 | 1.41207e-13 | 3.70836e-18 | 115.686 | .00392191 |
| 1e-9 | 1.41203e-13 | 3.70844e-20 | 1156862.019 | .392196 |

All4states show the same qualitative result. The nullness profile suppresses
the leading sampled inverse-square mixed-error behavior, but a growing error
remains in ingoing components, roughly inverse-epsilon over the sampled range.
This is evidence that nullness leakage contributes the leading term, not an
analytic pole derivation or proof of complete horizon regularity. No scalar
invariant or global corrected solution is established.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_nullness_control.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_nullness_control.py --verify
```

Both exit0,9workers. Artifacts in
`data/derived/sgb-manufactured-nullness-control-v1/`:9point records and report
with nullness defects, before/after tensors, checks and source hashes. All
projection states and failed source fits remain unchanged and unqualified.

## Next

Attribute the remaining error to the other horizon relations using separate
surface-gravity and angular-velocity diagnostic profiles, retaining each arm
and its nullness recheck. Do not combine them silently into a claimed solution.
Compare the ingoing tensor behavior and signed components; any numerical
improvement remains a boundary diagnostic until a global benchmark refit
satisfies equations and independent checks.24reserved physical points untouched.
No new physics, qualified metric, or continuum convergence.
