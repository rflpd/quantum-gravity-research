# Observer Resolution Budget Passes

## Progress

The previous turn corroborated the main [.1,.9] frequency band but left the
joint late-time budget failed. This batch refines the remaining dominant
panels [.9,1.3], [-2,-1.65], [-1.65,-1.3] from saved Gauss64 to new Gauss96.
No physical parameters, source windows, observer definitions or thresholds
were changed. Completed 288 jobs with 16 concurrent workers; verified 576
source arrays and 288 angular inputs. Two observer-inverse tests pass.

## Whole-Band Result

All five tested intervals, three startup settings and three response variants
pass the unchanged 0.1% impact criterion, including the conservative version
that retains the main positive band's uniform-grid discrepancy.
The denominator is each newly assembled full finite-band response's interval
L2 norm. Separate panel differences and source-change envelopes are summed;
they are not allowed to cancel. Unchanged contributions are carried in absolute
units before division by the new norm.

Late 320..400M budgets, percentages for the limiting 30M startup:

| Variant | Refined-grid budget | Including uniform-grid discrepancy |
| --- | --- | --- |
| Raw | 0.013539% | 0.072792% |
| Equatorial | 0.009267% | 0.077283% |
| Equatorial + Gaussian | 0.005724% | 0.078146% |

The 60M and 90M late conservative budgets are at most 0.014954% and 0.005348%.
Changing these three fine panels alters the full late response by at most
9.684e-13 in relative interval norm. Thus the earlier late failures are
consistent with inadequate coarse32 comparisons; the existing fine64 values
were already closely corroborated by fine96. Old failed experiments remain
unchanged and archived.

## Important Limits

192 new cases still exceed the strict relative 1e-8 source-sampling target,
maximum 1.51273e-4. These occur in weak negative-frequency contributions.
Their finite-sum source-resolution-change impacts are tiny, but that is not
a bound on the true continuum source error. Do not describe this as all
accuracy tests passing.

The passed gate concerns measured numerical resolution changes for the fixed
finite [-2,2] model on t=0..400M, sampled every .25M, using the tested interval
norms. It does not establish pointwise accuracy, omitted-tail bounds, source
model correctness, all-mode reconstruction, detector strain, or independent
physical validity. This remains a single l=m=2 spheroidal curvature contribution.
There is no new physics finding and no quantum-gravity model validation.

## Exit Refinement And Validate Physics

Stop further frequency refinement of these bands absent new evidence. The
next checkpoint is independent physical/convention validation, not another
round of arbitrary late-time fitting.

During this batch, the saved README at
`data/raw/direct-wave-gsn-code-gate-v1/README.md` was re-read. It describes
homogeneous radial solutions and point-particle bound-orbit waveforms, not a
drop-in continuous-frequency plunge comparator. This agrees with the earlier
implementation audit; no Julia solver was installed or run in this batch.

Next bounded action: audit a pinned independent radial/source implementation
and define exactly what it can validate at matched spin, frequencies and
normalization. A radial-only agreement must be labelled radial-only. Before
claiming physical waveform agreement, require matched trajectory, finite
source windows, angular/Fourier conventions and a genuinely independently
implemented source-to-waveform calculation, or document its unavailability.
Do not substitute circular-orbit agreement or a different plunge trajectory
for this requirement. If full reproduction is unavailable, record the limit
and reassess this branch's scientific usefulness rather than indefinitely
refining an already numerically adequate control.

## Reproduction And Records

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_observer_budget_refinement.py
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_observer_reconstruction.py
```

Immutable output `data/derived/direct-wave-observer-budget-refinement-v1`
retains all jobs, source/angle hashes, new spectra, band-wise old/new transforms,
complete response arrays and interval budgets. Existing output refuses overwrite;
a fresh reproduction needs a versioned path. All processes terminal.
