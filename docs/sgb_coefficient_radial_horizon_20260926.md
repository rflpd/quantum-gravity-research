# Radial Horizon and Derivative Checks

## Scope

Previous batch made progress by finding worsening corrected exterior residuals
with radial refinement. This batch evaluates those same retained fits, without
refitting or overwriting the failed radial22 replay. Angular30 and radial22/26/30
remain fixed. Scripts are `sgb_coefficient_radial_horizon.py` and
`sgb_coefficient_radial_diagnostic.py`; outputs reside in
`data/derived/sgb-coefficient-radial-horizon-v1/`.

Horizon scans cover u=.137,.731,.9999 at exact-root offsets1e-8 and1e-10.
Both90digit/step1e-45 and110digit/step1e-55 versions use the same saved binary64
coefficients and analytic nullness/kappa/omega corrections. The 12 common
field probes use x=.071,.283,.571,.813,.987,.9991 crossed with u=.217,.887.

## Horizon Results

Signed ingoing covariant rr residual at offset1e-10:

| Radial degree | u=.137 | u=.731 | u=.9999 |
|---|---:|---:|---:|
| 22 | 3.089727e-7 | -1.149388e-7 | 4.028969e-6 |
| 26 | 7.472950e-7 | -8.762040e-7 | 2.936249e-6 |
| 30 | 6.434832e-8 | -4.986978e-7 | -6.334846e-6 |

The largest sampled component at this offset is rr at u=.9999 for every fit.
Its magnitude is nonmonotonic; its sign reverses at30. This is not convergence.
Finite-offset coordinate-component residuals do not establish an all-angle
horizon limit or invariant physical error.

## Field Differences

Maximum absolute successive differences across the 12 common probes and four
fields, after analytic corrections:

| Quantity | 22 to26 | 26 to30 |
|---|---:|---:|
| Value | 1.856e-10 | 7.619e-10 |
| r derivative | 9.034e-9 | 1.830e-8 |
| u derivative | 1.407e-9 | 1.139e-8 |
| rr derivative | 1.455e-6 | 3.594e-6 |
| ru derivative | 1.942e-7 | 2.625e-6 |
| uu derivative | 6.662e-8 | 5.730e-7 |

All six measures grow. Every derivative maximum occurs at x=.9991,u=.887
on this probe set. Largest value differences instead occur at x=.071 in H3.
For22->26, rr is largest in H3 and ru in H4; for26->30, rr is largest in H4
and ru in H3. Both uu maxima are in H2. Field numbering in the JSON is zero-based.
These are differences between approximate solutions, not truth-based errors.

## Verification

Both precision/step scans agree exactly in the saved50digit rr, metric-part rr
and source-part rr strings at all18 cases. Transformation/roundtrip/trace checks
are below1.206e-70 at90digits and7.133e-91 at110digits. Both horizon replays and
the field diagnostic replay pass. This does not clear the failed fit replay or
upgrade binary64 coefficients to high-precision fitted solutions.

## Next Controlled Test

Do not escalate resolution again. The deterioration concentrates in derivatives
near the horizon, where polynomial differentiation and boundary constraints can
amplify small coefficient errors. That is a hypothesis, not an established cause.
Decompose radial-mode contributions to these derivatives and compare the retained
radial22 original/replay pair with the22/26/30 refinement differences at identical
points. This will test whether the known solve variability is large enough to
explain the observed deterioration before modifying the basis or regularization.
No qualified metric, ringdown prediction or new physics has been established.
