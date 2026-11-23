# Fixed-Coverage Radial Refinement

## Controlled Batch

Previous batch prepared reusable HP operators. This batch holds all coverage
fixed:1728 original double-assembled points plus261 added HP points, frozen
numeric weights, coefficient boundary conditions and angular30. Radial degree
alone varies22/26/30. Three fit workers run concurrently;16 workers expand the
added local operators before fitting. No validation points enter training.

Scripts: `sgb_covered_radial_expansion.py`, `sgb_covered_radial_sequence.py`,
`sgb_covered_radial_exterior.py`, `sgb_covered_radial_horizon.py`,
`sgb_covered_radial_diagnostic.py`. Outputs use matching
`sgb-covered-radial-*` folders under data/derived.

## Results

| Radial degree | Rank | Condition | Cached interior max | Fresh corrected exterior max | Corrected horizon max |
|---|---:|---:|---:|---:|---:|
| 22 | 1291 | 9.128e6 | 3.251015e-8 | 3.954586e-8 | 6.557753e-7 |
| 26 | 1543 | 1.309e7 | 6.582720e-8 | 1.824899e-8 | 5.373339e-7 |
| 30 | 1795 | 2.914e7 | 1.746230e-7 | 2.376278e-8 | 1.201520e-6 |

Horizon maxima are over the three common angles at exact-root offset1e-10,
using corrected ingoing covariant components. Exterior maxima use12 fresh
common90digit probes. Neither is an invariant/global error norm.

The fresh exterior and horizon maxima improve22->26 then worsen26->30.
Successive corrected field differences (value,r,u,rr,ru,uu) are:

- 22->26: [4.359e-10,1.639e-9,1.855e-10,3.352e-7,1.118e-8,6.299e-9].
- 26->30: [2.058e-9,2.446e-9,5.588e-10,4.664e-7,2.662e-7,5.516e-9].

Five of six measures grow. Coverage changes have reduced several errors versus
the old sequence, but this fixed-coverage test still does NOT demonstrate
convergence. Do not promote degree26 because it happens to have the lowest
maximum in this set. The worsening is numerical evidence, not new physics.

## Verification and Preserved Failures

Expanded26/30 rows and targets match the previous261 added rows exactly. All
expansion hashes and12 fresh expansion spot checks pass. The new degree26 fit
matches the earlier axis-added HP reference on shared scientific fields.

Fit replays: degree26 passes, degrees22 and30 FAIL unchanged tolerance. First
failing interior maxima are3.251014700465194e-8 ->3.234380786047812e-8 and
1.7462299587349724e-7 ->1.7440560330927634e-7. All recomputed reports remain
alongside originals; aggregate replay exits1. No tolerances changed or outcomes
discarded. Passing diagnostic replays do not clear these failures.

All three exterior numerical replays, both horizon numerical replays and the
field diagnostic replay pass.90/110digit horizon variants agree exactly in
saved50digit rr/metric/source strings. Higher precision evaluates the saved
binary64 coefficients and does not increase the solve precision.

## Next Bounded Diagnosis

Stop increasing resolution or tuning coverage for now. Audit the still-double
original training equations, selecting high-residual rows from the degree30
training set (not holdouts) plus prespecified boundary/interior controls. Compare
their source, local-operator action and spectral evaluation at high precision.
This will test whether old-row assembly error contributes to the apparent floor
before undertaking a full HP rebuild or changing the solution representation.
Old-row noise, conditioning and truncation remain hypotheses, not diagnosed
causes. No qualified metric, ringdown prediction or new physics established.
