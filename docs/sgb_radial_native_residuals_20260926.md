# Fresh Radial Residuals

## Completed Checks

Degree22 and30 raw exterior and diagnostically corrected horizon probes
were evaluated at90 and110 digits using the established routines with
only the fit path and native radial degree changed. All exterior residual
vectors and signed horizon rr values agree between precisions at40 saved
digits. The legacy exterior control matches degree26 exactly.

All four90-digit probe replays pass. The three-resolution comparison
replay also passes. Separate110-digit replays were not run. Horizon
boundary cancellation, exact Kerr ingoing metric and tensor roundtrip
assertions in the original routines all pass.

## Negative Result

Degree30 raw exterior maxima exceed degree26 at10 of12points. Examples:

| x | u | Degree22 | Degree26 | Degree30 |
| --- | --- | --- | --- | --- |
| .0003 | .9346353082573287 | 1.64267e-7 | 7.02841e-8 | 4.15040e-7 |
| .9993 | .9346353082573287 | 3.60522e-8 | 5.70109e-8 | 3.29019e-7 |
| .9993 | .997 | 1.97024e-7 | 6.52620e-7 | 4.08921e-7 |

Signed corrected ingoing rr at true-root offset1e-10:

| u | Degree22 | Degree26 | Degree30 |
| --- | --- | --- | --- |
| .137 | -1.13940e-7 | 1.93311e-7 | -9.03804e-8 |
| .731 | 6.32109e-7 | -5.68679e-7 | -1.02533e-6 |
| .9999 | -6.39540e-7 | 7.46233e-7 | -2.54936e-6 |

The near-axis degree30 corrected residual magnitude is about3.42 times
degree26. Agreement across working precision does not establish accuracy
of the underlying binary64 solve or input operators. Nor does it validate
the continuum solution: these remain finite, coordinate-dependent probes.
Exterior frame-scaled maxima and corrected horizon rr are different
diagnostics and must not be combined into one error norm.

This confirms no demonstrated convergence in the current radial sequence.
It does not falsify the physical theory or prove convergence impossible.
Do not select the finest or locally best fit as a qualified metric.

## Coordinate Detail

Residual routines use decimal-string x/u coordinates inherited from the
reference probes. The preceding field-difference script uses the binary64
representations of the same nominal coordinates. Each comparison internally
uses identical coordinates across degrees, but field differences and
residual tables are not evaluated at bit-identical coordinates to each other.
Future joint localization should explicitly use one coordinate convention.

## Provenance And Reproduction

Wrapper: `scripts/sgb_split_radial_probes.py`.
Comparison: `scripts/sgb_radial_probe_compare.py`.
Individual results: `data/derived/sgb-split-radial-fit-v1/degree-{22,30}/`
files `exterior-{90,110}.json` and `horizon-{90,110}.json`.
Comparison with all12 exterior and6 horizon rows:
`data/derived/sgb-split-radial-probe-comparison-v1/report.json`.
Reports retain script/input hashes and full signed residual strings.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_probes.py --n 22 --mode exterior --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_probes.py --n 22 --mode horizon --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_probes.py --n 30 --mode exterior --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_probes.py --n 30 --mode horizon --digits 90 --verify
python3 scripts/sgb_radial_probe_compare.py --verify
```

## Next Bounded Investigation

Localize dominant residual components and field differences using one
coordinate convention. Check how much binary64 solve error and stored
operator expansion/source error could contribute before another resolution
increase. Fixed angular resolution, sampling and conditioning remain
possible limitations, not established causes. Retain all negative results;
no new ringdown prediction or new physics is supported by this batch.
