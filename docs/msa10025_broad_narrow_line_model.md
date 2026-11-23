# MSA 10025 Broad/Narrow Line Model Check

Last updated: 2026-09-13.

This is the next fit after the 2D trace check promoted MSA 10025 and demoted
MSA 100004.

## Files

```text
script: scripts/fit_broad_narrow_line_models.py
table: data/index/broad_narrow_line_model_comparison.csv
plots: data/derived/broad_narrow_line_models/
```

## Question

Does the H-beta/[O III] complex in MSA 10025 require a broad Balmer component,
as might be expected for some unobscured accreting black-hole interpretations,
or is a narrow-line model enough at this resolution?

MSA 100004 is used as the same-redshift control because it was previously
interesting in template space but failed the 2D trace-support test.

## Result

```text
MSA 10025:
  z = 7.882
  narrow delta chi2 vs continuum = 1034.32
  delta AIC, narrow minus broad = -1.84
  delta BIC, narrow minus broad = -3.98
  [O III]5007 / H-beta narrow amplitude ratio = 8.43
  read = narrow-model-sufficient

MSA 100004:
  z = 7.884
  narrow delta chi2 vs continuum = 10.98
  delta AIC, narrow minus broad = 0.00
  delta BIC, narrow minus broad = 0.00
  read = no-broad-component-preferred
```

## Interpretation

MSA 10025 remains an important local target because the line complex is strong
and survived the 2D trace check. This pass does not provide evidence for a
broad H-beta component. The current direction is therefore not a clean
broad-line AGN claim.

The next physics branch should test narrow-line explanations:

```text
extreme star formation
dense ionized gas
shock or feedback contribution
obscured / weak-X-ray accretion scenarios
metallicity and ionization-parameter extremes
```

This is still useful for the larger bridge project. In Mercury terms, the
remaining pressure is not "broad line equals black hole"; it is the combination
of early redshift, compact/red source behavior, strong narrow high-ionization
structure, and model ambiguity.

## Caveat

This is a fast triage model, not a publication-grade spectral decomposition.
The script intentionally uses a quick constrained-line approximation so it can
be repeated across many targets. Any candidate that survives this layer should
later receive a denser fit with instrumental line-spread handling and calibrated
flux priors.
