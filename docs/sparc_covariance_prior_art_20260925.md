# Covariance Prior-Art Gate

Primary sources checked online on2026-09-25:

- [Posti2022, arXiv2211.06460](https://arxiv.org/abs/2211.06460): Gaussian-process
  treatment of correlations in rotation-curve decomposition. This idea is
  established prior art, not our discovery.
- [Chase et al.2026, MNRAS stag981](https://academic.oup.com/mnras/article/549/3/stag981/8691590),
  published23May2026, corrected/typeset4June2026:134SPARC galaxies, NFW and pISO
  halo models. Their fitted correlation parameters can absorb other systematic
  errors; they treat characteristic amplitude/scale estimates as upper limits.
  Distance and inclination are fixed in the main analysis. The data-availability
  section links Posti's fitting routines and states that their modified code is
  in supplementary material. These are not independently measured covariance
  matrices supplied for our selected curves.
- [Posti's author notebook](https://lposti.github.io/MLPages/gaussian_processes/2022/11/02/gp_rotcurves.html)
  is linked by the paper; code not yet acquired or audited in this batch.

## Next bounded work

Acquire the author notebook and2026supplement if accessible, preserving URLs,
hashes and versions. Do not execute downloaded code before inspection. Extract
kernel definitions, likelihood normalization, priors, parameter conventions,
selection and fixed/free nuisance choices. In particular, check stellar
mass-to-light conventions against the actual code, not a copied equation alone.

Compare these models explicitly with our fixed-RAR conditional model. A result
under NFW/pISO with fixed geometry is not directly a RAR evidence comparison.
Classify covariance as externally measured, instrument-propagated, or inferred
jointly with model residuals. A fitted flexible process may describe missing
physics as well as noise; it cannot establish which explanation is correct.

Only after that audit select a bounded reproduction target and a falsifiable
physical alternative with an identifiable signature. Avoid an open-ended loop
of synthetic covariance variations without a path to observational constraints.
