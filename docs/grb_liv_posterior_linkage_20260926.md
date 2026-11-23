# Single-burst posterior linkage

## Decision

The variance-driven likelihood previously diagnosed is consistent with one
actual deposited posterior, not merely the released demo's behavior. This is
a bounded implementation/release linkage, not independent confirmation of
the physical model, all32bursts, or the published hierarchical constraint.
No new-physics limit or discovery is claimed.

## Selection and provenance

GRB080916C was selected alphabetically, before inspecting its posterior.
Only its linear-LIV posterior was acquired,150014bytes/15000samples:
https://github.com/Shen-Shi/GRB_LIV_Hierarchical/blob/c011b56c18c40fac5a5931e877b9ab59c064db1c/Data/posteriors_cubicspline_DU25/result_subL_n1_cubicspline/GRB080916C_posterior_samples.txt

Git blob0127b65778f7832ef291d1ddcc20427d2265733c matches pinned inventory.
SHA256 d9976737aebb443771e35dc97704404e73e41a756555d12c76332afec334ec10.
Receipt/raw file: `data/raw/grb-liv-one-posterior-v1/`.
Initial parse rejected a non-comment header; corrected reader explicitly
checks `log10(E_QG,1)` before parsing. No original modified or failed output
overwritten. All37earlier source/data checksums also reverified.

## Calculation

`scripts/grb_liv_one_posterior.py` uses the fixed no-LIV spline residual and
the author's scale-dependent variance. Uniform prior in log10(E_QG/GeV) on
[0,20], as in the pinned linear-LIV prior_transform. Deterministic trapezoid
quadrature at4001and8001points, not a nested-sampling rerun.
For161points over[12,20], stable likelihood agrees with reviewed source
functions within1.43e-14. Source/independent paths share SciPy spline routines.

The numerically integrated normalization-only envelope below12 contributes
at most approximately1.70e-28 relative to computed posterior normalization
under this likelihood. This is a numerical envelope estimate, not a formal
interval-arithmetic certificate. It uses the fact that the Gaussian residual
term cannot increase log likelihood. It avoids reliance on catastrophic spline
subtraction at extremely small scales; it does not change the prior.

| Quantile | Deterministic8001points | Deposited samples |
|---|---:|---:|
|5%|14.16616647|14.15980795|
|50%|16.74889291|16.74163450|
|95%|19.67488884|19.69156925|

Empirical CDF supremum distance0.00496669. No KS p-value assigned: deposited
resampling dependencies/effective sample size are not independently known.
Grid doubling changes5%quantile5.06e-6, others below3e-10. Log evidence of
this conditional one-parameter prescription is-11.358642522 at both grids;
not a comparison with the paper's population evidence or an independently
marginalized intrinsic-spline evidence.

Full report: `data/derived/grb-liv-one-posterior-v1/report.json`.

## Prior control

With everything else fixed, uniform log-energy priors ending at18,20,22 give
medians15.74934,16.74889,17.74889 respectively. Their5%quantiles are14.09808,
14.16617,14.22705. At large scale the propagation variance vanishes and the
likelihood approaches a nonzero plateau, so the posterior upper tail depends
on the imposed endpoint. These are diagnostics, not proposed physical priors.
No-LIV corresponds to infinite scale, not a finite point in these priors;
posterior mass below a conventional scale must not be equated to posterior
odds against a separately specified no-LIV model.

## Stop and next gate

Append this linkage to the unsent note; do not expand into32posterior replays
or claim the entire paper refuted. A publishable methodological conclusion
requires independent review of measurement semantics, spline treatment and
which physical assumptions justify the propagation-only variance. No contact
is authorized/sent. For a discovery campaign, new independently constrained
source information or a different observable is required; this analysis cannot
manufacture identifiability by increasing sampling or threads.

Previous batch qualified a failed lensed-blazar shortcut. This batch supplies
new numerical linkage to the released posterior. All processes terminal;
goal active, no discovery or external review.
