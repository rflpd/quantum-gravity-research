# Mercury Reference-Model Results

Date: 2026-09-14. Status: observation-model validation, not an orbital fit or
evidence for a gravity anomaly. The ten-step research plan is not complete.

Latest follow-up: `mercury_tracking_artifact_audit.md` traces the extreme ODF
observation to a TNF time/phase discontinuity and independently isolates two
other residual spikes to a calibration-boundary/time-conversion artifact.

## Results

The MESSENGER trajectory kernel is complete and readable. It covers both pilot
arcs, including one-hour buffers, with 1,198 finite state evaluations. Its
348,106,752 bytes and SHA-256 are recorded in the download/verification manifests.

TudatPy 1.0.0 now processes the pilot ODFs. It supports the 6,693 two-way Doppler
observations used here; it skips 823 one-way Doppler observations. Range records
were not used in this comparison. Compression ratio 12 combines consecutive
observations according to Tudat's integration-time metadata; gaps and incomplete
groups can reduce the retained count. These pilot data have already been inspected
and are not a blinded discovery set.

| Arc | Compressed observations | No atmosphere corrections | With atmosphere corrections |
| --- | --- | --- | --- |
| January 6 | 164 | RMS 43.1887 mHz | RMS 7.0172 mHz |
| February 4 | 391 | Median absolute residual 12.0055 mHz | Median absolute residual 5.1773 mHz |

January's identical observations show a 6.1547-fold RMS reduction when tabulated
tropospheric and ionospheric corrections are included. No residual clipping was
used. This supports the usefulness of these corrections in our implementation;
it does not establish the completeness of the physical model.

February's RMS is dominated by an extreme raw observation. We report the median
alongside, not in place of, the full RMS retained in the JSON outputs. With media
corrections the compressed RMS is approximately 7.106 million Hz. An uncompressed
run of all 4,721 supported observations reproduces the extreme residual, so it
was not introduced by averaging.

## Traceable Outlier

- Product: `mess_rs_15035_035_odf.dat`, record index 4218 (zero based).
- Record starts at byte 152028; UTC 2015-02-04 14:28:09.500.
- Two-way Doppler: 1,686,280,155.679747581 Hz; receiving/transmitting station 65.
- Archive validity flag: 0 (valid).
- Previous and next records: 20,141.441946983 and 20,169.909775734 Hz, five seconds apart.

The independent struct decode agrees with PDS4 Tools, and Tudat reproduces the
outlier. Original binary MD5 matches its publisher label. This establishes an
isolated extreme datum in the archived product, not its physical or instrumental
cause. The subsequent TNF audit strongly supports a tracking/processing failure:
a missing second, out-of-range receiver noise and a phase deficit reproduce the
residual to approximately 0.029 Hz in a local trapezoidal check. The exact
hardware cause and a complete TNF-to-ODF reduction remain unknown. No raw file
was altered or automatically excluded. See the follow-up audit linked above.

The antenna calibration file also has one out-of-order event: record 4550 places
2015-01-19 after 2015-01-26. Our lookup sorts timestamps and refuses conflicting
configurations at the same time. There is one antenna switch during the January
arc and three during the February arc. No maneuver in the downloaded table
overlaps either observing arc; that does not remove the need for force modelling.

## Remaining Baseline Limitations

We use a fitted SPICE reference trajectory, Sun relativistic light time, Earth
orientation, default approximate DSN positions, frequency ramps from ODF and,
in the media runs, tabulated atmospheric corrections. We have not fitted initial
states, added the spacecraft antenna phase-center/attitude model, modelled station
displacements, or added solar-plasma effects. This is not reproduction of a full
published orbit solution. Reference trajectories may share input tracking data.

The February media run logs a boundary warning: one requested correction time
is 0.000872 seconds beyond a tabulated interval, and Tudat applies zero correction.
The timing audit now matches this to a 1 ms source-table gap and the released
Tudat TT-for-TDB approximation. A labelled interval-extension diagnostic removes
the two associated ~1.8 Hz spikes while leaving all other saved residuals
unchanged. This establishes the artifact, not a validated production fix. Full
logs and the original calibrations are retained; scientific fitting remains gated.

## String-Inspired Model Work

`scripts/dilaton_parameter_map.py` implements the linear massless-dilaton mapping
from Bernus et al., Eq. 27f-g; no observation fit is performed. Six tests check the
GR limit, universal-coupling relation, composition terms, sign degeneracy,
quadratic response and invalid inputs. All pass.

The map has zero first derivatives at the all-zero coupling point while retaining
quadratic sensitivity. A first-order sensitivity calculation in signed couplings
at GR would therefore miss information. Future tests need finite injections or
an appropriate nonlinear parameterization and must include the remaining
dynamics and light-time terms. This is an implementation constraint, not a novel
theoretical discovery. Source: https://arxiv.org/html/2301.01186v1

## Reproduction And Artifacts

```bash
.venv/bin/python scripts/repair_tudat_resources.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python scripts/messenger_reference_residuals.py --product mess_rs_15006_006_odf
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python scripts/messenger_reference_residuals.py --product mess_rs_15006_006_odf --media
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python scripts/messenger_reference_residuals.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python scripts/messenger_reference_residuals.py --media
.venv/bin/python scripts/summarize_messenger_reference_checks.py
.venv/bin/python -m unittest discover -s tests -p test_dilaton_parameter_map.py
.venv/bin/python scripts/dilaton_parameter_map.py
```

Outputs: `data/derived/messenger_reference_residuals/`, including CSVs, JSON
summaries, logs and `calibration_and_raw_outlier.png`. Canonical compressed outputs
have `_c12` suffixes; earlier unsuffixed files contain the same pilot runs.
The uncompressed diagnostic uses `_media_c1`.

Environment package inventory: `data/index/tudat_environment_packages.json`.
The initial conda install chose 0.9.0, which failed to load a shared library;
explicitly installing 1.0.0 resolved that. The resource package's bulk download
was truncated even though the installer returned success. The repair script
verifies 75 needed resource blobs (195,982,016 bytes) against a pinned upstream
Git tree and records local SHA-256 values. Nine excluded large resources are not
certified. Use the explicit four-kernel load in our script, not the broader
`load_standard_kernels()` call that requests additional unverified files.

Resources currently live under `~/.tudat/resource`; the conda environment is
`.tools/tudat`. Both matter when renaming/moving the workspace.

Observation-model implementation follows Tudat's public ODF workflow:
https://docs.tudat.space/en/latest/examples/tudatpy-examples/estimation/grail_residuals.html

## Plan Status And Next Experiment

Steps 1-2: core Mercury evidence audit, tracking acquisition, calibration
acquisition and decoding completed; detailed ancillary modelling remains.
Step 3: reference-observation calculation now runs; orbital fit still incomplete.
Steps 4-10: no completed observational search, held-out validation or replication.
Dilaton parameter algebra prepares step 6 but does not satisfy that step.

Next: validate production atmosphere timing/boundary handling; implement antenna
phase centers and verify their timing; reproduce a
short-arc fitted trajectory with nuisance parameters. Only then measure sensitivity
to a specified dilaton model. A fit to the current unexplained residuals would
prematurely assign known modelling gaps to new physics.
