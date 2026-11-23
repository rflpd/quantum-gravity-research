# GR baseline specification

2026-09-24 branch decision: exact full-catalog reproduction DEFERRED pending
new production-contract evidence. Bounded search results and the next separate
published-posterior sensitivity route are in `gw_production_search_results_20260924.md`.
This does not relax any reproduction requirement below.

2026-09-24 evidence update: `gw_reference_results_20260924.md` and
`data/derived/gw-reference-v1/audit.json` now recover stored priors, parameter
ordering, versions and sampler settings from the checksum-verified reference.
Historical acquisition statements below describe the original batch. Executable
contract still incomplete: likelihood metadata null, constraint conversion and
production settings/commit unresolved. No baseline reproduction claimed.

Status: **BLOCKED_SPECIFICATION_NOT_EXECUTABLE_CONTRACT**. Approved inventory
steps1-2 ended with named blockers, not a claim that a complete runnable setup
has been obtained. See `gw_input_audit_results_20260923.md` for measured costs.

## Selected reference

One baseline only: icarogw FullPop-4.0, GR, flat LambdaCDM spectral sirens, exact
235-event released selection, no galaxy likelihood or GW170817 combination.
Reference: record20378418 `icarogw_fullpop_spectral.json`, with byte size and
publisher checksum fixed in the generated manifest. Not downloaded in this batch.
Alternative gwcosmo source was inspected for feasibility, not selected for a
second production fit or treated as independent data.

The [paper](https://arxiv.org/html/2605.27227v2) supplies model/prior context;
the GR H0 prior is U(10,200) km/s/Mpc, with nominal Omega_m=0.3065 and w=-1.
These values require consistency with the precise reference run configuration.
Do not substitute modified-gravity H0 priors or infer every population setting
from prose. Complete hyperprior tables, normalizations, parameter ordering and
rate treatment remain unresolved at executable-configuration level.

## Required implementation checks

1. Use every manifest event once and its exact adopted waveform group. Decode
   source/detector frame and distance units explicitly. No cosmology-reweighted
   event sample substitution, unrecorded thinning or guessed default PE priors.
2. For a conditional-on-count normalized population model, the reference form is
   log L=sum_i log(mean_j[p(theta_ij|Lambda)/pi_i(theta_ij)]))
   -N log(alpha(Lambda)), up to constants. Alpha is the appropriately normalized
   selection integral, not the detected injection fraction under arbitrary draws.
   A Poisson rate model instead retains its rate/time terms. Resolve which form
   and rate prior the chosen reference uses before programming the adapter.
3. Convert injection draw densities in the same coordinates and use total generated
   count and analysis time correctly. Reproduce run-specific detection rules,
   including semianalytic O1/O2. Check weights, support and selection Monte Carlo
   variance under each tested population, not only at one best fit.
4. Independently evaluate event and selection terms at fixed finite test points;
   exact sample/configuration inputs must be pinned first. Reproduce the authors'
   numerical validity cuts; additional diagnostics must not silently change the
   accepted parameter support in a claimed replication.
5. Freeze sampler settings, two seeds, stopping criteria and resource ceiling
   after a likelihood-only timing pilot, before production. Suggested replication
   gate: posterior CDF discrepancy <=0.03 for H0 and predeclared population
   parameters, central quantile shifts <=0.1 reference posterior SD, with Monte
   Carlo uncertainty demonstrably below those tolerances. These are proposed
   engineering tolerances, NOT significance thresholds or approved sampler settings.
   Failure triggers diagnosis, not tuning the priors to obtain agreement.

## Blocking inputs

No runnable command is supplied because the following are not yet verified:
the exact production code/configuration; complete per-event priors and calibration
handling; exact injection file/adapter; compact acquisition within disk/transfer
limits; installed compatible isolated environment; measured likelihood cost.
Current upstream commits are pinned for inspection only, not certified substitutes
for the publication version. Subset bytes, RAM and runtime are deliberately null
in the manifest. Full-container scenario costs90.47GB, exceeding existing limits.

A subsequent access/configuration pilot can fill these fields. Do not claim the
baseline reproduced by reading H0 summaries or plotting the reference posterior.
No Xi0 fit, empirical power test, held-out discovery test or unification claim
belongs to this approved batch.
