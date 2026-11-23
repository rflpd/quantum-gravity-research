# Mercury Benchmark

Last updated: 2026-09-13.

Mercury is the calibration lane for this project.

Einstein did not need a giant survey to reveal the crack in Newtonian gravity.
He needed a small, persistent, measurable residual: Mercury's perihelion
advanced by about 43 arcseconds per century beyond the already-modeled
Newtonian effects. General relativity predicts essentially that missing amount.

## Why This Matters Here

The JWST/black-hole search should imitate the method, not the object.

Mercury teaches the workflow:

```text
1. model the ordinary explanation
2. measure the residual
3. demand the residual is stable and reproducible
4. test whether a deeper equation predicts it
5. only then call it new physics
```

For Mercury, the residual was orbital precession. For the JWST project, the
residuals are spectral, photometric, morphological, X-ray, timing, and
phase-space mismatches.

## Local Benchmark

Run:

```bash
. .venv/bin/activate
python scripts/mercury_precession_benchmark.py
```

Outputs:

```text
data/index/mercury_precession_benchmark.csv
data/derived/mercury_precession_benchmark/mercury_residual.png
```

The script computes the standard GR perihelion term:

```text
Delta omega = 6 pi G M_sun / (a c^2 (1 - e^2))
```

Using Mercury's semi-major axis, eccentricity, and orbital period, this gives
about 43 arcseconds per century.

## Interpretation

Audit correction (2026-09-14): this script evaluates the GR formula against the
rounded historical value 43. It does not fit observations or establish that our
pipeline can detect a real anomaly. The hidden-variable search also generates
its non-Mercury targets from GR; recovery is a synthetic calibration only.
The difference from rounded 43 is not a measured post-GR residual.
See `mercury_discovery_next_10_steps.md` for the observational validation plan.

The intended observational method remains:

```text
do not chase noise;
do not worship large signals;
look for stable residuals that a better equation explains.
```

## Translation To The Bridge Search

Mercury:

```text
ordinary model: Newtonian gravity plus known perturbations
residual: anomalous perihelion precession
bridge equation: GR correction
```

Black-hole/early-universe candidates:

```text
ordinary model: star formation, dust, feedback, lensing, selection effects
residual: compactness, broad/high-ionization lines, variability, X-ray behavior,
          redshift pressure, and phase-cycle mismatch
candidate bridge equation: unknown coupling among gravity, accretion,
                           entropy, time, and quantum fields
```

The bridge-pressure table should be judged by the Mercury standard: a candidate
is valuable when the residual is specific, repeatable, and hard for the current
model to absorb.

## Candidate Residual Table

The project now applies the Mercury logic to the bridge search:

```bash
python scripts/build_mercury_style_residuals.py
```

Outputs:

```text
data/index/mercury_style_bridge_residuals.csv
data/derived/mercury_style_bridge_residuals/mercury_style_residual_ranking.png
```

This table asks which candidates still have a structured mismatch after fitting
the best non-black-hole explanation, and whether an accretion/black-hole model
reduces that mismatch.
