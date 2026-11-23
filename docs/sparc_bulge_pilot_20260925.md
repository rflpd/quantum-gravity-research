# Bulge Domain And Bounded Pilot

## Outcome

Positive-force prior normalization is verified for the retained rows of all
three unresolved bulge galaxies. The bounded real UGC02953 integration FAILED:
the250000 integrand-point evaluation cap was exceeded during the first inner
resolution64/256. The runner saved the exception and did not launch the second
resolution. No qualified marginal likelihood resulted. Do not rerun the same
algorithm with a larger cap merely to force a pass.

All three bulge galaxies remain unresolved: UGC02953, UGC05253, UGC09133. This
is a numerical-cost failure, not a physical rejection, unusual galaxy claim or
evidence of a gravity discrepancy. The overall research goal remains unmet.

## Domain Normalization

For retained radius j, require gas_j+disk_ML*disk_j+bulge_ML*bulge_j>0, using
signed velocity-squared gas terms and nonnegative stellar-force coefficients.
For each bulge prior coordinate, the most restrictive radius gives a disk M/L
threshold. Integrate its disk-lognormal survival probability against the bulge
standard-normal prior. Zero disk coefficients are separate validity constraints.

Each numerical valid-domain mass is1.0000000000000002 with estimated absolute
error9.10e-13; the slight excess over1 is roundoff, not physical probability.
Bulge-coordinate bounds[-12,12] omit at most3.56e-33 prior mass. Retained negative
gas rows number67,7,2 respectively; none has zero disk coefficient.

An independent analytic bound guards against missing rare excluded regions:
at a radius with negative gas, failure requires BOTH stellar contributions to
be less than |gas|. Independence of the disk/bulge priors permits multiplication
of the two individual lognormal CDF bounds; a union bound sums across radii.
Bounds on excluded prior mass:

| Galaxy | Log upper bound | Ordinary upper bound |
| --- | ---: | ---: |
| UGC02953 | -567.2771 | 4.31e-247 |
| UGC05253 | -751.1219 | underflows double precision |
| UGC09133 | -1087.5940 | underflows double precision |

Stored floating zeros in the latter two ordinary-number fields mean underflow,
NOT exactly zero probability. The finite log bounds are authoritative. Thus
normalization is indistinguishable from1 at our numerical tolerance, but not
assumed so from an untested synthetic-domain shortcut.

## Provenance And Tests

- Pilot: scripts/sparc_bulge_pilot.py;
  data/derived/sparc-bulge-pilot-v1/results.json.
- Analytic bound: scripts/sparc_force_domain_bound.py;
  data/derived/sparc-bulge-domain-bound-v1/results.json.
- Raw input/sample hashes checked, synthetic-control source hash retained;
  domain calculations were saved before starting the pilot.
- Fixed choice: first unresolved bulge ID, UGC02953. Stellar square[-48,48]^2,
  original priors, cubature subdivision cap128 and point cap250000. No caps,
  physical parameters or cuts changed after seeing the failure.
- All35 SPARC tests pass. New analytic domain tests include exact half-prior
  disk and zero-disk/bulge thresholds, impossible force and independent-event
  bound checks. All sessions finished.
- Commands use numerical-library threads1 and
  `.venv/bin/python -m scripts.sparc_bulge_pilot` or
  `.venv/bin/python -m scripts.sparc_force_domain_bound`.

The exception path preserves no partial evidence estimate; it must not be
interpreted as a computed bound on the marginal likelihood.

## Next Evidence-Led Move

Close this generic square-cubature attempt at its cost gate. A future stellar
repair needs a genuinely different integration strategy (e.g. analytically
conditioned or geometry-adapted coordinates with exact Jacobians), a verified
control and a new frozen cost budget, not indefinite repetitions.

Meaningful work remains without pretending those galaxies disappeared:
cross-audit the previously qualified132 galaxies with the physical-angle
formulation, and implement/calibrate the frozen predictive shape statistic on
synthetic data and a verified control. Keep unresolved and no-data records in
every inventory. Do not claim an all-sample significance, independent validation
or new physics from a selected converged subset. Earlier stated numerical passes
are conditional checks, not proof of the complete observational likelihood.
