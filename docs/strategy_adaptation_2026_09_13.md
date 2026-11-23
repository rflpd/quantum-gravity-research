# Strategy Adaptation

Last updated: 2026-09-13.

The search should adapt. The first fast parallel pass found many strong-line
spectra, but most are likely ordinary line-rich galaxies or useful controls.
The bridge goal needs a stricter target definition.

## What Changed

The working search target is now:

```text
objects whose observables do not settle cleanly into one physical explanation
```

That means ranking by contradiction and falsifiability, not just brightness or
line SNR.

## Why

Current JWST frontier literature says little red dots and compact early systems
are ambiguous: they can look like AGN, dense star-forming systems, black-hole
envelopes, or mixed central-engine/host systems. X-ray weakness is not a simple
rejection of accretion because dense gas, obscuration, or low coronal efficiency
can suppress X-ray/radio emission.

Useful current references:

```text
Little Red Dots: The Assembly of Early Supermassive Black Holes in the JWST Era
https://arxiv.org/abs/2601.00089

Black Hole Stars Across the Universe: Identifying Central Engine Dominated
Little Red Dots at z~1.5-9.5
https://arxiv.org/abs/2606.17271

JWST's little red dots: an emerging population of young, low-mass AGN cocooned
in dense ionized gas
https://arxiv.org/abs/2503.16595
```

## New Search Priorities

Promote candidates with:

- secure spectroscopic redshift;
- compact or point-like rest-optical morphology;
- red rest-optical/blue UV or other V-shaped SED hints;
- broad Balmer or strong Balmer-line excess;
- high-ionization or coronal-line hints;
- variability, especially line variability;
- X-ray/radio evidence if present, but do not require it;
- near-tied physical template explanations;
- elevated phase-cycle/curl proxy.

Deprioritize candidates that are only:

- bright line emitters with no ambiguity;
- photometric-only high-redshift leads without local image sanity support;
- X-ray matches whose centroids clearly belong to a neighbor;
- files/products already checked and ledgered as low value.

## Current Leads After Adaptation

The bridge-pressure ranking is now the main queue:

```text
data/index/bridge_pressure_candidates.csv
```

Top lanes:

```text
UHZ1: strongest externally anchored black-hole/accretion lane.
MSA 10025: strongest local high-redshift tension lane.
MSA 100004: strongest explanation-instability lane; dusty growth and frontier
red assembly are nearly tied.
JADES 00000772: concrete follow-up lead with secure JADES redshift, strong
Balmer-line spectrum, and a strict HEASARC broad X-ray-lane association that
requires origin-catalog verification.
```

## Parallel Execution Policy

Use 32 workers for local search:

```bash
python scripts/batch_jades_image_sanity.py --workers 32 --no-plots
python scripts/scan_wide_spectra_pilot.py --workers 32 --plot-top 0
python scripts/analyze_light_wave_structure.py --workers 32 --no-plots
python scripts/build_retention_ledger.py --workers 32
python scripts/build_verification_manifest.py --workers 32
```

Use small batches for remote searches:

```bash
python scripts/crossmatch_jades_xray.py --workers 4 --top 60
python scripts/crossmatch_heasarc_xray.py --workers 4 --top 12
python scripts/query_candidate_products.py --workers 4 --top 10
```

Remote calls should write small, finished outputs. If a remote batch stalls,
terminate it and reduce `--top` before retrying.

## Next Scientific Move

For the bridge question, the next best evidence is not more generic strong-line
spectra. It is:

1. verify the exact origin and uncertainty of the JADES 00000772 X-ray source;
2. fit broad/narrow Balmer structure for UHZ1, QSO1A, MSA 10025, MSA 100004,
   and JADES 00000772;
3. search for multi-epoch line or continuum variability where repeated products
   exist;
4. use negative X-ray evidence as a physical feature, not as a discard rule;
5. keep all low-value raw files ledgered so disk can be reclaimed without
   losing reproducibility.

For near-tie objects such as MSA 100004, use the 2D spectrum as a falsification
check:

```bash
python scripts/check_2d_spectrum_trace.py
```

This tests whether the expected line wavelengths land on the 2D spectral trace
instead of trusting the 1D extraction alone.

Summarize all 2D trace checks:

```bash
python scripts/build_2d_trace_evidence.py
python scripts/build_mercury_style_residuals.py
```

The residual table then promotes 2D-supported high-redshift residuals and
demotes near-ties that are not supported in the 2D trace.
