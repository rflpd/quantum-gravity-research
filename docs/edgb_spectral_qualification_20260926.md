# Spectral Inference Qualification

## Decision

QUALIFICATION_ONLY. Do not launch a production event fit from this recipe.
The previous goal turn was a user-requested status explanation, not scientific
progress. This batch acquires primary evidence and checks a prerequisite for
reusing spectral posteriors. No new physics or measured event bias is claimed.
Heavy-field closures and the frozen four-frequency GR benchmark remain intact.

## Source Evidence

[Guo and Miao v2](https://arxiv.org/html/2512.03713v2) uses the 220 mode and
finds weak coupling information. Appendix B specifies uniform damping-time
priors; Appendix E treats the transformed frequency/rate posterior as a
likelihood. Appendix C selects windows partly by IMR agreement. Appendix A
uses a Kerr-restored Pade correction. These are qualification concerns, not
evidence that the implementation necessarily follows an incorrect measure.
No author inference code or posterior samples were inspected.

[Pierini and Gualtieri v2](https://arxiv.org/html/2207.11267v2), the cited
spectrum source, provides gravitational-led polar fundamental l=2,3
coefficients in Tables 1-5. Table 5 is a coupling Taylor expansion, not the
same coefficient set as the polynomial fits in Tables 1-4. These tables do
not supply an l=4 or n=1 correction. The spin-validity argument uses a GR
comparison; it is not an independently established non-GR error bound.

Both versioned HTML files are retained with SHA256 receipts under
`data/raw/edgb-spectral-qualification-v1/`. No upstream code executed.

## Independent Measure Check

Let gamma=1/tau and let the extraction prior be uniform in tau on [a,b].
Change of variables gives

    pi_gamma(gamma) = 1 / ((b-a) * gamma^2)
    L_marg(f,gamma) proportional to p_obs(f,gamma) / pi_extract(f,gamma).

The likelihood is a function of parameters, whereas the posterior density
changes with the coordinate measure. This ratio is valid only inside prior
support and with matching nuisance-prior marginalization. No additional
Jacobian of the theory-to-spectrum map multiplies a likelihood evaluation.

A constant-likelihood control uses a=0.0005 s, b=0.020 s. At tau=0.002 s
and 0.008 s, uncorrected rate-posterior densities differ by a factor of 16
despite identical likelihood. Dividing out the transformed extraction prior
recovers ratio 1. An antiderivative independently checks prior normalization.
Offline exact replay passes. This is a standard probability identity, not a
quantification of bias in the published GW250114 result.

## Scientific Gate

One complex mode gives two spectral numbers. With free mass, spin and one
new coupling, a local Jacobian has at most rank two. If the mass/spin block
is nonsingular, it can absorb every infinitesimal spectral shift locally.
Boundaries or external information can still constrain parameters; this is
not a blanket impossibility theorem. Fixing the true remnant in an injection
does not test this degeneracy.

Next bounded calculation: extract and independently verify the tabulated
220/330 correction map, check action/coupling conventions, and evaluate its
mass-spin-projected response with both modes. Use the leading squared coupling
coordinate near zero if the linear coupling derivative vanishes. Compare
Taylor and Pade truncations without treating their agreement as a rigorous
error bound. Do not transfer these coefficients to 440 or an overtone.

Only advance to data if the surviving effect exceeds justified model errors
and the relevant modes are measurably available. Actual data inference must
also handle extraction priors, start-window selection, nonlinear content,
and correlations if inspiral/full-signal information is reused. More modes
can remove algebraic degeneracy; counting them alone proves no sensitivity.

## Reproduction

    .venv/bin/python scripts/edgb_spectral_qualification.py --verify

Report: `data/derived/edgb-spectral-qualification-v1/report.json`.
Source hashes and script hash verified; all jobs terminal. Goal active.
