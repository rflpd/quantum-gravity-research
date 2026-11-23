# Exact-root boundary-profile attribution

## Control

For all4retained projection states, evaluate error relative to the exact
manufactured field at r=rH*(1+epsilon), where rH=1+sqrt(1-a^2) is computed
at working precision for the saved binary64 spin. Use epsilon=1e-5,1e-7,1e-9
and u=.173,.683,.9983. This removes production x=1 as the distance origin.

At the exact root, retain each field's value,u and uu errors to define a
radially constant boundary profile. Radial,rr and ru entries of this profile
are zero. Evaluate fresh linear actions of full error, boundary profile and
their difference separately. Save signed epsilon^2-scaled components and check
unscaled closure. This is a local attribution, not a globally admissible profile.

## Result

All9points/4states agree at40digits between100/120working precisions.
Unscaled closure maximum6.114597053422784e-88, below the preset1e-50gate.
Full replay recomputes and matches every record and report exactly.

Representative state0maxima over angles/components, after epsilon^2scaling:

| epsilon | Full | Boundary profile | Remainder |
| --- | --- | --- | --- |
| 1e-5 | 1.41580464195e-13 | 1.41209453892e-13 | 3.71010302967e-16 |
| 1e-7 | 1.41207072710e-13 | 1.41203354572e-13 | 3.71813823739e-18 |
| 1e-9 | 1.41203330761e-13 | 1.41203293579e-13 | 3.71821864746e-20 |

States1/2/3show the same leading behavior; all are retained. At epsilon1e-9,
state3full/boundary/remainder maxima are1.41203330761e-13,
1.41203293630e-13,3.71313658821e-20. Maxima alone are not signed sums;
the per-component records supply the exact numerical closure check.

The frozen boundary profile accounts for nearly all of the rescaled error in
this sample. The growth persists with the exact-root distance definition, so
the production boundary's last-bit radius discrepancy is not sufficient to
explain it. The shrinking scaled remainder is consistent with a less singular
contribution, not an analytic proof of a particular Laurent expansion.

## Limits and next test

This is numerical boundary attribution, not the requested eventual analytic
leading-coefficient derivation. Separate the contributions of horizon nullness
and other boundary relations using the known field jets; compare predicted
signed leading amplitudes with these retained results. A diagnostic profile
removal may test the attribution but must not be promoted to a global fit.
Check regular-coordinate tensor components before drawing any conclusion
about curvature or physical regularity. Current frame scaling is not invariant.

No accepted source fit, physical black-hole solution, theory falsification or
new physics.24reserved physical-validation points remain untouched.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_boundary_attribution.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_boundary_attribution.py --verify
```

Both exit0,9workers for9points. Artifacts:
`data/derived/sgb-manufactured-boundary-attribution-v1/`,9point records and
full report with all4states, precision pairs, closures and provenance.
All prior projections and failed fits are unchanged.
