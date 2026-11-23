# Scientific Inventory After Numerical Validation

## Decision

Freeze the four-frequency GR benchmark. No candidate in the limited set reviewed
below is presently qualified for a quantum-gravity inference using these four
coefficients. This is not a claim that no viable candidate exists anywhere in
the repository or literature. The prior transfer batch and this scope/rank
audit made progress; broad research remains active and incomplete.

The coefficients are outputs of a specified windowed test-particle GR model,
not detector observations. Agreement between two implementations tests the
calculation; it does not confirm GR against data or test a new theory.

## Reviewed branches

| Branch | Archived evidence | Current decision |
| --- | --- | --- |
| Single heavy-field curvature | `heavy_curvature_results_20260918.md`: largest positive normalized lifetime envelope1.053066e-11 under declared Schwarzschild screens | Closed as an order-one reach route in that domain; do not rescan |
| Many heavy species | `heavy_species_results_20260918.md`: absolute rho envelope5.076525e-10 under selected collective-loop screen | Closed under those assumptions, not a universal exclusion |
| Charged/all-field correction | `curvature_boundary_scope_20260924.md` and physical-extension assessment: corrected background, constraints, order reduction and physical flux missing; production NO-GO | Not an available corrected observable; no reopening from unrelated GR passes |
| Approximate direct-wave NR fits | Current-theory and forward-fit reports: source/filter mapping and model validity matter; fixed approximation predicted poorly | Failed approximation is not evidence against GR; keep shortcut closed |
| Current exact windowed source | Four frequencies pass numerical gates with source/window explicitly specified | Useful reference calculation, not yet a quantum-gravity discriminator |

The heavy-field rho is a Schwarzschild normalized lifetime measure, whereas
the new benchmark is a Kerr finite-window complex source coefficient. Their
numbers are NOT interchangeable. No sensitivity ratio or exclusion is obtained
by comparing the sizes directly. A derived physical response map is required.

The earlier startup-window sensitivity experiment showed large changes for
particular frequencies (-1,+0.9), with a retained sampling failure in one case.
It disproves unrestricted window-independence there; its quantitative size must
not be assigned to our different four frequencies without calculation.

## Worked identifiability check

For a source/response representation Z=G I, a nonzero frequency-dependent f
gives exactly the same Z under Gnew=G f, Inew=I/f. Our saved Z already contains
the response: multiplying it by G again would double-count it.

`scripts/direct_wave_identifiability_inventory.py` uses the actual N80 coefficients
at omega=-0.5,0.2,0.5,0.7. Four complex outputs provide eight real components.
Allowing an independent complex fractional source change at every frequency
has real Jacobian rank8. After scaling each row pair by |Z|, its singular values
are all1 to floating-point precision; projection outside its span has norm
4.544e-16, passing the declared1e-12 check. Thus arbitrary response directions
are locally absorbed by that source freedom. The finite transformation above
also establishes the exact algebraic ambiguity.

This does NOT show that every arbitrary source change is physically admissible,
or that constrained-source observations cannot test gravity. It shows why a
source constraint is indispensable. Under the deliberately restrictive nuisance
set of only a common amplitude, phase and time shift, rank is3, leaving five
real residual directions. Those directions are NOT automatically new physics:
that nuisance model has not been physically justified. No alternative-theory
template, synthetic discovery, statistical significance or observational fit
is constructed by this audit. This is known identifiability mathematics, not
a newly discovered law.

## Next research decision

Do not launch more GR grids merely because they are available. The next bounded
selection must supply one explicit alternative dynamical prediction, its
physical domain and source prescription, and show how the proposed observable
distinguishes it from admissible GR source changes. Prefer an independently
constrained source or an additional observable with a different source dependence.
Use archived primary-source leads first; check current primary literature before
making any novelty/current-status claim. Retain rejected candidates and scope.

Before computation, require a theory-to-observable map (not a generic spectrum
deformation), nuisance assumptions, a same-observable effect-size estimate,
and a decision-changing feasible test. A parameter fit to the four synthetic
GR coefficients cannot meet that requirement. If a proposed effect is absorbed
by the allowed source family, record that failure rather than tuning priors
until it appears identifiable. Existing closed heavy-field, all-field-production
and approximation-fit routes stay closed absent a specific changed premise.

## Reproduction and provenance

```bash
.venv/bin/python scripts/direct_wave_identifiability_inventory.py
```

`data/derived/direct-wave-identifiability-inventory-v1/report.json` hashes the two
verified numerical reports, script and seven inspected scope/evidence documents.
The output refuses overwrite. No data acquisition, deletion, physical-model fit
or new solver run was needed; all jobs are terminal. No external review or
genuinely significant new-physics finding is established.
