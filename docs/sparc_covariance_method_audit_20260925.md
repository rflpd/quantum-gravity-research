# Covariance Method Audit

## Retrieved evidence

`data/raw/sparc-covariance-sources-v1/receipts.json` records the author HTML and
publisher minimal HTML, their SHA256 hashes, URLs, time and sizes. The standard
publisher endpoint returned403. Minimal HTML succeeded but exposed no supplement
download URL. Search indexed a supplementary ZIP label; its bytes were NOT
acquired. Do not infer the supplement is unavailable everywhere.

Pinned author notebook: revision `ccbe780606aa12bc996ea9c039b017a396d47d29`,
last notebook change9November2022;812752bytes, SHA256
`4e32ee6c9d4a762a6e1a3c1ef8491e02cee3256ef9b61a57bf48d09d26e01a67`.
Saved with commit metadata and receipts in `data/raw/sparc-posti-notebook-v1/`.
Notebook metadata says Python3.7.13; this is not a complete dependency lock.
Cells were inspected and parsed, not executed. Static function/cell hashes and
algebra checks are in `data/derived/sparc-covariance-method-audit-v1/results.json`.

## Posti notebook

[Author source](https://lposti.github.io/MLPages/gaussian_processes/2022/11/02/gp_rotcurves.html):
NFW mean, linear stellar M/L weighting of squared component speeds, gas squared
without preserving its sign. Cell31 adds a squared-exponential kernel in linear
radius to diagonal measurement variance. Kernel amplitude is variance, not
velocity standard deviation. Cell36 uses log10 halo mass Uniform[8,14], a
mass-dependent Gaussian concentration prior, stellar log-M/L Gaussians
(-.3,.2) and(-.15,.2), log kernel variance Uniform[-4,5], and log length
Uniform[-2,3]. It samples the bulge parameter even for the no-bulge example;
that parameter is then uninformative. Concentration-prior conversion must be
checked against its cited source before any literal replay. No geometric
nuisance parameters are sampled. BSD-style attribution is stated in the notebook.

## Chase article

[Publisher source](https://academic.oup.com/mnras/article/549/3/stag981/8691590):
134galaxies, fixed geometry, log-concentration Uniform[0,3], stellar widths.2dex.
Kernel velocity amplitude has log bounds[-2,2.5]; length[-2,3]. Its squared
amplitude matches Posti's variance convention. Selection requires acceptable
shape for either halo using5%-of-maximum errors, then at least10points; it is
not our selection. Rendered equations1,5,9,10 require checks: squared stellar
M/L, NFW parentheses, and base10 likelihood labels differ from conventional
mass/normalized-Gaussian expressions. These may be presentation issues, not
executed-code defects. The code supplement is needed to resolve them.

## Our deductions and decisions

At x=1 the rendered NFW auxiliary expression gives-.153426, whereas the
notebook's conventional expression gives+.193147. This algebra check concerns
the displayed expression only; it does not establish what produced the paper's
figures. Likewise, changing a stellar M/L factor from linear to squared changes
its contribution by a factor of two at M/L=.5. Gaussian base conversion also
requires a multiplicative1/ln(10), not just relabelling a natural logarithm.

Published additive covariance increases diagonal variance. Our fixed-marginal
correlation experiments do not replicate that method. Neither is an externally
measured covariance matrix. Our RAR mean, signed-force convention, shared D/i
priors, .1dex stellar widths and selected radii must remain explicitly distinct.
Do not silently adopt paper priors or count a GP fit as physical validation.

## Next bounded batch

1. Cross-check the2026rendering against versioned arXiv/PDF; make one bounded
   attempt to locate the publisher supplement or an author-hosted equivalent.
   Keep failed access receipts; no repeated identical403requests.
2. Audit the concentration-prior conversion against its primary reference.
   Specify literal-author versus physically corrected configurations separately.
3. Freeze one accessible single-galaxy reproduction target and numerical
   acceptance criteria before running a sampler. Check data identity first.
   Preserve full normalization and avoid transferring a calibrated result to
   different priors or a different selected sample.

This is methodological progress, not a new physical result. No author code was
executed, no new observation scored, and no active compute jobs remain.
