# EHT visibility acquisition, 2026-09-25

## Outcome

Actual M87 polarized visibility measurements acquired, not just browser pages.
Eight UVFITS files from public release 2026-D01-01 are saved under
`data/raw/eht-visibilities-v1/`. All eight match publisher byte counts and MD5;
local SHA256, original paths, redirect URLs and source metadata are retained.
This is acquisition and coverage progress, not an axion detection or GR/QM result.

The prior turn was a user-requested status explanation, not research progress.
This batch moves the authoritative state from metadata-only to verified data.

## Reproducibility

- `scripts/eht_release_inventory.py`: public browser scripts and root metadata.
- `scripts/eht_release_tree.py`: complete bounded directory traversal and inventory.
- `scripts/eht_visibility_fetch.py`: all eight downloads and strict FITS validation.
- `scripts/eht_visibility_coverage.py`: read-only timestamp and weight diagnostics.
- `data/derived/eht-visibility-coverage-v1/report.json`: coverage results.

All scripts exited zero. Per-file errors remain explicit in download receipts;
an exit code alone is not evidence that every FITS file passed validation.
Output directories are immutable: reruns require a new version, not overwriting.
The first inventory script mistakenly tried JSON decoding on the plain README
preview; the response bytes were preserved. The tree script verified those
3224 bytes against publisher MD5 d4127347b576e1424a4731f3eb310c76 and saved
`data/raw/eht-release-tree-v1/README.verified.md`. This was not a download failure.

Public routing was derived from the browser's own JavaScript. The ordinary
download route redirected to de.cyverse.org/anon-files and returned FITS data.
No authentication, CAPTCHA manipulation or restricted endpoint was used.

## Coverage and limitations

The README describes six date-band datasets. There are eight files because
April 18, 2021 has additional calibration versions. Do not count these as
independent observations or combine them as additional exposure.

| Local file | Session/band | Rows | Rows with four finite, positive-weight correlations |
| --- | --- | ---: | ---: |
| 00 | 2018 b3 | 7317 | see machine report |
| 01 | 2018 b4 | 8004 | 6711 |
| 02 | Apr 13 2021 b3 | 15429 | 13118 |
| 03 | Apr 13 2021 b4 | 13818 | 13818 |
| 04 | Apr 18 2021 b3, alternative | 25964 | 24666 |
| 05 | Apr 18 2021 b3, network calibrated | 24666 | 24666 |
| 06 | Apr 18 2021 b4, alternative | 26722 | 26012 |
| 07 | Apr 18 2021 b4, network calibrated | 26012 | 26012 |

Actual timestamps cross UTC midnight: 2018 b3 spans Apr 20 23:03:45 to
Apr 21 06:52:55, about 7.82 h. Apr 13 bands span about 13.50/11.88 h;
Apr 18 spans about 16 h. These are extrema, not uninterrupted exposures.
Duplicate DATE parameters were summed through Astropy's random-group reader.
Exact timestamp counts can be inflated by floating-point differences across
baselines; synchronization tolerances need explicit validation.

Files 02, 04 and 06 fail strict Astropy FITS verification on XTENSION keywords
in HDUs 1 and 2, despite matching publisher MD5. Read-only parsing succeeds.
No original header was modified. This is a format issue, not a scientific anomaly.
All 2021 INTTIM parameters are zero, so they cannot independently verify the
10-second averaging suggested by filenames. The Apr 13 station table includes
SZ, absent from the README station list; station identity must be resolved
from release/pipeline provenance before interpretation. Header CRVAL4 values
are reference frequencies, not yet a verified band-center reconstruction.

Positive weights are not proof of sufficient cross-hand SNR, invertible
visibility matrices, simultaneous quadrangles or a useful axion limit.

## Next batch

1. Validate time alignment, station numbers/names and full frequency convention
   against the source paper, AIPS FQ tables and a mature EHT reader.
2. Diagnose the three header issues without changing raw files; document any
   necessary in-memory normalization and cross-check with an independent reader.
3. Inventory simultaneous quadrangles and cross-hand noise. Use one justified
   calibration version per date/band, with alternatives as controls only.
4. Establish closure-trace covariance and injected spatial-polarization recovery
   before any axion fit; require plasma nulls and prior-art checks.

No ongoing process remains. No fit, independent review or discovery occurred.
