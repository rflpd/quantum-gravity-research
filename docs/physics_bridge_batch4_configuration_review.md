# Batch 4 Configuration And Measurement Review

2026-09-15. Approved continuation; software verification and development
measurement, not a discovery or an additional alternative-theory family.
The [final bounded-batch report](physics_bridge_v2_batch4_20260915.md) records
all 12 longer fits and the primary Kerr robustness audit. The notes below
retain configuration decisions and pilot chronology; there are no active jobs.

## Archive Review

`scripts/extract_gw250114_multimode_configs.py` verified the existing archive
SHA256 and extracted exactly six regular INI members, 6,304 bytes total.
`data/index/gw250114_multimode_configs_v1.json` records exact paths and hashes.
All six have identical data, target, conditioning and ACF settings. These point
to private original frame/high-frequency calibration paths; common strings do
not establish that every family result contains bit-identical input arrays.

- `220`: mass uniform 18.4089747-118.4089747 solar masses, spin 0-0.99.
- `220+221`: same mass/spin bounds, two independently scaled shared-detector
  quadrature sets; frequencies/decays both follow the same Kerr mass/spin.
- `220+221` deviations: configured second-mode df +/-0.8 and dg +/-0.5.
  Installed model uses multiplicative `exp(df)` and `exp(dg)`, not `1+df`.
  Reviewed but not selected for this comparison.
- `220+221+222`: amplitude-scale maximum 5e-19, five times the other families.
  Reviewed only, no fit.
- `220+440`: narrower mass interval 38.4089747-88.4089747. Reviewed only, no fit.
- `agnostic`: two free damped oscillations, each frequency uniform 140-280 Hz;
  jointly uniform ordered damping rates `0 < g[0] < g[1] < 1500 /s`.
  `g` is inverse decay time, not a frequency in Hz. The mass/spin entries do
  not cause mass/spin sampling for this integer-mode model.

Selected branches retain amplitude-scale Uniform(0,1e-19) independently per
mode and four shared polarization quadratures per mode with unit Gaussian
priors. In scaled-strain units the scale bound is 100. It is a hyperparameter,
not the realized amplitude, and its positive support is not a detection test.

## Input And Prior Controls

The numerical convention is frozen in `config/gw250114_multimode_v1.json`.
Primary time is 10M; sensitivity starts are 8M and 12M. The fixed release
reference mass is 68.4089747 solar masses, with peak GPS
1420878141.235932112 and `T_MSUN = 4.92549094764126745136e-6 s`.
Binary-float target values matching the release are respectively:

| Start | Target GPS |
| --- | --- |
| 8M | 1420878141.2386277 |
| 10M | 1420878141.2393017 |
| 12M | 1420878141.2399755 |

`prepare_gw250114_multimode_inputs.py` reuses the known 10M input and reads
only constant/observed-data groups from the two declared 8M/12M single-mode
archive results. It does not inspect their posterior/sample-statistics groups.
The local NPZ products and original member hashes are in
`data/index/gw250114_multimode_inputs_v1.json`. Both selected model families
will use these same arrays. This is a controlled comparison, not a claim of
exact reproduction of each published multimode posterior.

Initial input preparation failed because raw configuration strings differed
(`4` versus `4.`, and more decimal digits/default target fields). That failure
is preserved in `multimode_inputs_v1/failed_attempt.json` under the derived
reference directory. The corrected parser compares literal values and explicit
known defaults; target floats still must agree exactly. No scientific
tolerance was relaxed, and no input was numerically altered to force agreement.

`gw_multimode_likelihood.py` calls the original library's prior-only model to
retain sample sites and the ordered damping transformation Jacobian. The
library uses an ImproperUniform latent density plus that Jacobian; the
resulting bounded physical prior is normalizable, but its omitted normalization
constant must be restored before any evidence calculation. No Bayes factors
are computed here. Prior-shape comparisons use normalized sorted uniform draws,
not two independent uniform damping marginals.

The new likelihood integrates the SAME quadratures across both detectors.
Tests compare the original library, a fully assembled independent Gaussian
covariance and direct sine/cosine design, gradients, joint prior/likelihood,
ordered Jacobian and a vanishing-second-signal/single-mode regression.
The 37-point real-data preflight includes a high-amplitude prior-region point
and a zero-second-signal limit. All fixed thresholds remain unchanged.

## Planned Interpretation

Separate four-chain seeds retain 512 warmup and 1,024 draws per chain for
the longer comparison, subject to pilot cost and verification. Each seed must
pass Rhat <= 1.01, bulk/tail ESS >= 400 and zero divergences. All declared
starts remain in the report, including failed or unrun cases.

Compare joint frequency/decay uncertainty and correlation, actual prior versus
posterior intervals and boundary occupancy. A narrow interval caused by the
140-280 Hz restriction is not an independent unconstrained measurement. Mode
labels in the agnostic branch mean slower/faster decay, not proven `220/221`
identities. Broader prior, detector/noise and processing checks remain necessary
before using these results to test a gravity correction. There is no new
decision threshold, detection, GR violation or quantum-gravity result.

