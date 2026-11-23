# Performance Plan

Last updated: 2026-09-13.

The goal is to raise the number of scientifically verifiable candidates checked
per hour without weakening the evidence standard. Use high concurrency for local
FITS measurement, modest concurrency for archive/network calls, and postpone
plot generation until after candidate ranking.

## Fast Hunt Profile

Use this profile when the aim is to search broadly.

```bash
. .venv/bin/activate

python scripts/batch_jades_image_sanity.py \
  --top 500 \
  --plot-top 0 \
  --no-plots \
  --workers 32

python scripts/scan_wide_spectra_pilot.py \
  --manifest data/raw/wide-spectra-pilot/downloaded_wide_spectra_pilot.csv \
  --root data/raw/wide-spectra-pilot \
  --out data/index/wide_spectra_pilot_scan.csv \
  --outdir data/derived/wide_spectra_pilot_scan \
  --extraction EXTRACT1D \
  --plot-top 0 \
  --workers 32

python scripts/analyze_light_wave_structure.py \
  --msa-id all \
  --workers 32 \
  --no-plots
```

These are local CPU/disk tasks. They can use the 32 available threads because
they mostly read local FITS data and compute rankings. If the machine becomes
I/O-bound, reduce to 16 workers.

## Network Profile

Use modest concurrency for remote services.

```bash
python scripts/download_hlsp_manifest.py \
  --manifest data/manifests/wide_hlsp_products.csv \
  --outdir data/raw/wide-spectra-pilot \
  --downloaded-manifest data/raw/wide-spectra-pilot/downloaded_wide_spectra_pilot.csv \
  --limit 250 \
  --download \
  --workers 4

python scripts/crossmatch_jades_xray.py \
  --targets data/index/jades_spectra_catalog_context.csv \
  --out data/index/jades_frontier_xray_crossmatch_r3arcsec.csv \
  --top 60 \
  --radius-arcsec 3 \
  --workers 4
```

Remote archive and catalog services are usually latency-bound. Recommended
values are 4 workers for HEASARC crossmatches and 4-8 workers for MAST/STScI
downloads. Avoid 32 workers for remote calls unless a service explicitly permits
that load.

## Inspect Survivors

After the broad search, regenerate plots only for high-value rows.

```bash
python scripts/batch_jades_image_sanity.py \
  --top 120 \
  --plot-top 40 \
  --workers 16

python scripts/analyze_light_wave_structure.py \
  --msa-id 10025,110003
```

The broad pass should answer "which rows deserve attention?" The inspection
pass should answer "what does the evidence actually look like?"

## Verification

After any substantial hunt, rebuild the local manifest.

```bash
python scripts/build_verification_manifest.py
```

Use all local threads when rebuilding large evidence ledgers:

```bash
python scripts/build_retention_ledger.py --hash --workers 32
python scripts/build_verification_manifest.py --workers 32
```

Keep discovery claims conservative. A candidate moves forward only when its
position, spectrum/image product, derived table row, and external crossmatch are
reproducible from local files or cited archive products.

## Current Accelerators

- `scripts/batch_jades_image_sanity.py` supports `--workers` and `--no-plots`.
- `scripts/scan_wide_spectra_pilot.py` supports `--workers`.
- `scripts/analyze_light_wave_structure.py` supports `--workers` in `--no-plots`
  mode.
- `scripts/download_hlsp_manifest.py` supports resumable parallel downloads via
  `--workers`.
- `scripts/crossmatch_jades_xray.py` supports parallel target-catalog queries
  via `--workers` and writes partial output while running.
- `scripts/crossmatch_heasarc_xray.py` supports parallel target-catalog queries
  via `--workers`.
- `scripts/build_retention_ledger.py` and `scripts/build_verification_manifest.py`
  support `--workers` for parallel local file inspection and hashing.
- `scripts/query_candidate_products.py` supports modest parallel MAST metadata
  queries via `--workers`.
- `scripts/download_manifest_subset.py` supports parallel filtered downloads
  from an existing manifest via `--workers`.

## What This Speeds Up

The faster pipeline increases our chance of finding:

- high-redshift compact sources whose colors survive local image sanity checks;
- spectra with unusual high-ionization or broad residual structure;
- candidates where JWST infrared evidence and X-ray catalog evidence align;
- outliers in the phase-cycle/equation-pressure table that deserve deeper
  physical modeling.

It does not by itself prove black-hole activity. Speed helps us search the
candidate space; verification still comes from repeatable positional,
spectroscopic, photometric, and cross-observatory evidence.
