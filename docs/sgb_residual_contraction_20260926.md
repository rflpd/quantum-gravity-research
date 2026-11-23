# Fixed-input residual arithmetic audit

## Question

Can evaluation of a fixed saved solution explain the failed degree26 fit
replay? Keep binary64 cache operators, targets, basis entries and fitted
coefficients fixed. Compare four routes on all25 interior and16 corner holdouts:

```
expanded_double:       (operator @ basis) @ coefficients - target
jets_double:           operator @ (basis @ coefficients) - target
jets_extended:         same jet-first route, extended accumulation throughout
expanded_extended_sum: saved double expanded operator, extended final sum
```

Extended arithmetic uses NumPy longdouble with nmant=63 on this machine.
It is not arbitrary precision. At the largest expanded/extended discrepancy
in each region, independently sum the same fixed inputs with mpmath at90digits.
No refit, source recomputation, analytic horizon correction or coefficient
modification is performed. Input fingerprints cover coefficients, basis arrays,
operators, targets and points.

## Results

The ordinary expanded route reproduces all saved cached residual maxima.
Maximum scaled component differences from the extended jet-first route:

| Angular degree | Expanded double, interior | Expanded double, corner | Jet-first double, corner |
|---|---:|---:|---:|
|26|3.42871e-12|4.41294e-10|5.05223e-9|
|30|2.21437e-12|5.85088e-10|1.88774e-9|
|34|4.63804e-12|8.22061e-10|7.30541e-9|

The previously failed interior fit replay changed by1.50109e-10. For the
degree26 saved solution, the measured contraction-order effect is about44
times smaller. These fixed-input evaluation routes do not explain that failure.
This is a bounded negative result, not proof of which earlier stage changed.

At selected interior reference points, extended arithmetic differs from90digit
fixed-input sums by at most1.263e-15 after scaling; selected corner differences
are at most9.286e-13. Ordinary expanded double differs by up to8.216e-10 at
the selected corners. Extending only the final sum still leaves errors of
about3.33e-10 there: errors can already enter in forming the expanded operator.
Ordinary double jet-first evaluation can be worse than the expanded route.
Do not adopt a multiplication-order change as an untested accuracy fix.

The largest corner discrepancies involve the mixed radial/angular component
near x=.9997. Global corner residual maxima remain of order1e-6 even with
extended accumulation, so this arithmetic change does not cure the physical
equation residuals. The current experiment uses uncorrected cached-fit metrics,
not the high-precision horizon-corrected diagnostics.

## Verification and limits

The new audit replay passes unchanged tolerances and input fingerprints match.
The previous fit replay failure remains valid and retained; this successful
audit is not a replacement for it. The test excludes errors in basis generation,
cache/source assembly, constraint projection, the least-squares solve and
truncation. The mpmath references certify agreement for fixed input numbers at
selected points only, not accuracy of the underlying metric or equations.

## Next action

Instrument the degree26 fit stages with fingerprints of constraints, nullspace,
expanded/reduced operators, normalized design, RHS and coefficients, and retain
all repeat outcomes. Compare coefficient changes and their propagated residual
effects without overwriting saved controls or relaxing tolerances. Use a
deterministic/high-precision residual check to distinguish fitting variation
from reporting arithmetic. Then repeat the planned radial sequence with the
corrected infinity formulation. No qualified metric, QNM result or new physics.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_residual_contraction_audit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_residual_contraction_audit.py --verify
```

Output and provenance: `data/derived/sgb-residual-contraction-audit-v1/report.json`.
All original fits, failures and other variants remain untouched.
