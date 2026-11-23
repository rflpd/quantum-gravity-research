# Cavity Geometry Audit

## Finding And Scope

The independently implemented geometry reproduces the saved author-notebook
mean (-0.41509007919670454) within 2e-15. This is a reproducibility result,
not new physics. Two input choices warrant explicit treatment before inference:
NPL longitude sign and averaging over valid samples rather than continuous time.
No holdout amplitudes were inspected, no signal fit performed, and no new
confidence limit established. The earlier daily-envelope identifiability gate
is not reopened by this calculation.

## Sources

Author [notebook at pinned commit](https://raw.githubusercontent.com/benroberts999/gps-analysis/4832c565e35ef8c4cf4629480b109bf8715b7e17/calc_dailymod_ECI.ipynb)
and [MIT license](https://raw.githubusercontent.com/benroberts999/gps-analysis/4832c565e35ef8c4cf4629480b109bf8715b7e17/LICENCE)
are retained in `data/raw/cavity-author-geometry-v1/`. Their SHA256 values:

- Notebook: `aa455807ac9281724aa2f6834b01df2345c65fa23d63b490623b433b36fc2aa9`.
- License: `d20adaaac927ae00b5b42640259f01f73efbd9b5c464df59de2fd6830d078ad1`.

Code cells were read as JSON, never executed. The notebook gives NPL
(latitude, longitude, height)=(51.4268,+0.3442,24) and PTB=(52.2950,10.4578,75),
using degrees/metres. The [pymap3d formula](https://geospace-code.github.io/pymap3d/ecef.html)
uses conventional east-positive longitude. [JPL's station table](https://www.jpl.nasa.gov/site/jsgt/jtrf/solutions/jtrf2014/stations/)
lists Teddington NPLD longitude 359.6603 degrees, equivalent to -0.3397.
This supports a likely sign mistake, but that GNSS station is NOT a surveyed
cavity coordinate. The negative-longitude case below changes only the sign of
the author's value; it is not a new precise site survey. Primary pages were
inspected on this turn; browser failure for the GitHub rendered notebook did
not prevent inspection of the already retained raw notebook.

## Independent Calculation

`scripts/cavity_geometry_audit.py` uses installed Astropy 8.0.1, WGS84 site
positions and GCRS rotation. Automatic downloads are disabled and the bundled
IERS B table hash is retained. The author's rounded direction (0.46,-0.49,0.74)
is treated as GCRS and left unnormalized to reproduce the original calculation;
its norm is 0.9996499387. Historical pymap3d/backend versions are unspecified,
but the saved notebook scalar is independently reproduced.

| NPL longitude | Baseline (km) | Notebook minute mean | All seconds mean | Valid seconds mean | Valid RMS |
| --- | ---: | ---: | ---: | ---: | ---: |
| +0.3442 | 702.45535 | -0.41509008 | -0.41478810 | -0.42789014 | 0.50967178 |
| -0.3442 | 749.25856 | -0.41480711 | -0.41451794 | -0.42768519 | 0.50788108 |

Notebook grid: 684 minute samples, 2019-07-15 15:23 through 2019-07-16
02:46 UTC, with 02:47 excluded. Archive grid: seconds 833000..874000 inclusive
relative to July 6 UTC; 28,804 nonzero valid samples. Only the development
sample's validity mask was used, not its frequency amplitudes.

Changing the longitude increases the baseline about 6.66%, while changing its
mean projection by less than 0.1%. Mask weighting changes the mean magnitude
about 3.1%. Neither percentage is automatically a correction to a published
coupling bound: the baseline used in the paper, carrier weighting, preprocessing,
stochastic field model and calibrated noise must be reconciled first. In
particular, the RMS and mean are different observables, not interchangeable
estimators of a physical limit. No claim that the published likelihood used
the notebook baseline is made.

## Verification And Next Decision

Receipt: `data/derived/cavity-geometry-audit-v1/checks.json` contains hashes,
environment, exact results and scope. Controls verify rotation preserves the
baseline length, the east-positive axis convention, and bounded projections.
Two tests passed: independent WGS84 Cartesian formula and reproduction of the
notebook's saved scalar without executing author code.

```bash
env OPENBLAS_NUM_THREADS=1 .venv/bin/python -m unittest discover -s tests -p test_cavity_geometry_audit.py
```

The calculation command refuses to overwrite its result directory. Preserve it
before any separately versioned replay. Next inspect the paper's actual spatial
response and distance choice, then determine whether time-dependent geometry
provides an identifiable carrier response under stated noise/systematic models.
Do not infer a discovery from this coordinate issue or open holdout amplitudes
until that model and its rejection criteria are frozen. No additional downloads,
installations, deletion or running jobs in this batch. Prior cleanup was progress
in preserving authoritative state; this batch adds independently checked evidence.
