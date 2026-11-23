# Verified single-event extraction

Standing-goal bounded batch complete; overall research goal remains active.
Previous range-probe turn classified as progress, not a wait or unchanged blocker.
Heavy-curvature-first prerequisite remains covered by2026-09-18 results.
No new physics, empirical population fit, or GR departure claimed.

## Verified data

Downloaded the pinned GW240420_175625 container in one full HTTP200 request:
96,144,364bytes. Local MD5 equals publisher/catalog
`71b7b05b95633b48e555056367f59f6e`; SHA256:
`5d38ff8bbed15ac484ee8dc9eb06dfcaf4738e73c4e0e07eabe8e2c73a793b08`.
Source URL, response headers and byte accounting are in
`data/derived/gw-single-event-v1/receipt.json`. Original file retained under
`data/raw/gw-single-event-v1/`. No resume or second acquisition was needed.
The nested event descriptor preserves the historical pre-download manifest;
its `payload_downloaded:false` is historical, superseded by the receipt's
`full_checksum_verified:true`, file hashes and completed acquisition status.

Exact selected group: `C00:IMRPhenomXPHM-SpinTaylor`. It contains11,908 posterior
rows. Lossless selected-node export: `data/derived/gw-single-event-v1/selected.h5`,
7,833,956bytes, about8.15% of the original container. All posterior fields and
rows retained, along with analytic prior strings, configuration, metadata,
calibration envelope, approximant, version and description. No thinning.

The export deliberately omits other waveform groups, PSDs, skymap, injection
metadata, prior Monte Carlo samples and redundant calibration-prior arrays.
The explicit omission list is in `extraction.json`. It is not a replacement
for the full release for arbitrary analyses; original remains available.
Four offline tests verify full publisher checksum, retained dataset/attribute
equality, sample count/core finite fields/prior presence, and artifact/code hashes:

```bash
.venv/bin/python scripts/gw_single_event_extract.py --test
```

## Inference-relevant observations

The previously unlabeled catalog entry does contain analytic priors. The exact
distance prior string identifies `UniformSourceFrame`, Planck15_LAL,10-10000Mpc.
The mass priors identify `UniformInComponentsChirpMass` over19.52668100794485 to
49.33142535169668 and `UniformInComponentsMassRatio` over0.05 to1, with component
mass constraints1-1000. These are saved strings, NOT executed probability laws.
Do not substitute a generic distance-squared distribution or assume independent
unconstrained component-mass priors. Coordinate Jacobians, constrained support
and normalization still need explicit validation against the recorded software.
This resolves metadata availability for ONE event, not the other227 previously
unlabeled entries or the entire hierarchy.

Configuration records H1 only, CubicSpline calibration, distance marginalization
True and calibration marginalization False. Posterior fields include H1
amplitude/phase calibration coefficients, and analytic Gaussian calibration
priors are present. Thus the false flag alone cannot establish absence of
calibration uncertainty. Distinguish explicit nuisance sampling from a dedicated
marginalization option; validate the recorded Bilby2.6.0 behavior before making
an inference claim. Stored redshifts/source masses are cosmology-dependent derived
quantities, not independent electromagnetic redshift measurements.

## What this unlocks and what it does not

A checksum-verified compact local input is feasible for this event. The next
bounded scientific prerequisite is a prior-density/coordinate audit using its
recorded definitions: implement or reuse a pinned definition, check normalization
and transformations independently, and verify it is the correct PE-prior factor
for population reweighting. Do not use total stored `log_prior` blindly as the
marginal mass-distance prior or fit Xi0 before selection/population controls.

This one-file8.15% storage ratio is not a measured catalog-wide ratio. Full
downloads followed by compaction still consume89.30GB of PE transfer, exceeding
the parent10GiB acquisition cap. No raw deletion or automatic catalog expansion.
The verified original could provide a reference to validate a separate remote
selected-field strategy later; today's result does not validate such transport.
Production configuration, selection adapter, full-sample prior audit and baseline
reproduction remain unresolved. No sampler or dependency installation ran.

Added96,144,364scientific source bytes, within the100MiB batch cap. Cumulative
counted source bytes: **2,414,471,233**. Derived export is not a second download.
100GiB free-space reserve preserved. No background jobs, paid work or outreach.
