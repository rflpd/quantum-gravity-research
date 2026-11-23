# Final Theory Research Plan

Latest approved revision (2026-09-14, first milestone reported; programme incomplete):
[Physics Bridge: Next Steps, Revision 2](physics_bridge_next_steps_v2.md).
This keeps measurement validation and theory/sensitivity assessment in parallel,
and distinguishes an improved classical model from evidence for quantum gravity.

Approved revision (2026-09-14):
[Physics Bridge: Next Ten Steps](physics_bridge_next_10_steps.md). It updates
the cross-project strategy after the real-data ringdown pilot and CERN/fusion
discussion. It does not mark old steps complete. The material below is retained
as historical planning context.

Priority update (2026-09-14): see
[Next Ten Steps: A Mercury-Style Discovery](mercury_discovery_next_10_steps.md).
That plan supersedes the immediate work ordering below. The Mercury hidden-variable
search uses GR-generated targets for other planets, so its recovery is synthetic
calibration, not independent observational validation. Heuristic ledger scores
must not be interpreted as discovery probabilities.

Last updated: 2026-09-13.

This project cannot simply "find the final theory" by looking at one dataset.
The credible route is to build a machine that finds residuals, guesses hidden
variables, and destroys bad guesses quickly.

The LLM-native advantage is throughput plus memory:

```text
generate many candidate explanations;
turn each one into a test;
run the controls;
record what survived and what failed;
keep iterating without losing the trail.
```

## Core Hypothesis

The final theory, if reachable from observational data, should show up as a
stable mismatch between current models and nature.

Mercury is the calibration example:

```text
Newtonian model + known perturbations left a residual.
GR explained the residual with spacetime curvature.
The correction scaled with GM/(a c^2), orbit shape, and orbital accumulation.
```

The JWST/black-hole/cosmology version:

```text
standard astrophysics + GR + LCDM may leave residuals in early compact objects,
black-hole growth, high-ionization spectra, lensing, timing, or gravitational waves.
```

## Work Streams

### 0. Hypothesis Ledger

Purpose: make ideas machine-readable instead of letting them remain vague.

Current files:

```text
script: scripts/build_hypothesis_ledger.py
table: data/index/hypothesis_ledger.csv
plot: data/derived/hypothesis_ledger/hypothesis_survival.png
```

Current top hypotheses:

```text
H03  active lead          MSA 10025 extreme high-z narrow-line ionization pressure
H01  known-control pass   Mercury residual GR-like hidden variable
H04  calibration lead     MSA 301 lower-z broad-line/accretion-like control
H05  negative control     MSA 100004 same-redshift false-positive control
H06  program hypothesis   cross-domain residual compression
```

Every future idea should enter this ledger with:

```text
claim
current evidence
controls
falsifier
next test
next command
survival score
status
```

### 1. Mercury Hidden-Variable Calibration

Purpose: prove that the inverse method can rediscover known physics.

Current scripts:

```text
scripts/mercury_precession_benchmark.py
scripts/mercury_equation_sandbox.py
scripts/mercury_hidden_variable_search.py
```

Current result:

```text
best hidden variable ~= (GM / a c^2) * 1/(1 - e^2), accumulated per orbit
```

Next:

```text
run finer hidden-variable grid with --step 0.125
add high-eccentricity Solar System controls such as Icarus/asteroids
add binary pulsar precession as a strong-field timing control if data is available
reject any equation that fits Mercury but fails controls
```

### 2. JWST Extreme Object Residuals

Purpose: find early-universe objects where ordinary explanations are strained.

Current lead:

```text
MSA 10025
z = 7.882
physical lane = extreme_ionization_parameter_candidate
O32 ~= 45.47
R23 ~= 25.66
[O III]5007 / H-beta ~= 8.43
[O III]5007 / [O III]4959 ~= 3.06
2D trace supported
broad-line model not preferred
```

Current crude physical lane comparison:

```text
dense_gas_extreme_emitter                  0.427
obscured_weak_xray_accretion               0.281
low_metallicity_high_ionization_starburst  0.224
shock_feedback_enhanced                    0.068
ordinary_star_forming_hii                  ~0
```

O32 stress-test update:

```text
script: scripts/stress_test_msa10025_oii_o32.py
table: data/index/msa10025_oii_o32_stress_test.csv
plot: data/derived/msa10025_oii_o32_stress_test/o32_robustness.png
result: 48 / 52 tested extraction/threshold settings remain extreme O32 or lower-limit extreme O32
```

Controls:

```text
MSA 100004: same-redshift control, 2D trace not supported
MSA 301: lower-redshift broad-line calibration source
28-target local broad/narrow comparison pass
```

Next:

```text
replace toy lane comparison with an instrumental-resolution physical grid
stress-test the O II window because O32 drives the result
search larger JWST/JADES/FRESCO/WIDE samples for MSA-10025-like objects
promote only residuals that survive independent-field controls
```

