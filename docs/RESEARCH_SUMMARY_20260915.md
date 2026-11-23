# Research Summary Through 2026-09-15

Consolidated from the local execution records, including the completed matched
sampler benchmark. This is a retrospective summary, not a new experiment or
fresh literature review. Later dated checks supersede earlier preliminary claims.
Workspace: `/home/rfl/jwst`; local only, no project Git repository or publication.

## Bottom Line

We built a working astronomy/gravity research pipeline, selected useful
astrophysical follow-up targets, reproduced aspects of a known black-hole
ringdown, and identified several measurement-processing artifacts. We have NOT
discovered a new black hole, demonstrated a violation of general relativity,
detected quantum gravity, solved the Hubble tension, or constructed a final
theory. The wider ten-step programmes remain incomplete.

The original aim was to use JWST observations and AI-assisted analysis to find
black-hole activity and possible oscillations. Work broadened to Mercury radio
tracking and gravitational waves because those provide more explicit gravity
observables. A verified classical-gravity anomaly would still not automatically
identify quantum gravity or string theory.

## 1. Data And Search Infrastructure

- Queried MAST/STScI, downloaded selected JWST NIRCam images, NIRSpec spectra
  and IFU cubes, and joined GLASS/JADES/WIDE products to catalog context.
- Built candidate lists, source-coordinate checks, line scans, image cutouts,
  redshift/photometry joins, follow-up product manifests and recovery recipes.
- The early Abell 2744 sample contained 35 spectra for 34 selected targets.
  A later expansion acquired 400 WIDE and 400 JADES spectral products. These
  are batch/product counts, not an audited total of unique sources across all
  overlapping downloads.
- Acquired 104 Chandra observations for the UHZ1 field (208 event/count-image
  products, about 245 MB; roughly 2.20 Ms summed local event-file exposure).
- Acquired real MESSENGER DSN tracking, calibration and SPICE support, and
  GW250114 strain from both LIGO detectors plus published reference products.
- Built download/checksum manifests, FITS/quality checks and a retention ledger
  recording what was examined and how to retrieve raw files again. A reclaim
  recommendation is not an automatic deletion or proof a file is worthless.

Sources: [JWST findings](current_findings.md), [oxygen scout](wide_jades_oxygen_scout.md),
[retention policy](retention_plan.md), [GW acquisition](black_hole_equation_evidence.md),
[Mercury reference work](mercury_reference_model_results.md).

## 2. JWST And X-Ray Results

**MSA 10025, catalog redshift 7.882:** the strongest original-field follow-up
target in our local screening, not a newly confirmed black hole. Strong
[O III] and weak [O II] survive more demanding checks: local 2D [O III]5007
contrast SNR about 8.24; the qualitative high oxygen ratio survives 48 of 52
window/threshold settings. The exact ratio is not a precise calibrated result.
A broad H-beta component was not required by the exploratory fit, and the
two-epoch photometry did not establish variability. Dense gas, strong stellar
ionization and obscured accretion remain competing explanations. Template
weights are heuristic rankings, not calibrated probabilities or exclusions.

**Abell2744-QSO1a, redshift about 7.04:** a previously published black-hole
anchor. We located catalog/observation counterparts and generated 17 quick-look
IFU line-map combinations plus approximate velocity-centroid maps. These are
not an independent dynamical mass determination or exact published reduction.

**UHZ1, redshift about 10.07:** a previously published multi-observatory
black-hole-candidate anchor. The local JWST source is detected, but the simple
Chandra stack gives only a weak excess, about 1.9 in its quick-look SNR metric.
Offset/background controls did not establish a robust independent X-ray
detection. Exposure/PSF corrections, registration and proper background/count
statistics are still needed; this does not refute the published analysis.

**Other targets and falsifications:** MSA 110003 is a strong-line comparison
source; its possible F356W fade is aperture-sensitive and not established.
MSA 100004's proposed oxygen-line evidence failed the local 2D checks and was
demoted to a control. MSA 301 supplies a lower-redshift line-fitting control.
JADES 1175619's apparent X-ray counterpart was downgraded after imaging placed
the X-ray position toward a brighter neighbour. JADES 1074111 is a useful
high-redshift comparison, not an established accretion detection. JADES 00000772
has a close X-ray-catalog association requiring origin/uncertainty verification.

