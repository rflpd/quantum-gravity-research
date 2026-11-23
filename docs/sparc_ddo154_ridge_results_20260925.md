# Finite Ridge Results And Impact-Study Closure

## Result

Four frozen literal-model large-core states, sixteen attempted mass steps:
fourteen valid exact forward evaluations and two prior-boundary stops. The
combination logM/3+2logc-log10(f(c)) is conserved to2.40e-14or better at all
valid steps. No clipping, prior adjustment, fitting or new sampling occurred.

The local derivative ridge survives finite parameter changes. At seed10401,
row19747(logM12.5691,logc.05713), reducing logM by .5dex, a factor3.162in mass,
changes the total predicted speed by at most .020971km/s (.0477%). The fixed-GP
curve-distance-squared is5.66e-6, and actual loglikelihood changes by .001608.
Positive .25/.5dex steps have no solution within the original concentration
prior; the combination reaches logc=0at logM12.6927.

Other examples for -.5dex mass steps:

| Seed / row | Maximum speed change, km/s | Relative change | Fixed-GP curve distance squared | Diagonal curve distance squared |
|---|---:|---:|---:|---:|
|10401 /20082|.240287|.456%|.001626|.634659|
|10402 /20528|1.140145|2.280%|.062393|15.172219|
|10402 /20007|.138815|.299%|.000236|.206383|

The GP and diagonal distances answer different fixed-covariance questions;
neither is a confidence level. The largest difference above illustrates why
independent-error mass conclusions do not automatically survive correlated-noise
modeling. Actual loglikelihood changes across all fourteen valid steps range
approximately-.1301to+.3642, with all nuisance parameters held fixed.

Along each conserved combination the upper mass allowed by the concentration
prior is logM13.2328,12.6927,13.1062and12.8617respectively. These are limits of
the chosen asymptotic-combination paths, not fitted mass limits or hard limits
on the complete model's likelihood. No global posterior/prior-sensitivity
calculation was performed. The conclusions concern the literal supplied formula,
not the density-consistent model or every galaxy.

## What This Establishes

Finite parameter changes can produce almost indistinguishable curves at these
diagnostic states, and the prior can stop continuation of that direction. This
supports withholding a precise halo-mass correction from the local impact study.
It does not establish the correct posterior tail probability or explain every
sampler discrepancy. The selected states themselves came from unqualified
posteriors, not independently established astrophysical parameter estimates.

The separate density-consistent region-weight discrepancy remains a failed
precision target, not a detected anomaly: the preceding nominal propagation
gave1.73combined errors. Do not reinterpret that result as new physics.

## Campaign Decision

Close the CURRENT SPARC/DDO154 impact-refinement campaign at its documented
precision and resource limits. This is a branch closure, not completion or
pausing of the overall quantum-gravity research objective.

Retain the locally verified ancillary pISO formula discrepancy and unsent review
packet. Its algebraic question is concrete and separable from the unqualified
GP impact study. No change to published conclusions, robust fitted mass ratio,
GR violation or quantum-gravity discovery has been established. Do not launch
more sampler variants, partition grids, larger live counts or new galaxies to
try to force this result into a discovery. Reopening needs a specific independent
methodological advance or production-code clarification, not another seed.

Next broader task: reassess the existing route ledger against the actual goal.
Build a finite hypothesis-to-observable comparison from existing records: what
quantum/gravity effect is predicted, what classical/nuisance alternatives mimic
it, what numerical scale is observable, and what public likelihood/input exists.
Select no new compute campaign unless it has a derived discriminatory prediction
and an explicit sensitivity/identifiability gate. Do not count classical halo
implementation work as progress toward an experimentally supported unification.

## Provenance

`data/derived/sparc-ddo154-ridge-v1/`: frozen input/source hashes, selected row
identities, original and displaced parameters, exact curves, distances,
loglikelihood differences and boundary-stop records. Sources were rehashed
after execution. Script `scripts/sparc_ddo154_ridge.py`; protocol in the matching
`ridge_protocol_20260925.md` document.85SPARC tests discovered:83pass,2mpmath
dependent skips in the isolated environment. New tests cover identity/finite
root solving, prior-boundary rejection and covariance-weighted separation.
All jobs finished. No downloads or deletions; failures and raw draws retained.
