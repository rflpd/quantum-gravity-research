# Orientation sensitivity, calibration degeneracy and lane closure

Date: 2026-09-24. Prior batch made progress by evaluating a provisional
fixed-ratio diagnostic. This batch tests its assumptions; no discovery.

## Same-data orientation check

Original prior p(i)=sin(i)/2 on [0,pi]. Alternative p(i)=1/pi. The exact
importance factor is 2/[pi*sin(i)], with every other prior unchanged.
Both densities integrate to one. The ratio diverges at endpoints; the
finite released sample cannot certify its unsampled tail behavior.

Using the existing four R values and approximate SBF model:

| R | Isotropic I(R)/I(1) | Uniform-angle I(R)/I(1) |
| ---: | ---: | ---: |
| 0.6 | 0.71554 | 0.39008 |
| 0.8 | 0.87664 | 0.56089 |
| 1.0 | 1 | 1 |
| 1.2 | 0.38511 | 0.99903 |

These are within-prior comparisons, not evidence ratios between orientation
models. A uniform-angle prior is an intentional sensitivity case, not a
better astrophysical population prescription. At R=1.2 its concentration
count is 1057.5, largest row contributes 1.526%, and largest 100 rows 19.88%.
The isotropic counterparts are 4425.9, 0.0323%, and 3.23%. No independent
MCMC ESS or sampling-error calibration is established by these numbers.
Do not interpret the difference between 0.99903 and 1 as a physical ordering.
The broad conclusion is substantial prior sensitivity, not a detected signal.

## Exact scalar-calibration degeneracy

Define the calibration convention by h_model=c*A/(R*d), where A contains
the waveform and orientation, d is EM distance, and c is a common positive
amplitude-response multiplier. Nominal-template effective distance is R*d/c.
Thus the distance likelihood measures R/c, not R and c independently.

In log parameters (log R, log c), the effective-distance Jacobian is [1,-1],
rank one with null direction [1,1]. Simultaneously scaling (R,c) leaves
the predicted waveform and the reweighted diagnostic invariant. Three
deterministic pairs pass sample-weight equality checks at machine precision.
No prior or plausible range for c has been invented. This is a common-scalar
component of calibration only, not a treatment of frequency-dependent,
detector-dependent response or changes to the waveform generation theory.
Independent calibration information can break the degeneracy.

## Decision

Close this GW170817 single-source discovery pilot. Retain it as a reproducible
consistency exercise. Neither the four-point diagnostic nor its sensitivity
supports a robust deviation. This does NOT exclude modified gravity, certify
GR, locate a global optimum, or establish a limit on quantum gravity.
The small published-figure discrepancy and missing calibration marginalization
remain recorded, not solved. Do not expand the R grid, acquire more versions
of the same samples, or treat another prior variation as an independent test.
Reopen only for genuinely new independent information or a specified physical
prediction that these data can distinguish with a justified likelihood.

## Verification

`scripts/gw170817_ratio_sensitivity.py` calls the full prior pilot and source
checks, reproduces all four isotropic values to 1e-14, integrates both angular
priors, checks scalar-calibration invariance, and verifies the rank/null vector.
Output: `data/derived/gw170817-distance-v1/sensitivity.json`.
Exact offline replay passes with `--check`. No shared code changed, no full
project suite run, no external review. No new sources retained or jobs running.
Cumulative source bytes remain 3,743,173,359. Standing research goal open.

## Next bounded research question

Return to the unexecuted assessment in
`black_hole_prediction_selection_plan_20260921.md`, NOT to production or
the already-completed heavy-curvature/species controls. The local selection
report says no candidate passed all production gates; that remains true.

Assess whether the proposed full-field, leading-curvature/gradient correction
to coupled ell=2 absorption of a hypothetical nonextremal magnetic black hole
has a concrete novel observable and a controlled physical regime. First freeze
one physical model, fixed inputs and the unknown Wilson coefficients. Compare
the closest cached primary equations and at most four targeted new full texts.
Deliver an explicit novelty/control/work-budget go/no-go table, not a generic
literature survey. Use the existing full-correction checklist to expose missing
terms, not as authorization to run a new scattering grid.

Budget: at most25MiB new sources,50MiB generated output,ten aggregate CPU-minutes
for a frozen analytic check if needed; one serial download,100GiB free floor.
No installations, external author-code execution, paid work, outreach or deletion.
If novelty or control cannot be established in this gate, defer production and
state the missing condition. A matter-loop correction alone is not a proof of
quantized gravity or unification. No passing candidate is presumed.
