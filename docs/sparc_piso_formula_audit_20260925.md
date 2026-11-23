# Ancillary Model Inconsistency

## What is established

The versioned [Chase et al. ancillary code](https://arxiv.org/src/2511.23106v2/anc/fit_nfw_iso.py)
was acquired successfully, resolving the previous access gap. SHA256:
`561c801378c6cf08edde6137b395a0e614c735634fd15dbab35bd189c22cbc92`.
The PDF and primary prior reference are archived alongside it under
`data/raw/sparc-covariance-followup-v1/` with URL/time/status/hash receipts.

The ancillary pISO branch, lines210-224 and286-310, differs from the circular
velocity implied by a pseudo-isothermal density. NFW control checks pass.
This is locally verified mathematics and a code discrepancy, NOT new physics,
proof that all published fits used this exact release, or an externally reviewed
correction to the paper's conclusions.

## Independent derivation

For rho(r)=rho0/[1+(r/rc)^2], let x=r/rc and c=R200/rc. Direct integration gives

    M(r) = 4*pi*rho0*rc^3*(x-atan(x))
    V(r)^2/V200^2 = [1-atan(x)/x]/[1-atan(c)/c].

The released routine instead multiplies this last expression by R200/r.
One can retain its common halo-function interface by using f(x)=x-atan(x)
for pISO; alternatively remove the radial prefactor for the present pISO f.
These alternatives must not both be applied.

`scripts/sparc_piso_formula_audit.py` executes ONLY the three inspected pure
ancillary functions, extracted via AST. It substitutes NumPy for jnp and sets
R200=V200=1; no module import, network access, top-level code, sampler or plotting
is executed. SHA is asserted before extraction. Independent SciPy quadrature
integrates each density directly, at concentrations3,10,30 and radius ratios
.001,.01,.1,.5,1 (30comparisons including NFW).

- NFW maximum relative discrepancy:2.42e-11.
- pISO discrepancy equals R200/r; maximum error in that factor check:1.73e-11.
- At r=.1R200, squared velocity is10times the density-derived value, at fixed
  parameters. This is NOT a10fold error in a refitted mass estimate.
- Inner limiting V is proportional to sqrt(r) in the released branch, instead
  of r for the stated constant-density core. Thus the profile shape, not just
  its normalization, differs.

Raw numeric comparisons and PDF page images are in
`data/derived/sparc-piso-formula-audit-v1/`. Reproduction:
` .venv/bin/python -m scripts.sparc_piso_formula_audit` (fresh output required).

## Other audit resolutions

Visual inspection of [arXiv v2](https://arxiv.org/pdf/2511.23106v2), printed
pages2-3, confirms that the previously questioned equations appear in the PDF,
not merely HTML conversion. Ancillary code uses linear stellar M/L, the usual
NFW expression, and NumPyro Normal/GP distribution likelihoods. Therefore the
displayed stellar/NFW/log-base concerns do not establish those same errors in
the supplied executable likelihood. Full dependency/runtime replay is pending.
The source contains a known-working environment list and GPLv3-or-later notice;
keep these intact. The pISO issue is separate and is present in supplied code.

The [Dutton-Maccio reference, equation8](https://arxiv.org/html/1402.7073v2)
uses mass divided by10^12 h^-1 solar masses. For log10 mass m in solar masses,
the argument's logarithm is m+log10(h)-12, not h*m-12. The pinned Posti notebook
uses the latter. At m=11.4,h=.7, its prior mean is1.31102 versus.981245 from
the unit conversion: difference.329775dex. This identifies a literal-notebook
prior mismatch, not an established error in Posti's published posterior.
Chase's supplied code uses a uniform concentration prior, so this separate
notebook issue does not apply to that code path.

## Next bounded impact test

Preselect DDO154 because it is the paper's worked example, not by anomaly score.
First verify complete CDS curve identity against our archived SPARC product;
do not apply our RAR point cuts. Freeze a comparison of the supplied pISO
expression and density-consistent pISO, with NFW as an unchanged control and
the source's fixed geometry, prior conventions and additive GP covariance.
Start with pointwise likelihood checks and bounded optimization before MCMC.
Label literal replay versus corrected-model runs explicitly. Do not claim the
published scientific conclusion changes until posterior impact is established.
No author contact or public claim has been made; external review remains needed.
