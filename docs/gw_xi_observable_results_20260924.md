# Finite-redshift propagation diagnostic

## Model and verification

Verified [Eq11 and its stated limits in the primary paper](https://arxiv.org/html/2605.27227v2):
`R(z)=D_L_GW/D_L_EM=Xi0+(1-Xi0)/(1+z)^n`. GR gives R=1;
small n can also suppress finite-redshift departures despite large Xi0.
This is a phenomenological propagation model, not a complete quantum-gravity
theory or a test of modifications to wave generation.

Applied this expression to intact joint posterior rows in the two published
results and the previously defined shared-H0 filtered array. Never multiplied
independently marginalized Xi0 and n samples. Scope frozen in
`docs/gw_xi_observable_scope_20260924.md`; script `scripts/gw_xi_observable.py`;
artifact `data/derived/gw-xi-observable-v1/result.json`.

Both source SHA256 values verified again. GR, z=0 and n=0 checks pass.
Finite-difference derivative matches n*(Xi0-1), direct/stable formulas agree,
and every finite-z value lies between1 and Xi0. Exact full-result replay passes.

## Pointwise descriptive intervals

Entries are5% / median /95% quantiles of R, NOT simultaneous confidence bands.
Redshifts are fixed evaluation points, not measured redshifts of individual
dark-siren events. These are transformations of published same-data results,
not our independent inference.

| z | Narrow H0 | Wide H0 | Wide restricted H0 |
| --- | --- | --- | --- |
| 0.1 | 0.918 / 1.003 / 1.140 | 0.887 / 1.019 / 1.234 | 0.924 / 1.010 / 1.154 |
| 0.5 | 0.818 / 1.009 / 1.326 | 0.750 / 1.054 / 1.572 | 0.827 / 1.030 / 1.376 |
| 1.0 | 0.787 / 1.012 / 1.402 | 0.707 / 1.069 / 1.739 | 0.788 / 1.038 / 1.487 |

All displayed intervals include1. This is not a Bayes factor, calibrated
frequentist GR test, or proof of GR. It provides no new-physics finding.

## Tail interpretation

The predefined Xi0>2 tail contains146 narrow,790 wide and116 restricted-wide
rows. Respectively43.15%,50.89%,67.24% of these have n<0.5.
At z0.1 their median R values are1.078,1.096,1.069: a large asymptotic Xi0 is
not equivalent to a comparably large nearby propagation-distance ratio.
It is also not correct to dismiss every high-Xi0 row: their95% R quantiles
at z0.1 reach1.244,1.447,1.206. Full tail quantiles are retained.

The shared-H0 versus narrow finite-z CDF distances are0.0642,0.0685,0.0698.
These do not eliminate the earlier consistency question. Hidden likelihood/
constraint differences and Monte Carlo tail behavior remain unresolved. No
IID significance test or claim of identical posteriors is made.

## Next scientific gate

This closes the descriptive transformation batch. Before another acquisition,
derive which distance-versus-redshift patterns could distinguish propagation
from a changed H0, using the same verified model. At low z the ratio slope
is n*(Xi0-1); test sensitivity across redshifts and the degeneracy at GR with
analytic derivatives plus independent finite differences. Treat it as an
identifiability/experimental-design calculation, not a forecast with invented
detector uncertainties. Its purpose is to identify what independent redshift
or distance information would make a physical deviation falsifiable. Do not
repeat posterior transformations on arbitrary redshift grids looking for a
more dramatic interval.

Replay:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_xi_observable.py
```

No source acquisition, installations, deletion or running jobs. Cumulative
retained-source bytes3,709,357,139. Exact replication remains deferred, toy
uncertainty branch closed, heavy-curvature findings unchanged. Goal remains open.
