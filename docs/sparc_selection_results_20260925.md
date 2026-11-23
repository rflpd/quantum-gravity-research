# SPARC Published Selection Replay

Previous turn acquired and inventoried the data and was progress. This batch
read and retained primary methods and applied documented selection rules.
The galaxy count reproduces; the point counts do not. No fitting or physics
claim follows from that mismatch.

## Sources And Conventions

`scripts/sparc_method_sources.py` retained versioned HTML sources in
`data/raw/sparc-method-sources-v1/`, with SHA256 receipts (1,029,086 bytes).
[RAR1610.08981v2](https://arxiv.org/html/1610.08981v2), SecII.1, excludes Q=3
and inclination<30 degrees, and requires errV/Vobs<0.1. It reports153 galaxies,
3149 points before the velocity cut,2693 after. Distance and inclination enter
the acceleration uncertainty and are shared across radii within each galaxy.

[Master1606.09251v1](https://arxiv.org/html/1606.09251v1), SecIII.3 Eq2, uses
signed squared components V*abs(V), including gas, for baryonic radial force.
The released stellar contributions use unit mass-to-light normalization;
helium is already included in the gas model. Do not square away a negative
component or apply an additional helium factor. Non-spherical geometry and
stellar mass assumptions remain nuisance issues, not quantum-gravity signals.

## Replay

`scripts/sparc_selection_gate.py` rechecks all four input hashes, reads the
catalogue using the already-documented whitespace parser, and applies the
paper cuts literally. Source row indices are saved per named galaxy under
`data/derived/sparc-selection-v1/selection.json`.

| Stage | Published | Current files |
| --- | ---: | ---: |
| Galaxies after Q/inclination cuts | 153 | 153 |
| Points in selected galaxies | 3149 | 3168 |
| Points after strict velocity-error cut | 2693 | 2696 |

The count gate fails. The first mismatch precedes the relative-error threshold,
so merely changing its strictness cannot account for the entire discrepancy.
Source evolution, tabulation precision or other unrecorded processing may be
relevant, but none has been established. No quality thresholds were tuned,
no galaxies were dropped by residuals, and no measurements were altered.
One unit test checks the strict10% boundary and nonpositive speed handling.

The independently downloaded anonymous RAR table still has2693 rows and the
14-bin counts still sum to2630. Those products are not treated as interchangeable
with the current selected rotation rows; the bin-domain explanation is unresolved.

## Next Bounded Check

Inspect the original author-hosted Table2 mass-model MRT alongside the ZIP:
compare named galaxy/radius records and precision, rather than guessing which
three points to remove. Then check whether published bin definitions account
for the RAR summary's excluded counts. Do not infer a novel force, faulty paper,
or sample bias from an unresolved file-version/selection mismatch.
Only after establishing a labelled reference sample should a nuisance-aware
galaxy-level holdout protocol be frozen. Research objective remains unachieved.
