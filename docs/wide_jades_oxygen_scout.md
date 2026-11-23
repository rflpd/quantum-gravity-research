# WIDE/JADES Oxygen Scout

Last updated: 2026-09-14.

## Purpose

Increase the probability of success by moving from one-object interpretation to
a population search.

The target signature is:

```text
strong [O III]5007
supporting [O III]4959
weak or absent [O II]3727
redshift high enough to matter for early-universe pressure
```

## New Data Pulled

```text
WIDE manifest: data/manifests/wide_candidate_products.csv
WIDE broad manifest: data/manifests/wide_products_broad.csv
WIDE downloaded spectra: data/raw/wide-spec1d-pilot/downloaded_wide_spec1d_pilot.csv

JADES manifest: data/manifests/jades_candidate_products.csv
JADES downloaded spectra: data/raw/jades-x1d-pilot/downloaded_jades_x1d_pilot.csv
```

Downloaded:

```text
400 WIDE clear-prism 1D spectra, about 18.7 MB
400 JADES clear-prism 1D spectra, about 9.9 MB
```

## Scripts

```text
baseline scanner: scripts/scan_wide_spectra_pilot.py
peak-pair oxygen matcher: scripts/build_peak_pair_oxygen_candidates.py
JADES catalog verifier: scripts/verify_peak_pair_with_jades_catalog.py
```

## Outputs

```text
WIDE baseline scan: data/index/wide_spec1d_pilot_scan.csv
JADES baseline scan: data/index/jades_x1d_pilot_scan.csv
high-z oxygen candidates: data/index/peak_pair_oxygen_candidates_highz.csv
JADES verified candidates: data/index/peak_pair_oxygen_candidates_jades_verified.csv
plots: data/derived/peak_pair_oxygen_candidates/
```

## Result

The high-z peak-pair scout produced:

```text
73 high-z [O III] peak-pair candidates
33 strong-[O III]/weak-[O II] peak-pair candidates
```

The local JADES catalog cross-check confirms many of the blind redshifts. Top
catalog-confirmed weak-[O II] candidates include:

```text
goods-n-mediumhst-00000721  blind z=5.19025  catalog z=5.17805  score=64.656
goods-n-mediumhst-00000954  blind z=6.76267  catalog z=6.75960  score=61.950
goods-n-mediumhst-00001066  blind z=6.75019  catalog z=6.74716  score=53.007
goods-n-mediumhst-00001899  blind z=8.28959  catalog z=8.27864  score=50.910
goods-n-mediumhst-00001223  blind z=6.58578  catalog z=6.59068  score=50.773
goods-n-mediumhst-00000988  blind z=6.32546  catalog z=6.31192  score=49.398
goods-n-mediumhst-00001129  blind z=7.09243  catalog z=7.08656  score=48.531
```

## Interpretation

This is not a black-hole discovery. It is a major search-improvement result:

```text
MSA 10025 now has a comparison population.
The peak-pair method can recover catalog-consistent high-z line systems.
The next test is to compare MSA 10025 against these analogs, not in isolation.
```

This changes the plan. Instead of asking "is MSA 10025 weird?", ask:

```text
where does MSA 10025 sit relative to catalog-confirmed high-z strong-[O III] /
weak-[O II] analogs?
```

## Caveats

The peak-pair scout is a fast filter:

```text
not a calibrated line fit
not a 2D confirmation
can confuse aliases where multiple lines are strong
needs catalog redshift and line-flux verification
```

JADES candidates are stronger than WIDE candidates at this stage because local
JADES catalog redshift context is already available. WIDE needs a comparable
redshift/catalog join before promotion.

## Next

1. Join JADES verified analogs to catalog line fluxes and compute O32/R23.
2. Compare MSA 10025 ratios to the JADES analog distribution.
3. Download or locate 2D `s2d` products for the top JADES analogs.
4. Run `scripts/check_2d_line_contrast.py` on the top analogs where 2D products
   exist.
5. Promote only objects that survive catalog redshift, 1D flux, and 2D contrast.
