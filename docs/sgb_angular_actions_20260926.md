# Angular Fitted-Vector Checks

Both new angular fits pass the unchanged1e-9 scaled-action gate on all16
prescribed stored-operator rows. Exact dyadic products are the reference;
the actual solve vectors, saved column scales and recovered decimal
parameters are used. Both full audit replays pass exact report equality.

| Angular degree | Max product action error | Max solver action error | Max recovery error |
| --- | --- | --- | --- |
| 26 | 2.396005437e-14 | 1.325469120e-11 | 2.381247499e-64 |
| 34 | 1.813257774e-14 | 1.199587292e-11 | 1.803020639e-64 |

The inherited checker requires reference, emitted, product-delta and
final-delta strings to agree at40 digits between100/120 working precision.
Recovery differences are reported at120 digits and checked against the
action gate, not required to agree at40 digits when their size is1e-64.
Source subtraction and established component scaling are included.

This checks numerical actions for sampled stored equations. It does not
certify all rows, fresh continuum operators, invariant residuals or
resolution convergence. No physical qualification follows from passing.

## Artifacts

Script: `scripts/sgb_angular_action_check.py`, reusing the established
radial action checker with degree-specific inputs.
Reports: `data/derived/sgb-angular-fit-v1/angular-{26,34}/action-check.json`,
including signed rows and source/input hashes.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_action_check.py --lmax 26 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_action_check.py --lmax 34 --verify
```

Both completed successfully. Original fits and negative controls unchanged.

## Next

Run angular-aware native raw exterior and diagnostic corrected-horizon
probes at90/110 digits, then the18 validation points frozen in
`docs/sgb_angular_test_protocol.json`. Retain degree30 as the reference
and compare all three angular resolutions using consistent decimal
coordinates. Do not tune on validation outcomes or label improved maxima
alone as convergence. No angular physical probes or new physics in this
batch; earlier radial nonconvergence remains unresolved.
