# Independent Published Response Comparison

Previous goal turn: progress (acquisition and coupling/mode audit). This batch
compares exact common spin rows, with no interpolation or new detector fit.

## Results

Fractional discrepancy below means the Euclidean norm of the projected
response difference divided by the projected METRICS response norm. Projection
removes the Kerr mass/spin tangent, in the previously specified equal-fractional
frequency/rate metric, not an observed covariance.

| Spin | Taylor2 discrepancy | Pade11 discrepancy | METRICS surviving fraction |
| --- | --- | --- | --- |
| 0.2 | 0.00911969 | 0.01035031 | 0.330164 |
| 0.5 | 0.216682 | 0.306796 | 0.352324 |

Both METRICS cases have augmented local rank three. A nonzero direction
outside the mass/spin tangent persists in the independent published calculation.
This is confirmation of a known model's local identifiability, not discovery
or evidence that the signature is observable in current data.

At spin 0.5 the discrepancy is much larger than the propagated published
numerical diagnostics. The latter componentwise envelope is approximately
[6.48e-7,7.04e-6,8.66e-7,6.72e-6] per unit q. These diagnostics are neither
statistical confidence intervals nor complete physical error bounds, and do
not include the slow-spin model's uncertainty. No significance is assigned.

## Inputs And Verification

[Chung and Yunes v2](https://arxiv.org/html/2406.11986v2), appendix Tables 1/2,
supplies the polar 220/330 rows. Its numerical diagnostics use backward spectral
differences. The 330 uncertainty entry at spin 0.2 lacks an imaginary-unit
label in the retained HTML; its components are therefore left unavailable.
No silent repair or claim about the original PDF is made.

Structured column checks and separate manual transcription agree for all four
complex frequencies. Apply the previously action-derived conversion /16.
Kerr samples are the frozen qnm results, not newly tuned values. Source,
baseline-script and Kerr hashes are checked. SVD and least-squares projections
agree within 1e-13; applying the new projector to the old responses reproduces
the frozen projected responses. Offline exact report replay passes.

The independent object is the published METRICS calculation, not a solver
rerun by us. Manual/HTML agreement is only a transcription check. The report
retains raw uncertainty strings, table/row identifiers and input hashes.

## Decision

Do not use the slow-spin Pade approximation as a precision prediction at
moderate spin. Its internal Taylor/Pade comparison is not a substitute for
this external comparison. Neither a detection nor a quantitative exclusion
of EdGB follows. Older numerical controls and heavy-field closures stand.

Next qualify METRICS itself across the needed spin range using its tabulated
values and numerical/background convergence evidence, while requiring an
event with independent 330 information before committing to inference.
Resolve the ambiguous uncertainty from the versioned PDF if that row becomes
needed for a quantitative error budget. Do not obtain high-spin sensitivity
by treating the current two-point comparison as a global model error bound.

    .venv/bin/python scripts/edgb_metrics_comparison.py --verify

Artifact: `data/derived/edgb-metrics-comparison-v1/report.json`.
All jobs terminal. Goal active/incomplete; no new physics.
