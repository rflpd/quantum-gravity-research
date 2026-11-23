# Separate horizon-relation diagnostic arms

## Fixed comparison

Starting from each of the4projection-control states, apply4prespecified profiles:
nullness alone, nullness plus constant-kappa, nullness plus constant-omega, and
all3relations. Profiles use the existing native horizon formulas; coefficients
come from measured boundary defects, not residual fitting. Constant values use
the existing u=0reference convention, not forcibly zero horizon charges.

Evaluate at3angles and exact-root relative offsets1e-5,1e-7,1e-9. Retain mixed
equation components and all16ingoing components. Check the intended relation
changes and preservation of the other relations for each arm, together with
known ingoing Kerr background and tensor roundtrip gates1e-60.

## Results

All100/120precision arrays agree at40digits. All boundary/transform checks pass.
The nullness-only arm matches the preceding control exactly. Full reconstruction
of all12state/angle cases,3offsets and4arms reproduces the records/report exactly.

Maximum absolute ingoing equation-error component over all states and angles:

| Relative offset | Nullness | Nullness+kappa | Nullness+omega | All3 |
| --- | --- | --- | --- | --- |
| 1e-5 | 3.917406e-5 | 6.484822e-8 | 3.917401e-5 | 6.704616e-8 |
| 1e-7 | .003921912 | 2.123009e-6 | .003921906 | 6.710906e-8 |
| 1e-9 | .392195684 | .000212236 | .392195118 | 6.710969e-8 |

The kappa arm suppresses most remaining sampled growth. Adding omega as well
removes the observed growth over this range, leaving an error near6.71e-8.
Omega alone on top of nullness does not remove the dominant remainder. This
is a controlled numerical attribution to boundary-relation leakage for this
manufactured target, not proof of an analytic pole coefficient or a continuum
regularity bound. Maxima are not additive signed contributions. No arm is
selected as a replacement for a global source fit.

The corrected field is not equal to the known target; the remaining error is
not zero. Improving boundary diagnostics cannot by itself establish accurate
interior equations, asymptotic charges, or a physical black-hole solution.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_horizon_relations.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_horizon_relations.py --verify
```

Both exit0,12workers for12independent state/angle cases. Artifacts:
`data/derived/sgb-manufactured-horizon-relations-v1/`, case records and report
with allarms, precision pairs, checks and source hashes. Original states and
failed physical/manufactured fits remain unchanged.

## Next direction

The benchmark now motivates a prospective test of imposing these relations
within the native field representation, not merely correcting a final field.
First audit the linearity, identity-on-compliant-fields, boundary preservation,
and asymptotic effects of the existing profile operator. Only after those checks
should a new, separately versioned global benchmark design compose the operator
with the basis and be refitted against the unchanged direct source. Preserve
the original matrix and all failures; do not claim a fix from this local control.
Use inspected diagnostic points during development;24reserved physical points
remain untouched. No new physics or qualified metric.
