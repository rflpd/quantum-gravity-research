# GRB lag release and spline identifiability

## Source and acquisition

New route: no matches found in local docs for GRB/spectral-lag/photon-dispersion
terms before acquisition. Prior turn repaired stale inventory; this turn adds
newly acquired measurements and a diagnostic that changes the next analysis.

Primary study: https://doi.org/10.3847/1538-4357/ae3374 (February3,2026).
Historical preprint pinned separately: https://arxiv.org/html/2512.22875v1.
Authors report no significant evidence for Lorentz-invariance violation (LIV).
Do not relabel their result as a detection or as our independently checked limit.

Author release https://github.com/Shen-Shi/GRB_LIV_Hierarchical pinned to
`c011b56c18c40fac5a5931e877b9ab59c064db1c`.
Zenodo18138082 metadata retained; its125775261-byte archive was NOT downloaded.
Current GitHub commit and archived v0.0 are not assumed identical.

`scripts/grb_liv_fetch.py` fetched37files,41398bytes:32lag tables, parameter
table, README, MIT license and two inference scripts. Every size and Git blob
SHA1 matches the pinned tree; SHA256 receipts are stored in
`data/raw/grb-liv-inputs-v1/receipts.json`. Commit/tree metadata and paper HTML
are in `data/raw/grb-liv-inventory-v1` and `data/raw/grb-liv-tree-v1`.
No notebooks, posterior samples, sampler dependencies, or raw photon data.
Author code was read, not executed.

## Schema and completed diagnostic

`scripts/grb_liv_spline_gate.py` revalidates all37acquired hashes and joins
32unique burst names to the parameter table.628rows, each with energy, energy
error, lag and lag error as identified by the author reader (keV and seconds
in its plotting conventions). Energies strictly increase per table; errors
are positive and all entries finite. Redshifts span0.3285-4.35.
Leading blank CSV row initially rejected by our reader; parser now skips empty
CSV records and checks the header. Originals unchanged; failed run wrote no
derived report.

For each burst, reproduce only the source's spline operation:

    S_y = UnivariateSpline(E, lag, w=1/lag_error)
    S_shift = UnivariateSpline(E, lag-q(E), w=1/lag_error)

For q(E)=(E/max(E))^n seconds, n=1,2, compare lag-S_y(E) against
lag-[S_shift(E)+q(E)]. The largest absolute difference normalized by lag_error
across64controls is3.069e-14. Report and both sets of knots per control:
`data/derived/grb-liv-spline-gate-v1/report.json`.

This is the polynomial freedom of a cubic spline, not a new physical law.
At fixed burst redshift, the code's linear/quadratic LIV mean shifts are
polynomials in energy (including a reference-energy constant). The diagnostic
therefore identifies a mean-model degeneracy worth resolving before sampling.
It is not a proof covering all extreme floating-point amplitudes or every
possible spline regularization. The code refits the intrinsic spline at each
candidate LIV scale rather than independently calibrating it.

## What has NOT been established

This does NOT prove the full implemented likelihood is constant. The author
likelihood also changes its variance with the derivative of the LIV delay
times the energy error, and includes the Gaussian normalization. Priors and
the hierarchical model matter too. No posterior, Bayes factor, published
confidence bound, or paper error has been independently validated here.
No independence/covariance guarantee follows from released marginal errors.
The bursts were selected for positive-to-negative lag transitions, not a
selection-free population. No intrinsic-emission model has been established.

## Next bounded calculation

Review and isolate the released likelihood functions without executing sampler
or output-writing code. Compare actual linear/quadratic LIV shifts against
polynomial controls, decompose residual and variance-normalization terms,
and repeat with energy uncertainty disabled as a DIAGNOSTIC, not a replacement
physical likelihood. Determine whether a published lower bound mainly comes
from this variance prescription before attempting inference. Then examine
whether a joint errors-in-variables source/propagation treatment removes the
apparent separation of those uncertainties. No unconstrained fit campaign.

Goal active, all jobs terminal, no new physics claimed.
