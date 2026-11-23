# PTA Evaluator Contract

## Result

Previous turn acquired corrected numerical grids. This batch retained the
method paper and commit-pinned evaluator, inspected their conventions, and
passed three focused tests on actual HD-grid inputs. No parameters were fitted.
These are internal software checks, not independent validation of a signal.

## Method Assumptions

[Lamb, Taylor and van Haasteren, 2303.15442v3](https://arxiv.org/abs/2303.15442v3),
Sec.II.B, Eqs.8-11: timing power satisfies rho_k^2=S(f_k)/T. Refitting divides
the spectral posterior by its reference prior and assumes independence across
frequencies. The paper describes a usual uniform prior in log10(rho); that
general statement is not yet a release-specific verification of every NG15
configuration. HD correlations can be included upstream without making the
frequency-factorisation exact. The paper's tests on simulations and NG12.5
do not validate the corrected NG15 release automatically.

## Inspected Software

[Ceffyl commit 0cd2b3ad6f1100d6b3b287bd28718663672262af](https://github.com/astrolamb/ceffyl/tree/0cd2b3ad6f1100d6b3b287bd28718663672262af)
was obtained from the official repository HEAD and then pinned in raw-source
URLs. Retained `Ceffyl.py` and `models.py`, no package installation.

`models.powerlaw` returns variance in seconds squared:

    rho^2 = A^2/(12*pi^2) * f_year^(gamma-3) * f^(-gamma) / T.

The evaluator uses T=1/f[0] unless overridden, sums component variances, then
looks up x=0.5*log10(total_variance). It uses grid-bin lookup, not interpolation,
and sums the selected log densities plus log(grid_spacing) per entry. Values
below the grid are clamped to its first bin; upper overflow returns -infinity.
The log-density convention is consistent with the earlier exp(logp) integrals.

This lower clamp is a numerical convention, not a measurement of power below
the prior floor. Our baseline must report floor hits and check their effect.
Replacing it with hard rejection would be a changed likelihood and must be
labelled, not silently introduced. Grid-spacing constants cancel only for
comparisons with the same included entries; they do not license comparing
evidence from incompatible configurations or arbitrary frequency subsets.

## Tests And Limits

`tests/test_pta_evaluator_contract.py` checks SHA256, selects only inspected
function definitions via AST, and executes those functions with controlled
fixtures. No upstream module imports, constructors or samplers execute.
Three tests pass: an actual HD-grid bin lookup including spacing constant;
lower clamp and upper rejection; and power-law conversion against the strain
formula h_c^2/(12*pi^2*f^3*T). The year in that unit fixture is explicitly
365.25 days, not a verification of the installed enterprise constants package.

The fixture does not test full package wiring, sampling convergence, reference
prior recovery, inter-bin correlations or physical model selection. No claim of
full end-to-end reproduction is made. The grid inputs remain unchanged.

Source receipts: `data/raw/pta-method-sources-v1/receipts.json` and
`evaluator_receipt.json`. Initial lower-case `ceffyl.py` URL returned404;
the tree API identified capitalised `Ceffyl.py`. Both outcomes are preserved.
Paper + two successful code payloads total 2,400,012 bytes.

## Next Bounded Gate

Read the corrected-release erratum and its linked analysis configuration to
confirm the NG15 HD free-spectrum prior and select an appropriate corrected
power-law reference (same frequency selection and nuisance treatment).
Freeze comparison tolerances before evaluating a parameter grid. Until those
are established, do not call the product an exact likelihood or compare fitted
means against obsolete summaries. First fit only one HD power law; no alternative
physics or bin selection to accentuate a deviation. Independent physical
validation and the overarching research goal remain unachieved.
