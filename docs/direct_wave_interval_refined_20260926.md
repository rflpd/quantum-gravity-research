# Refined exterior interval passes

## What changed

The preceding batch made progress by separating cross-implementation agreement
from failed source quadrature, and identifying a better local grid. This batch
executes fresh independent sampling on that grid. Original failed reports and
their scripts remain unchanged. The broad goal is active and incomplete.

Interval r=[1.8,3.5], a=.7,M=1,s=-2,l=m=2,omega=+/- .5. Use the pilot's exact
35-panel grid, including the t=60 ramp endpoint at r=3.478360452844737, with
Gauss32 and Gauss64. Both grid weights integrate a constant over length1.7;
3,360 nodes total, with strictly positive weights and checked order counts.
No physical parameter, normalization, window or 1e-6 acceptance gate changed.

Versioned scripts `direct_wave_interval_refined_prepare.py`,
`direct_wave_interval_refined_radial_run.py`, `direct_wave_interval_refined_local.py`
and `direct_wave_interval_refined_compare.py` retain the previous equations.
The preparation loads and verifies exact pilot nodes rather than recomputing
nominally identical coordinates. The comparison additionally records package
versions and asserts grid counts and weight sums. The executed Julia sampling
script is unchanged from the original interval batch.

## Fresh independent data

Pinned KerrGeoPy coordinates were evaluated anew at all nodes. Maximum errors
versus local QuadratureTrack: time1.89601e-10M, phi2.83720e-11rad,
radius3.77476e-14M, theta0. Existing fixed trajectory gates pass; no warnings.

Two single-thread Julia jobs ran concurrently with600s limits. Both completed
and saved3,360 radial values/derivatives each. Solves took227.054s and261.853s
before sample evaluation. Same pinned GSN source, manifest, explicitVern9,
linear method, asymptotic order12, boundaries[-40,400], tolerance1e-12.
No interpolation of previously saved coarse samples was substituted.

The independently assembled source uses direct unreduced coefficients,
KerrGeoPy phases/times, the direct radial Jacobian and explicit polynomial
window. It shares GR equations and angular inputs with the local reduced
source. This is not an unrelated end-to-end external waveform implementation.

## Results

Both frequencies pass every unchanged1e-6 criterion.

| omega | Fine integral relative difference | Independent quadrature change | Max pointwise difference |
| --- | --- | --- | --- |
| +.5 | 6.03456e-11 | 1.52634e-13 | 3.95304e-11 |
| -.5 | 5.14685e-11 | 1.99711e-12 | 1.51083e-10 |

Local quadrature changes are5.86155e-14 and6.31370e-13. Wronskian differences
<=1.79839e-12; Jacobian differences<=2.97673e-12; window absolute difference
<=5.91860e-13. Two trajectory quadrature regression tests pass.

Artifacts are the `data/derived/direct-wave-interval-refined-*-v1` folders
for input, radial, local and comparison. All jobs terminal. This closes this
specific resolved-interval control. Do not keep refining an already passing
interval without a newly identified requirement.

## Domain audit: why the rest cannot be skipped

Separately inspected existing omega=-.5 full-source arrays with the same
rebuilt constants, using the128/256-panel input-precision runs. The absolute
sampled norm is7.67789060624 versus final coefficient magnitude1.3829998e-6:
cancellation ratio about5.55million. This is a numerical conditioning measure,
not a physical enhancement or a discovery.

At256panels, sampled absolute norms of excluded regions include:

- Startup r>3.5:0.659129.
- Horizon gap<1e-5:1.07676e-6, about78% of the final coefficient magnitude.
- Gap<1e-7:8.23468e-9, about0.595%.
- Gap<1e-9:3.67101e-11, about0.00265%.

Masks cut through existing quadrature panels. These are local planning
diagnostics, NOT precise new interval integrals, rigorous omission bounds or
independent validation of a tail. No excluded region was certified negligible.
Result: `data/derived/direct-wave-interval-domain-audit-v2/report.json`.

The first audit failed its strict replay assertion under NumPy2.5.3: stored
sums differed by3.03e-17 and8.12e-17. Running the same replay in the original
NumPy2.2.6 environment reproduces both exactly. The original1e-18 assertion
was not loosened. Failure record remains in `direct-wave-interval-domain-audit-v1`;
the successful versioned script records its NumPy version. These tiny replay
differences do not undermine the much looser interval gate but reinforce the
need to retain numerical environments for strongly cancelling integrals.

## Next bounded action

Validate the excluded startup segment from the turning point to r=3.5 using
an endpoint-regular parameter (local y versus independent Mino time), not a
singular dr measure at the turning point. Keep the same zero time/phase origins
and window; test radial-potential and root-rounding behavior explicitly.
Then extend the near-horizon segment, budgeting absolute errors relative to
the complete cancelling coefficient. Do not declare the gap<1e-5 region
negligible based only on small local values. A pass at two frequencies still
does not validate the whole spectrum or establish new physics.

Closed heavy-field and frequency-resolution tests remain closed. No new
physical anomaly, quantum-gravity parameter constraint or discovery is claimed.

## Reproduction

```sh
.venv/bin/python scripts/direct_wave_interval_refined_prepare.py
.venv/bin/python scripts/direct_wave_interval_refined_radial_run.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_interval_refined_local.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_interval_refined_compare.py
.tools/pybhpt/bin/python scripts/direct_wave_interval_domain_audit_legacy_env.py
```

Scripts refuse existing output folders. Fresh repeats require versioned paths.
Reports hash inputs, executed scripts and parent receipts; the independent
source and runtime checks retain pinned source revisions and the Julia manifest.
