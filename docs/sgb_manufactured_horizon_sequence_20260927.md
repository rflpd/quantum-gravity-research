# Near-boundary manufactured-error sequence

## Prespecified diagnostic

Evaluated all4retained projection-control states on the unchanged manufactured
target at offsets1-x=1e-3,1e-4,1e-5,1e-6,1e-7,1e-8 and angles
u=.173,.683,.9983. No best-state selection. Use the existing fresh operator on
candidate-minus-target, with90/110working precision and40saved digits. All
24field-error jets and8equation-error components are retained at every point.

## Results

All precision comparisons pass. Full18point/4state reconstruction reproduces
the records and report exactly. All sequence maxima occur at u=.683,
component4 (mixed Ricci (1,2)). Representative maxima:

| 1-x | Original projection | Fixed step3 |
| --- | --- | --- |
| 1e-3 | 1.71123186348e-7 | 1.68553214223e-7 |
| 1e-4 | 1.44873871010e-5 | 1.44844969112e-5 |
| 1e-5 | 1.41577636365e-3 | 1.41577343968e-3 |
| 1e-6 | .141240800691 | .141240797763 |
| 1e-7 | 14.1207044585 | 14.1207044556 |
| 1e-8 | 1412.03669284 | 1412.03669284 |

All intermediate states are retained. At the final decade, error growth factors
are approximately99.99761for every state. Multiplying the final error by
(1-x)^2 gives about1.41204e-13. This finite sampled behavior is consistent
with inverse-square growth; it is not a proof of an asymptotic pole or a fitted
physical law. The leading sampled growth is nearly unchanged by the three
projection corrections despite their improved coefficient accuracy.

## Interpretation and limits

The experiment shows severe near-boundary amplification of the represented
target error in the chosen coordinate equation components. It does not indicate
a physical black-hole singularity or new physics. Offsets refer to production
x=1, not the exact Kerr horizon. The saved p is binary64; exact-root and regular
coordinate checks are still needed. Frame scaling is not an invariant norm or
a regular near-horizon tetrad. A small correction's linearized coordinate error
can be large in such components without this establishing physical curvature
divergence.

Next derive the leading equation-error coefficient from the measured boundary
jets and compare its sign/amplitude with the rescaled sequence. Keep value,
angular-derivative and radial-derivative contributions signed. Test whether
boundary-condition leakage accounts for the common leading term; do not assume
this from matching growth alone. A regular-coordinate check must precede any
claim of physical significance. No global source fit or boundary correction is
accepted by this diagnostic.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_horizon_sequence.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_horizon_sequence.py --verify
```

Both exit0,18workers for18points. Artifacts:
`data/derived/sgb-manufactured-horizon-sequence-v1/`, point records and report
with all4sequences and provenance. Original projection/control/failed-fit
artifacts are untouched.24reserved physical-validation points remain unseen.
No qualified metric, continuum convergence or new physical finding.
