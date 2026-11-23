# Draft For Independent Review: pISO Formula Check

Status: local draft only, not sent or published. Request independent checking
of a specific supplied-code expression, not endorsement of a new-physics claim.

Current local impact-refinement campaign is closed at its documented limits.
Finite prior-respecting displacements confirm a near-degenerate high-mass
direction in selected literal-model states; some continuation stops at the
concentration prior. See `sparc_ddo154_ridge_results_20260925.md`. These checks
support withholding a precise fitted mass-correction claim, not changing the
independent formula question below. No external review or author contact occurred.

Further update: the conditional-region pilot completed all16fits but neither
full model passes its declared repeatability checks. Literal mass/concentration
interval endpoints disagree; density region probabilities fail the requested
precision. See `sparc_ddo154_partition_results_20260925.md`. Correlated-error
physical impact remains unqualified; the formula audit is a separate question.

Latest qualification update: the strengthened 800-live cross-method batch fails
for both pISO GP models. Random-slice interval comparisons fail and uniform runs
hit their cost limits. See `sparc_ddo154_crossmethod_results_20260925.md`.
The earlier pilot below is historical, not evidence of fully validated GP fits.

Update: two-seed nested-sampling GP pilots now pass their declared numerical
checks, separately from the failed NUTS pilots. GP mass intervals overlap broadly;
extreme-tail weights remain uncertain. See `sparc_ddo154_nested_results_20260925.md`.
This does not establish any change to the paper's principal conclusion.

## Exact source

Chase et al., arXiv2511.23106v2 ancillary `fit_nfw_iso.py`:
https://arxiv.org/src/2511.23106v2/anc/fit_nfw_iso.py

SHA256: `561c801378c6cf08edde6137b395a0e614c735634fd15dbab35bd189c22cbc92`.
Relevant functions: `jax_fc_iso` (line210) and `jax_vhalo` (line286).
The original GPL notice and source are preserved, unmodified, locally.

## Question

For rho(r)=rho0/[1+(r/rc)^2], x=r/rc, c=R200/rc, direct density integration gives

    V(r)^2/V200^2 = [1-atan(x)/x]/[1-atan(c)/c].

The supplied pISO branch appears to multiply this by R200/r. Is there an
additional convention that changes this interpretation? If not, did the
published calculations use this same expression, or a different production
revision? We would welcome either clarification or a correction to this audit.

## Local checks

Three reviewed pure ancillary functions were extracted without running module
setup or samplers. A NumPy evaluation in normalized units was compared against
independent SciPy density quadrature at3concentrations and5radii, with NFW as
control. NFW agrees to2.42e-11 relative; pISO mismatch follows R200/r to1.73e-11.
At.1R200, V^2 differs by10at identical parameters; this is not a fitted-mass claim.

`scripts/sparc_piso_formula_audit.py` and its raw records reproduce this check.
The source's squared gas convention was not changed for the impact pilot.

## Preliminary impact, carefully limited

DDO154 was chosen because it is the paper's worked example, not by residual
ranking. All12points exactly match CDS. With fixed geometry and the documented
independent-error priors, our qualified local posterior pilot gives chi-square
medians59.97(supplied pISO) versus23.19(density-consistent pISO), and a median
mass ratio4.62. These are different model posteriors, not an evidence ratio.

The correlated-error pISO NUTS chains fail declared diagnostics despite a bounded
smaller-step trial. A later independent nested-sampling pilot provisionally passes;
its finite-run/mode limitations are recorded. We make NO claim that the publication's principal conclusion changes. Our runtime
is not an exact replay of the author's full environment. External review has
not occurred; this packet is intended to enable it.

## Reviewer checklist

1. Verify the density-to-circular-speed derivation and parameter definitions.
2. Verify the versioned code and whether it matches the production calculation.
3. Independently reproduce the dimensionless check, including NFW control.
4. Only then assess a converged same-prior, same-data fitted comparison.

Supporting local documents: `sparc_piso_formula_audit_20260925.md`,
`sparc_ddo154_impact_20260925.md`, `sparc_ddo154_posterior_20260925.md`,
and `sparc_ddo154_acceptance_results_20260925.md`.