### 3. Black-Hole Growth And LRD Frontier

Purpose: connect local candidates to the current JWST frontier.

The current literature treats compact red JWST sources / little red dots as an
open problem: they may be AGN, compact star-forming systems, dense gas around
black holes, or mixed host/accretion systems.

Local strategy:

```text
do not use red color alone
require spectrum, morphology, line ratios, X-ray/radio/sub-mm checks where possible
separate broad-line AGN candidates from extreme narrow-line candidates
use MSA 301 as a broad-line/accretion-like calibration object
use MSA 100004 as a same-redshift false-positive control
```

### 4. Multi-Messenger Gravity Checks

Purpose: avoid trying to infer gravity from JWST spectra alone.

Needed lanes:

```text
Solar System precession
binary pulsars
stellar orbits around Sgr A*
black-hole shadows
gravitational-wave ringdowns
cosmological expansion / CMB / large-scale structure
```

Rule:

```text
any proposed gravity correction must survive weak-field, strong-field, and cosmological controls
```

### 5. Equation Discovery Loop

Purpose: let data suggest new variables, but punish overfitting.

Loop:

```text
1. fit the known model
2. measure stable residuals
3. search for hidden variables that compress those residuals
4. require dimensional consistency
5. test on controls not used in the fit
6. keep only variables that improve multiple lanes
7. turn surviving variables into candidate equations
```

Current operating rule:

```text
one-object fit = clue
fit plus controls = hypothesis
fit plus controls plus independent field = candidate law
cross-domain compression = possible path toward final theory
```

## Einstein Move: Simplify To The Invariant

The current invariant to chase in the JWST lane is not "black hole" as a label.
It is this survived residual pattern:

```text
high-z compact red source
strong local 2D [O III] contrast
weak [O II]
narrow-line profile
same-redshift control failure
```

The first stricter local-contrast check produced:

```text
note: docs/msa10025_diagnostic_2d_line_contrast.md
script: scripts/check_2d_line_contrast.py
MSA 10025: [O III]4959 SNR ~= 7.68, [O III]5007 SNR ~= 8.24
MSA 100004: [O III]4959 SNR ~= -0.28, [O III]5007 SNR ~= -0.15
```

This narrows the claim. The loose diagnostic 2D trace check found trace flux at
many expected wavelengths, but local sideband contrast keeps only the [O III]
doublet as strong. That is progress because it removes a seductive false lead.

The same stricter test was then run across the full local downloaded `s2d`
sample:

```text
note: docs/local_2d_line_contrast_sample.md
script: scripts/build_2d_line_contrast_sample.py
summary: data/index/2d_line_contrast_sample_summary.csv
```

Current local survivors:

```text
MSA 301:   lower-redshift strong-[O III]/weak-[O II] calibration object
MSA 10025: high-redshift strong-[O III]/weak-[O II] frontier lead
```

Current local non-survivors:

```text
MSA 100004 same-redshift control
JADES 1074111 local downloaded spectra
UHZ1 for [O III], because [O III] is outside the local wavelength coverage
```

The immediate cross-domain schema should track:

```text
dimensionless potential / compactness
orbit-shape or geometry factor
accumulation count or time baseline
ionization hardness
density / opacity proxy
residual after ordinary model
control survival score
```

## What Would Count As Progress

Small progress:

```text
a candidate is demoted by a better control
a residual becomes more specific
a guessed variable is rejected cleanly
```

Medium progress:

```text
one variable helps explain multiple objects in one lane
one physical model fails repeatedly across a class
one candidate survives spectrum, imaging, and external checks
```

Major progress:

```text
one correction structure improves Solar System, black-hole, and cosmology lanes
without adding one free parameter per object
```

## Current Status

We have not found the final theory.

We have built the first pieces of the machine:

```text
Mercury inverse-variable sandbox rediscovers the GR-like scaling.
MSA 10025 is now a concrete extreme-ionization high-redshift target.
Toy physical lane comparison favors dense extreme gas, with obscured accretion still alive.
MSA 100004 is a falsified same-redshift control.
MSA 301 is a lower-redshift broad-line calibration source.
Hypothesis ledger now ranks claims and records falsifiers.
```

## Immediate Queue

1. Download/search larger JWST/JADES/FRESCO/WIDE 2D samples for MSA-10025-like high-O32,
   high-[O III]/H-beta, narrow-line objects.
2. Replace the MSA 10025 toy lane comparison with a better physical grid.
3. Promote the 2D line-contrast batch scorer from local sample to archive-scale candidate filtering.
4. Add high-eccentricity Solar System controls to the Mercury hidden-variable
   search.
5. Build the cross-domain residual schema so Mercury-like gravity variables and
   JWST-like ionization variables can be compared as structured features.
