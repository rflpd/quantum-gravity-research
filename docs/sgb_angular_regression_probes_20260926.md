# Angular Physical Regression Probes

Completed raw exterior and diagnostic corrected-horizon probes for
angular26/34 at fixed radial26, at90 and110 digits. All exterior residual
vectors and signed horizon rr values agree at40 digits. Legacy exterior
controls match the angular30 reference exactly. All four90-digit probe
replays and the comparison replay pass. Separate110-digit replays were
not run. Original boundary/ingoing-Kerr/roundtrip assertions pass.

## Mixed Outcome

Angular34 exterior maxima exceed angular30 at10 of12 regression points.
For example, at x=.0003,u=.9346353082573287 the maximum increases from
7.02841e-8 to5.64144e-7; at x=.9993 with the same u it increases from
5.70109e-8 to4.16259e-7. Two points improve, so this is not uniform
degradation either. Do not select angular30 as a qualified solution merely
because it performs better on inspected probes.

Signed corrected ingoing rr at true-root offset1e-10:

| u | Angular26 | Angular30 | Angular34 |
| --- | --- | --- | --- |
| .137 | 1.764724376e-5 | 1.933112854e-7 | -5.759137661e-8 |
| .731 | 1.085557215e-5 | -5.686791869e-7 | 1.635836678e-6 |
| .9999 | -3.112459082e-5 | 7.462328243e-7 | 3.741959092e-6 |

Angular34 worsens the magnitude at two of three angles versus30, about
fivefold near the axis. Angular26 is substantially worse on the horizon
diagnostic. These regression residuals do not establish a stable solution
or monotonic residual improvement. Native field/derivative convergence
must still be checked; residual maxima alone do not prove or disprove
mathematical convergence of the approximation sequence.

## Limits

Exterior frame-scaled maxima and corrected horizon rr are distinct,
coordinate-dependent diagnostics. The horizon correction is not a global
refit, and finite offsets are not a demonstrated horizon limit. These
points were already inspected in previous work; they are regression
controls, not independent validation of a discovery.

## Artifacts

`scripts/sgb_angular_probes.py` and `scripts/sgb_angular_probe_compare.py`.
Individual reports under `data/derived/sgb-angular-fit-v1/angular-{26,34}/`
in exterior/horizon90/110 JSON files retain residual strings and hashes.
Comparison: `data/derived/sgb-angular-probe-comparison-v1/report.json`.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_probes.py --lmax 26 --mode exterior --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_probes.py --lmax 26 --mode horizon --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_probes.py --lmax 34 --mode exterior --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_probes.py --lmax 34 --mode horizon --digits 90 --verify
python3 scripts/sgb_angular_probe_compare.py --verify
```

All completed successfully. Next evaluate all three fits at the18
predeclared decimal validation points, retaining native jets as well as
fresh residuals at90/110 digits. Compare successive field differences;
keep the protocol fixed despite this mixed regression outcome. No
qualified metric, ringdown prediction or new physics in this batch.
