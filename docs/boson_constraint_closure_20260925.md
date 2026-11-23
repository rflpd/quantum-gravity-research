# Boson Independent Constraint Gate

## Decision

Close the present chirp/phase-discriminator branch without further strain
downloads or parameter sweeps. The tested correction is known self-gravity,
not a new interaction. No observed cloud phase or independently calibrated
timescale constraint has been established for this project. This closes our
proposed test, not the general search for bosons or tests of quantum gravity.
Previous turn was progress: a fixed author-model phase check and nuisance fit.

## Tangent Calculation

Write normalized phase as c0+c1*x+A*log(1+x/s)+r*x/(1+x), expanded about
A=s=1 and r=0. Its five Jacobian columns are

    1, x, log(1+x), -x/(1+x), x/(1+x).

The fourth and fifth cancel exactly. Null direction is (0,0,0,1,1).
Thus phase alone has rank four, not five, at this expansion point. Positive
sample weighting cannot remove an exact null direction. This is a local
phenomenological Jacobian, NOT the full physical M/spin/boson-mass Jacobian.
Finite corrections can give higher-order distinguishability, as the previous
nonzero residual demonstrates. No global no-go is inferred.

An independent constraint on s adds rank; a constraint only on r-log(s)
does not. A unit row is a mathematical illustration, not an actual prior
or measurement precision. In the retained example, matching the correction
with the simpler model predicts delta(s)=-b/a=-0.0087250, versus the nonlinear
fit's -0.0085642. The roughly 0.9% scale change is NOT a required precision
threshold or a sensitivity forecast.

## Observational Gate

[LVK directed-search conclusions](https://arxiv.org/html/2608.11620v1)
report no cloud signal for the two targets. Appendix A computes depletion
time using a boson model and remnant inputs; it is not a separate measured
cloud timescale. The retained HTML and receipt are in
`data/raw/boson-chirp-sources-v1/`.

Remnant mass/spin information can constrain a physical model jointly with
boson mass and emission data. We have not propagated such a joint likelihood,
and must not call those measurements useless or exactly degenerate in every
model. But replacing s with a fixed model-derived number is not independent
evidence for a correction. A null search also supplies no measured cloud phase
to which this diagnostic can presently be applied. Published exclusions do
not become new detections by adding this identity.

## Artifacts And Verification

Script: `scripts/boson_constraint_rank.py`.
Output: `data/derived/boson-constraint-rank-v1/checks.json`.
Normalized design rank 4; ideal independent scale row gives rank 5;
null residual exactly zero. Two tests check weighted null invariance and
whether added constraints do or do not lift it. Nine tests across the three
boson batches pass. These are algebra/software tests, not independent physics
confirmation. No claim of a novel mathematical identity is made.

## Reopening Conditions And Research Direction

Require an explicit beyond-baseline physical parameter, a qualified observable
that distinguishes it from nuisance/model uncertainty, and public measurement
information sufficient to test that distinction. A detected cloud track with
appropriate independent constraints would be one possible input, not the only
one. Do not rerun these coefficient/rank examples as further research progress.
The next research selection must start from a different measurable discrepancy
or an explicit theoretical consistency condition, not another variant of this
closed statistic. Review prior closures before choosing it. Retain these small
artifacts and sources; no additional cleanup or redownload is needed now.
No significant independently checked finding; overarching goal remains open.
