# Fixed-Step Physical Control

## Recovery And Verification

Recovered all1592 degree26 parameters from the predetermined third
residual-correction step. Both the stored extended solution and column
scales were converted via exact integer ratios, without a binary64
round-trip of the solution. The original rounded map remains fixed.
Recovery at100/120 digits agrees at70 serialized digits for every
parameter;387 disagreements at80 digits are retained. Recovery replay
passes exact report equality. Max parameter change from the original fit
is7.030223079e-11. This is not a bound on physical field changes.

Fresh exterior and diagnostically corrected horizon probes were evaluated
at90/110 digits. All exterior eight-component vectors and signed horizon
rr values agree at40 digits. Both90-digit full probe replays pass;
separate110-digit replays were not run.

## Mixed Physical Outcome

Eight of12 raw exterior maxima decrease; four increase. Examples:

| x | u | Original | Fixed step3 |
| --- | --- | --- | --- |
| .03 | .9346353082573287 | 4.26322e-9 | 1.35427e-9 |
| .003 | .997 | 9.56483e-8 | 1.42314e-7 |
| .0003 | .997 | 2.13504e-7 | 2.81119e-7 |
| .9993 | .997 | 6.52620e-7 | 6.46476e-7 |

Signed corrected ingoing rr, true-root offset1e-10:

| u | Original | Fixed step3 |
| --- | --- | --- |
| .137 | 1.933112854e-7 | 1.810011495e-7 |
| .731 | -5.686791869e-7 | -5.718691054e-7 |
| .9999 | 7.462328243e-7 | 1.008460213e-6 |

Two of three horizon magnitudes worsen, with the near-axis magnitude
increasing about35%. The correction's improved algebraic stationarity
does not translate into uniform physical residual improvement. This is
evidence against treating this solve correction alone as a general fix;
it does not rule out all solve-accuracy effects or establish their size
relative to input/discretization errors. No convergence claim is supported.

The exterior and corrected horizon diagnostics have different scalings and
coordinate meanings. Neither is an invariant error norm, and the horizon
correction is not a global refit. No iterate was selected after inspecting
these probes. Original fits and all correction iterates remain retained.

## Artifacts

`scripts/sgb_refinement_recovery.py` and `scripts/sgb_refinement_probes.py`.
Results under `data/derived/sgb-refinement-recovery-v1/`: report.json,
recovery.json, replay-recovery.json, replay.json, and exterior/horizon
90/110 JSON reports with source/input hashes and signed residual strings.
The recovery replay artifact already exists and is exclusive; do not
overwrite it by rerunning. Probe replays are read-only:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_refinement_probes.py --mode exterior --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_refinement_probes.py --mode horizon --digits 90 --verify
```

## Next Investigation

Keep the refinement as a mixed-result control, not a replacement qualified
fit. Inspect stored local-operator/source and basis-expansion errors against
fresh high-precision evaluations at prescribed points, at fixed field
parameters, to separate input error from solve effects. Do not increase
radial degree or run additional correction steps without evidence guiding
that choice. Degree30's earlier unexplained refinement replay failure
remains recorded. No qualified metric, ringdown prediction or new physics.
