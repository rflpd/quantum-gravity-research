# Propagation identifiability, not a precision forecast

## Model and independent calculation

For the verified propagation model in
[Eq11](https://arxiv.org/html/2605.27227v2#S2.E11), hold background shape fixed
and suppose redshifts are independently known. Write
`log D_GW = log F(z) - log H0 + log R(z)`.
With L=log(1+z), e=exp(-n*L), R=Xi0+(1-Xi0)*e, the derivatives with respect to
(log H0,Xi0,n) are

`[-1, (1-e)/R, (Xi0-1)*L*e/R]`.

Our independent finite differences agree with analytic derivatives to maximum
absolute error3.79e-11. The fixed redshifts are0.1,0.5,1; numerical rank uses
relative singular-value threshold1e-10. Scope and code hashes are retained.

## Structural results

| Benchmark (Xi0,n) | Three-parameter Jacobian rank | Unconstrained directions |
| --- | ---: | ---: |
| GR (1,2) | 2 | 1 |
| Illustrative non-GR (1.2,2) | 3 | 0 locally |
| Zero-n limit (1.2,0) | 2 | 1 |
| Intersecting limits (1,0) | 1 | 2 |

Zero-n limits lie outside the released n>=0.1 prior and are mathematical checks,
not additional fitted posterior cases. Local full rank at the single non-GR
benchmark does not establish global uniqueness or practical detectability.

At Xi0=1 the n derivative vanishes identically. Even adding an independent H0
anchor leaves rank2: changing precision cannot identify n at exact GR. This
does not make GR untestable; a physical departure can be tested without
identifying an irrelevant shape parameter under the null.

Repeating one redshift three times gives rank1. More measurements there improve
precision only along measured combinations. To first order at low redshift,
`log D_GW = log F - log H0 + n*(Xi0-1)*z`; the two shape derivatives are
proportional, so this approximation measures their product rather than each.

Log-distance contrasts between distinct redshifts cancel H0 exactly. They
retain two independent shape directions at the chosen non-GR benchmark, but
only one at GR. An unknown common multiplicative calibration adds a column+1,
exactly opposite the log H0 column; absolute H0 then requires calibration
information. These claims assume the stated background shape and redshifts,
not an unrestricted cosmology or unknown host identification.

## What this changes

Do not invert a regular three-parameter Fisher matrix at GR or treat all three
parameters as identifiable there. Do not infer a sensitivity in percent from
the unweighted singular values: no measurement covariance was supplied.
Singular-value magnitudes depend on parameter coordinates.

Next evaluate whether publicly released GW distances with independently
established host redshifts can supply the required redshift range and
calibration information. Start with a bounded primary-source inventory of
host-confirmed standard sirens, separating secure hosts from proposed
associations and population-inferred redshifts. Require downloadable distance
likelihood/prior information and peculiar-velocity treatment. Before fetching
large strain products or fitting, decide whether those actual measurements can
identify even a one-parameter propagation departure with the other assumptions
declared. If available redshifts cannot provide leverage, record a no-go instead
of treating future or hypothetical measurements as current evidence.

This is known-model identifiability, not new physics, a discovered equation,
or a quantum-gravity bridge. It directs the next data choice. The full goal
remains open; heavy-curvature findings unchanged, prior exact-replication and
toy-uncertainty branch decisions remain in force.

## Reproduction

Script `scripts/gw_propagation_rank.py`; artifact
`data/derived/gw-propagation-rank-v1/result.json`; scope
`docs/gw_propagation_rank_scope_20260924.md`. Analytic/finite-difference,
rank, contrast, calibration and exact replay checks pass.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_propagation_rank.py
```

No sources acquired, packages installed, observations fit or jobs left running.
Cumulative retained-source bytes remain3,709,357,139.