Start-time comparison also changes the amplitude reference epoch. Keeping the
same Uniform scale bound at every start matches the release-style convention,
but is not the same physical amplitude prior at a common epoch. From the
implemented `exp(-g*t)` waveform, shifting the start by `dt` maps a fixed
component's scale to `a_scale * exp(-g*dt)`. Therefore 8M/10M/12M differences
combine data-window sensitivity with this prior-reference choice; they are
not independent observations or a pure time-cut experiment. A common-epoch
prior would require a separately declared comparison, not a silent change to
the frozen inputs or priors.

The expanded provenance audit adds a second start-comparison caveat: the
released 8M H1/L1 and 12M L1 grids are displaced by one native 16 kHz sample
(61.03515625 microseconds) relative to the nearest 10M 4 kHz grid. They have
no exactly coincident sample epochs. Only 12M H1 has 2,455 common epochs, whose
strain values are bit-identical. All ACF arrays are identical. This agrees
with `Data.condition` rolling both raw time/data by the nearest-target index
modulo the downsampling factor before decimation. It is a target-dependent
processing choice, not evidence of a physical delay or automatically a bug.
No interpolation or grid relabeling was used to force agreement. A fixed-grid
control is needed to separate this choice from pure start-time sensitivity.

The first strict provenance audit returned REVIEW_REQUIRED, retained under
`multimode_provenance_20260915T051547523716Z`. Its empty-overlap comparison
was vacuously true for strain equality, but its combined gate correctly failed
because no overlapping samples existed. The reviewed version reports equality
as unavailable in those cases. It also confirms the full `make_model`,
`chi_factors` and QNM coefficient-function ASTs match the pinned release.
The only design-function changes are two explicitly matched logging warnings
in unused aligned/single-polarization branches; its calculation AST matches.
This does not upgrade the whole dependency environment to exact replication.

## An Exact Identifiability Limit

The marginalized model gives a useful algebraic limit independent of the
astronomical data. If two oscillations have identical frequency and decay,
their independently Gaussian quadratures produce the same marginal covariance
as one oscillation with `a_effective = sqrt(a_scale_0^2 + a_scale_1^2)`.
Their individual scales cannot then be determined from this likelihood.
The strict ordered prior excludes exact equality, but not arbitrarily close
approaches. A second vanishing scale also removes its frequency/decay from the
likelihood. These are structural degeneracies, not new physical equations.
The added regression test checks the coincident-mode limit directly, alongside
the existing zero-second-scale control. It does not establish that the real
posterior occupies those limits; that requires its own sampling diagnostics.

## Current Literature Cross-Check

Checked 2026-09-15: the [LVK spectroscopy paper](https://arxiv.org/abs/2509.08099)
reports evidence for at least two modes and agreement with GR under its
analyses. Our narrower conditional pipeline and a failed sampler do not
refute that published result or independently reproduce its significance.

[Suzuki et al., revision 2 dated 2026-08-28](https://arxiv.org/html/2605.03576v2)
address mode correlations using orthonormalized basis functions. Crucially,
their uniform orthonormal-amplitude prior induces a nonuniform physical-mode
amplitude prior; their identification also depends on mode ordering and a KDE
boundary procedure. Thus this is relevant methodology, not an interchangeable
computational basis with automatically transferable significance. An exact
basis change for our model must transform its prior covariance too. The
arXiv abstract page and rendered HTML show different comparison percentages;
none is adopted here. No code or additional dataset was acquired from that
work. A future comparison needs an explicit prior/decision-rule mapping and
its injection controls, not a silent replacement of this batch's model.

## Pilot Cost Decision

The 10M agnostic pilot completed with preflight 18.08 s, warmup including
compilation 112.65 s and sampling 72.80 s for 128 draws per chain. Its Rhat
1.0275 and minimum bulk ESS 197.8 fail the science sampling gate; zero
divergences and no tree-limit hits are not substitutes for that gate.
Conservatively scaling all warmup time by four and sampling by eight forecasts
about 1,051 s for the declared 512/1,024 longer configuration, inside the
existing 1,800 s limit. Two agnostic seeds are therefore launched on disjoint
four-core allocations. This is a throughput decision, not acceptance of pilot
posteriors. The first Kerr pilot was still running at this decision point.

The Kerr pilot subsequently completed: preflight 20.73 s, warmup 231.68 s,
sampling 70.12 s. Rhat 1.0228 and minimum tail ESS 158.4 fail the short-run
science gate, with zero divergences and no tree-limit hits. The same conservative
scaling forecasts 1,509 s, inside the unchanged 1,800 s limit. Longer Kerr runs
are therefore scheduled too. At most four four-chain jobs occupy CPUs 0-15;
the identical-shaped 8M/12M controls use the same bounded settings and their own
likelihood checks. All queue entries are retained regardless of outcome.