**Population expansion:** the later oxygen scout selected 73 high-redshift
peak-pair candidates, including 33 strong-[O III]/weak-[O II] candidates.
Several JADES redshifts agree with catalog values. These are triage selections,
not 73 new objects or black holes; aliases and selection effects remain.

Sources: [MSA 10025 stress test](msa10025_oii_o32_stress_test.md),
[2D contrast checks](msa10025_diagnostic_2d_line_contrast.md),
[QSO1A maps](first_find_abell2744_qso1.md), [target overview](showcase.md),
[JADES X-ray lead](jades_00000772_xray_line_lead.md).

## 3. Oscillations And AI Methods

Photutils aperture/background photometry and centroid checks compared two
JWST epochs separated by about 46.86 observed days. We tested aperture and
background sensitivity rather than accepting the first apparent change.
No robust temporal oscillation was established. Spectral peaks describe light
at different wavelengths; they are not a time series or evidence of a cycle.

We implemented transparent candidate scores, competing-explanation templates,
feature tables, PCA and an exploratory phase/cycle proxy. These organize
follow-up and expose ambiguities. They are not a validated black-hole discovery
classifier, a learned new physical law or a measured dynamical cycle. No
production AI model with demonstrated held-out discovery performance exists.

Sources: [variability record](current_findings.md), [equation workbench](equation_workbench.md).

## 4. Mercury And Real Tracking

The preliminary equation sandbox reproduced the familiar GR perihelion scale
of approximately 43 arcseconds/century. Guessed corrections were compared
against GR predictions for other planets. This was a known-answer control,
NOT new planetary evidence favouring a newly discovered equation.

We then decoded real MESSENGER two-way Doppler data and evaluated a reference
observation model for two 2015 arcs. Atmospheric corrections reduced January
RMS from 43.19 to 7.02 mHz on the same compressed observations. We independently
decoded an enormous February outlier and traced strong supporting evidence to
a TNF time/phase discontinuity. Its extreme value is not a gravity anomaly.

A version-pinned native time-conversion adapter removed two roughly 1.8 Hz
calibration-boundary artifacts using the original coefficients. Four remaining
tiny changes were traced to floating-point rounding; full-arc reruns matched
their saved results bit-for-bit. Attitude/spacecraft-clock checks also exposed
the distinction between Earth reception and spacecraft event times.

The full orbit fit remains unfinished: antenna phase centres relative to the
trajectory's centre of mass, geometry, forces and nuisance parameters still
need treatment. A fitted reference ephemeris is not independent evidence for
new gravity. Mercury's historical discrepancy is already explained by GR;
our work has not found a new unexplained Mercury lag.

Sources: [reference model](mercury_reference_model_results.md),
[tracking artifacts](mercury_tracking_artifact_audit.md),
[precise time/attitude](mercury_precise_time_and_attitude.md),
[rounding audit](physics_bridge_execution_20260914.md).

## 5. Black-Hole Gravitational Waves

GW250114 is a previously published event. We acquired H1/L1 strain, native-rate
files, release configurations and reference covariance/posterior products.
Quality flags, missing data, timing, units, public-file hashes and dependencies
were checked. This signal is gravitational strain, not visible-light flickering.

Two initial real-data development fits passed sampling checks and recovered
approximately 246 Hz ringing with about 4.6 ms decay under the stated single-mode
model. Later work reproduced the released likelihood on supplied processed
inputs, independently checked Gaussian marginalization and accelerated it.
An odd-length inverse-FFT convention explained the dominant native/reference
mismatch, reducing it about 2,900-fold. Exact raw-to-reference recovery and full
calibration/systematics validation remain open.

A 12-run two-mode comparison covered two model families, three start times and
two seeds. All six Kerr-linked runs passed sampling; only one of six free-mode
runs did. No free-mode configuration has an accepted seed pair. The Kerr model
ties the oscillations through mass and spin, so its success is not an independent
test of that same Kerr assumption. Sampling failure does not prove mode absence.

