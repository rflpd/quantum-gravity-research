# Distance-prior numerical audit

Standing-goal batch complete; no new physics or population inference. Previous
turn classified as progress: the coordinate mismatch changed the required input
handling. Heavy-curvature prerequisite remains satisfied by2026-09-18 work.

## Calculation

Read the pinned Bilby v2.6.0 cosmological and interpolation definitions. Recreated
the expanded1000-point redshift grid, numerical distance gradient, interpolation
onto1000 equally spaced distances, trapezoidal normalization and final linear
PDF interpolation. Source saved with URL/date/SHA256; no downloaded code executed.
The local NumPy uses trapezoid in place of the removed trapz API. Current Astropy
root inversion and dependencies were used, not the original production runtime.
This is a SOURCE-GUIDED RECONSTRUCTION, not a verified actual Bilby instance.

Compared against the independently normalized continuous density from the prior
batch, using model-consistent redshifts for all11,908 observed distance samples:

| Grid points | Maximum relative PDF difference on samples | Boundary-grid maximum | Boundary-grid L1 PDF difference |
| --- | --- | --- | --- |
| 1000 | 0.0300635% | 13.7980% | 9.63466e-7 |
| 2000 | 0.0077714% | 4.65760% | 2.37691e-7 |
| 4000 | 0.0014444% | 1.44133% | 5.91254e-8 |

The1000-point support-grid maximum occurs near13.64Mpc. This event's posterior
distances span236.94-6670.45Mpc, away from that boundary. The large low-distance
relative difference has little integrated probability weight. Reported maxima
are over the specified finite grids/samples, not rigorous continuum bounds.
L1 integrals are diagnostic quadrature estimates. No global likelihood-error,
injection-weight, or effective-sample-size guarantee follows from these numbers.
Refinement is a control, not permission to silently replace a production prior.

The grids normalize to1 within floating-point precision; densities are positive
inside bounds, zero outside, and cumulative distributions monotonic. NumPy and
SciPy linear interpolation implementations agree on an independent5003-point grid.
Three offline tests pass, including exact calculation replay and input/code hashes.
Earlier3pass/1failed coordinate-assumption suite is intentionally unchanged.

## Consequence for the research

The continuous formula is close to the reconstructed prior on THIS event's
observed samples, but is not an exact numerical replacement. Use a verified
evaluation of the actual recorded PE prior for reference reproduction. Avoid
mistaking numerical boundary structure or fixed-cosmology derived coordinates
for a propagation signal. Calibration nuisance treatment, original environment,
selection normalization, population model and catalog transport remain open.

Do not continue refining this same toy grid. The next meaningful verification is
a pinned executable-prior/reference comparison in an isolated compatible runtime,
with a bounded dependency/source budget and reviewed code, followed by explicit
selection-adapter checks. No installation or executable third-party code was
authorized by this scope or run in this batch. No bulk acquisition is warranted
until those checks and a resource-feasible input route are established.

## Reproduction

Scope: `docs/gw_prior_interpolation_scope_20260924.md`.
Code: `scripts/gw_prior_interpolation.py`.
Results/table: `data/derived/gw-prior-interpolation-v1/`.
Source/receipt: `data/raw/gw-prior-interpolation-v1/`.
Upstream source: [Bilby v2.6.0 interpolation](https://github.com/bilby-dev/bilby/blob/v2.6.0/bilby/core/prior/interpolated.py).

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_prior_interpolation.py --test
```

New retained scientific source bytes7034; cumulative **2,414,599,571bytes**.
No new events, installations, fits, original-file changes, deletion, paid work,
outreach or background jobs. Goal remains active; no independent physical finding.