We evaluated 303,104 likelihoods for a conditional robustness audit. Some
processing/noise perturbations had adequate reweighting overlap; detector-removal
cases did not and need fresh fits. Separate 2,048-trial synthetic forecasts on
32 processes illustrated how mass/spin can absorb a one-mode frequency change.
Those forecasts used assumed measurement errors, not measured discovery power.

A prior-preserving damping reparameterization passed mathematical/software
checks. Its first pilot failed convergence and forecast excessive longer-run
cost, so both proposed longer runs were not launched. The latest matched layout
experiment completed both short pilots in 248/276 seconds. Both still fail
Rhat/ESS checks. Their new longer-run forecasts are about 13-14 minutes, not
measured long fits or evidence that longer runs will converge. No reliable
scientific-throughput winner was demonstrated by this one paired seed.

Sources: [initial fits](physics_bridge_execution_20260914.md),
[FFT/optimization](physics_bridge_v2_batch2_20260914.md),
[two-mode results](physics_bridge_v2_batch4_20260915.md),
[latest benchmark](physics_bridge_v3_layout_benchmark_20260915.md).

## 6. Theory, Cosmology And Laboratory Connections

We reviewed effective field theory, scale-dependent corrections, semiclassical
gravity, string-inspired scalars, cosmological tensions and relevant laboratory
constraints. No claim follows from simply blending GR with quantum mechanics.
The two shortlisted families are a parity-even cubic-curvature EFT and one
specified massless-dilaton matter model. Their relation to each other is not
established, and neither has been fitted to observations by this project.

The dilaton parameter map is implemented and tested, including its GR limit,
composition terms and quadratic sensitivity. A dimensional reach calculation
warned against expecting ordinary Planck-suppressed corrections in the chosen
stellar-mass ringdown. That calculation is not a universal quantum-gravity bound.

We pinned and audited 384 published 220/221 mode/polarization table entries.
Polynomial evaluation is verified, but high-spin grid/fit disagreements and
spin-expansion indicators prevent treating the full tabulated span as precise
ground truth. A complete theory-error/waveform map remains outstanding.

Exact two-qubit controls showed how inconsistent approximation can create
spurious apparent entanglement, and distinguished a direct quantum interaction
from a classical mixture. These are mathematical examples, not gravitational
experiments or a resolution of the quantum-mediator literature debate.

The Hubble-tension work is a source/measurement ledger and acquisition plan,
with explicitly labelled placeholders, not a new CMB/BAO/supernova likelihood
analysis. CERN/fusion/plasma connections were reviewed; no collider or fusion
dataset was fitted. String-inspired terminology and heuristic latent features
are not evidence for strings, extra dimensions or a final theory.

Sources: [theory review](physics_bridge_v3_theory_review.md),
[coefficient audit](physics_bridge_v3_table_audit_20260915.md),
[reach limits](physics_claims_and_reach.md), [string-model scope](string_theory_test_lane.md),
[laboratory connections](physics_bridges_and_laboratory_constraints.md),
[Hubble plan](hubble_data_fetch_plan.md).

## 7. Verification And Next Work

The latest computational batch passed 73 main-environment and 22 ringdown tests
(95 total); six native-adapter tests had passed earlier and were not rerun in
that sampler-only batch. These are software checks, not scientific discoveries
or exhaustive validation of every older astronomy script. This summary-only
turn does not rerun analyses or tests.

Parallel workloads have used all 32 logical CPUs where appropriate. Benchmarks
show that maximum thread count does not automatically give better converged
inference. Resource rules retain a 100 GiB free-disk reserve, bounded downloads,
fixed seeds/limits, failed attempts and no automatic raw deletion. Latest recorded
free space was about 136 GiB. No background numerical search is running after
the completed benchmark. Local checkpoints are not an off-machine backup.

Next decisive tasks are: obtain two reliable independent-seed free-mode fits;
complete detector/start/calibration and end-to-end injection tests; finish the
Mercury orbit baseline; compare JWST targets against calibrated population and
multi-epoch controls; and connect one specified theory to genuinely distinguishing
predictions. Held-out selection rules are recorded, but no claimed independent
discovery validation or quantum-gravity detection has been completed.

The most defensible progress is stronger measurement methods, a better-screened
candidate population and a clearer account of what the available data can test.
We are not yet close to an empirically established theory of everything.
