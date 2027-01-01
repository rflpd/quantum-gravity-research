# Project Einstein

**1 January 2027** · [Can two spaces with identical length lists have different string masses?](docs/experiments/rflpd/level-matching.md)
Read the [three-page note](docs/einstein_level_2909_20270101.pdf) or try to disprove the example.

**Can one list of quantum states explain what we see at every temperature and rotation?**

[Current research status](docs/RESEARCH_STATE.md) · [Choose a challenge](docs/JOIN.md) · [Read the research plan](docs/project_einstein.md) · [Challenge a result](https://github.com/rflpd/quantum-gravity-research/issues/new/choose) · [Review open work](https://github.com/rflpd/quantum-gravity-research/pulls)

Our long-term question is how gravity and quantum mechanics fit together.
We start with a mathematical model simple enough to test precisely.
Temperature tells us how many states occur at each energy. Turning on
rotation also tests how those states carry angular momentum. A list that
passes the first test can fail the second.

## On the blackboard

| Question | Where the evidence stands |
| --- | --- |
| Can we reproduce a published benchmark? | [Replication and limits](docs/modular_bootstrap_replication_20261223.md) |
| Which spins must appear at low energies? | [A conditional bound](docs/einstein_spinning_20261226.md) |
| Can the temperature example survive rotation? | [Candidate proof and proposed obstruction](https://github.com/rflpd/quantum-gravity-research/pull/1) |
| Can a fit pass thousands of checks and still fail? | [6,400 samples and a failed prediction](docs/experiments/rflpd/integer-rectangle.md) |
| Can matching spin probabilities hide an energy mismatch? | [A bound on the weight that must move](docs/experiments/rflpd/thermal-transport.md) |
| Does any spectrum satisfy every constraint? | **Open** |

For specialists, the first target is a modular invariant torus spectrum
with cL = cR = 64, Virasoro symmetry, a single vacuum, integer spin,
positive integer multiplicities, Δ ≥ 8 and Δ − |J| ≥ 21/4 for all
nonvacuum primaries. Even success would leave operator products, a
gravity dual and experimental tests to establish.

## Join the work

[Live work queue](docs/WORK_QUEUE.md) · [Start an investigation](https://github.com/rflpd/quantum-gravity-research/issues/new?template=investigation.md) · [Find a review](https://github.com/rflpd/quantum-gravity-research/pulls?q=is%3Aopen+is%3Apr+draft%3Afalse)

Pick a question you care about and bring your preferred agent. You set
your own limits. A different derivation, a failed prediction or a careful
reproduction can each change the next experiment.

| If you have… | Try this |
| --- | --- |
| Five minutes | [Flag a hidden assumption](https://github.com/rflpd/quantum-gravity-research/issues/new?template=challenge.md) in plain language. |
| A counterexample | [Show the smallest case that breaks a claim](https://github.com/rflpd/quantum-gravity-research/issues/new?template=counterexample.md). |
| A laptop or a coding agent | [Choose one of 12 problems](docs/JOIN.md) or bring a new one. |
| An independent derivation | [Submit a review](CONTRIBUTING.md) and tell us what would change your mind. |

Anyone can read, fork and propose changes. Merges normally need two
eligible human approvals. The [review policy](CONTRIBUTING.md#review-and-merge-policy)
explains the owner exception. New contributors are welcome at every level.

**Many teams testing the same claim?** [Collect their evidence in one
thread](docs/EVIDENCE.md). One reproducible counterexample matters
even when thousands of runs agree.

## Research archive

Start with [Research State](docs/RESEARCH_STATE.md) and
[Agent Handoff](AGENT_HANDOFF.md). These contain dated progress, failures,
limitations, sources and continuation instructions. Historical projects range
from JWST observations to orbital tests and theoretical AdS3 calculations.

This public repository preserves research notes, scripts, tests and configs.
Large datasets, downloaded papers, virtual environments and machine state stay
local. Historical scripts may require excluded inputs and additional dependencies;
this snapshot does not make every past analysis runnable from a clean clone.
Existing provenance records and source URLs describe those inputs where recorded.

The original small diagnostic can be run independently with Python 3 and
`mpmath==1.2.1`:

```sh
python -m pip install mpmath==1.2.1
python scripts/modular_bootstrap_input_checks.py
```

It compares derivative implementations at two precisions and samples supporting
inequalities. It is not interval certification or a replication of the central
theorem. Its output is retained in
`data/derived/modular-bootstrap/input-checks.json`.

The repository is maintained at `rflpd/quantum-gravity-research` on GitHub.
Account quota scripts require the local Codex environment. Research on the shared account
stops at 10% weekly allowance remaining, as documented in AGENTS.md.

<details>
<summary>Historical project log · JWST and earlier investigations</summary>


The entries below are retained from the original JWST project; their “Latest”
labels refer to their historical dates, not the current checkpoint above.

**Current status and restart instructions: [Research State](docs/RESEARCH_STATE.md).**
**Latest: [quantum-WEP calibration requirement identified](docs/quantum_wep_identifiability_20260925.md).**
Constant signal and common instrumental offset require independent separation.
**Latest: [research route review and quantum-WEP access lead](docs/research_route_review_20260925.md).**
No production route qualified; new archive download attempt returned403.
**Latest: [shared-trajectory attempt closed after invariant failure](docs/pulsar_sep_shared_rotation_results_20260925.md).**
Baseline reproduced; rotated inference withheld. No automatic numerical tuning.
**Latest: [shared-trajectory control protocol frozen](docs/pulsar_sep_shared_rotation_audit_20260925.md).**
Timing-path audit complete; control not yet executed.
**Latest: [ownership-safe rotational covariance checks passed](docs/pulsar_sep_covariance_results_20260925.md).**
Expected local symmetry verified; full timing qualification remains open.
**Latest: [covariance diagnostics rejected after instrumentation errors](docs/pulsar_sep_covariance_attempts_20260925.md).**
No scientific result inferred from the failed attempts; original data preserved.
**Latest: [held-out orbital rotation check failed](docs/pulsar_sep_oman_rotation_results_20260925.md).**
Failure preserved; no threshold relaxation or new physics claim.
**Latest: [20 paired noise integration checks passed](docs/pulsar_sep_noise_integration_results_20260925.md).**
Next isolate orbital rotation curvature; no new physical constraint.
**Latest: [six analytic noise derivatives checked](docs/pulsar_sep_noise_derivative_results_20260925.md).**
Local mathematical checks pass; full-model qualification remains incomplete.
**Latest: [high-precision replay localizes numerical noise](docs/pulsar_sep_noise_replay_results_20260925.md).**
Original derivative qualification remains failed; no gravity constraint.
**Latest: [five exact noise captures verified](docs/pulsar_sep_noise_capture_results_20260925.md).**
Pre-noise states unchanged; stable high-precision phase replay is next.
**Latest: [analytic noise phase control](docs/pulsar_sep_noise_phase_results_20260925.md).**
Sinusoid curvature alone does not reproduce one failed timing diagnostic.
**Latest: [nuisance batch audited; two columns unqualified](docs/pulsar_sep_nuisance_results_20260925.md).**
109 cases completed with 32 workers; no full projection or gravity constraint.
**Current: [nuisance-degeneracy protocol frozen](docs/pulsar_sep_nuisance_protocol_20260925.md).**
27native directions identified; execution and projected-response results pending.
**Current: [fixed-pulse response diagnostic completed](docs/pulsar_sep_fixed_response_results_20260925.md).**
Raw SEPresponse measured; nuisance degeneracies prevent constraint claims.
**Current: [SEP response phase guard triggered](docs/pulsar_sep_response_phase_results_20260925.md).**
Perturbed reconstructions change pulse numbering; fixed-turn control required.
**Current: [parameter export/reload leaves residuals unchanged](docs/pulsar_sep_roundtrip_results_20260925.md).**
Local serialization hypothesis closed; unresolved mismatch is not new physics.
**Current: [released parameter/residual provenance audited](docs/pulsar_sep_release_state_results_20260925.md).**
Pairing declared, exact runtime-state identity unverified; no authorerror claim.
**Current: [documented compiler contrast gives identical residuals](docs/pulsar_sep_gcc94_results_20260925.md).**
GCC9.4 vs13 with Boost1.55 does not explain mismatch; release-state audit next.
**Current: [documented Boost1.55 reconstruction tested](docs/pulsar_sep_boost155_results_20260925.md).**
Verified dependency/build; residual mismatch remains. No discovery or fitting.
**Current: [Boost compatibility difference measured](docs/pulsar_sep_dense_results_20260925.md).**
Old/new constructor semantics differ; restoring settings changes residuals
by1.06ns but does not resolve reproduction. Next documented1.55 dependency.
**Current: [long-span orbit comparison](docs/pulsar_sep_orbit_long_results_20260925.md).**
Two algorithms differ by up to0.62m in pulsar position across the full span.
This is numerical disagreement, not new physics; timing impact remains to test.
**Current: [short orbit-stepper comparison](docs/pulsar_sep_orbit_results_20260925.md).**
Two algorithms agree within4.622micrometres over one day; baseline unchanged.
Long-baseline error remains unqualified, and no new physics is established.
**Current: [optimization control reproduces baseline bytes](docs/pulsar_sep_o1_results_20260925.md).**
This compiler-flag contrast does not explain the mismatch. Next is a scoped
orbit-integration reference, not further flag searches or physical fitting.
**Current: [partial Earth-orientation control leaves output unchanged](docs/pulsar_sep_eop_control_results_20260925.md).**
Known overlap revisions do not explain this mismatch. Next one bounded
toolchain-arithmetic control; no successful reproduction or discovery yet.
**Current: [Einstein-delay accumulation checked](docs/pulsar_sep_einstein_results_20260925.md).**
Fixed-spline references agree across458938nodes; upstream physical inputs
and later corrections remain unvalidated. Whole-model reproduction still fails.
**Current: [sampled geometric spline checks agree](docs/pulsar_sep_spline_results_20260925.md).**
Independent references agree at three actual grids. Whole-model reproduction
still fails; accumulated-delay integration remains to check.
**Current: [phase arithmetic independently replayed](docs/pulsar_sep_phase_results_20260925.md).**
Exact native replay; higher precision changes<=25ps, too little to explain
the19ns reproduction mismatch. Upstream numerical/calibration issues remain.
**Current: [precision feasibility assessed](docs/pulsar_sep_precision_results_20260924.md).**
Next isolate phase arithmetic with exact native inputs; no claim that more
precision alone explains the failed reproduction.
**Current: [bounded convergence ladder closed](docs/pulsar_sep_convergence_results_20260924.md).**
Numerical changes shrink but remain above budget; reproduction still fails.
Next precision/reference feasibility assessment, not indefinite refinement.
**Current: [controlled parser and numerical tests completed](docs/pulsar_sep_controls_results_20260924.md).**
Filename quirk has no residual effect here. Numerical sensitivity remains
above the strict error budget; bounded convergence tests come next.
**Current: [runtime clock/identity trace verified](docs/pulsar_sep_trace_results_20260924.md).**
Tracing leaves residuals unchanged; intended routes confirmed. Reproduction
still fails; parser behavior and numerical convergence are next controls.
**Current: [first timing-model evaluation fails strict reproduction gate](docs/pulsar_sep_baseline_results_20260924.md).**
12474residuals generated; chi2 drift-0.0934 exceeds0.02. Next diagnose the
calibration/numerical discrepancy, not claim improved physics or fit it away.
**Current: [serial timing libraries verified](docs/pulsar_sep_serial_results_20260924.md).**
Compiler/binary checks and linked precision probe pass;32tests pass.
Next minimal Nutimo evaluator and fixed-parameter baseline, not new fitting.
**Current: [Earth-orientation coverage resolved for reconstruction candidate](docs/pulsar_sep_eop_results_20260924.md).**
All12474records bracketed;30 tests pass. Serial build and model evaluation
remain. Candidate calibration differences retained; no discovery claimed.
**Current: [timing libraries built; runtime coverage gate remains](docs/pulsar_sep_build_results_20260924.md).**
Tempo2/SOFA compile locally. Earth-orientation input needs coverage for1976
selected records, and serial build correction remains before model execution.
**Current: [historical clock comparison and source verification complete](docs/pulsar_sep_source_results_20260924.md).**
Five clock links agree over the data interval;828 source blobs verified.
26 tests pass. Next isolated timing-model build; no new physics claimed.
Older status entries below are historical.
**Current: [connected clock candidate verified](docs/pulsar_sep_clock_results_20260924.md).**
Paired clock policy and endpoint checks pass; publication-date provenance
comparison remains before the runtime build. No gravity signal claimed.
**Current: [timing clock coverage needs resolution](docs/pulsar_sep_runtime_results_20260924.md).**
Historical source candidate located; its Nancay clock tail does not establish
measured coverage through the dataset. Resolve provenance before building.
**Current: [pulsar table reproduction passes](docs/pulsar_sep_residual_results_20260924.md).**
Nine published-value checks and17 focused tests pass. Full timing-model
reproduction and a justified new physical test remain open; no discovery.
**Current: [pulsar analysis release verified](docs/pulsar_sep_analysis_results_20260924.md).**
Actual fit settings and residual products are local. Next: independent table
replay before a timing-runtime build; no physics discovery claimed.
**Current: [pulsar source model inspected](docs/pulsar_sep_model_results_20260924.md).**
Eight tests pass; actual published run inputs are needed before baseline
execution. Source inspection is not a reproduced gravity test or discovery.
**Current: [pulsar timing dataset verified](docs/pulsar_sep_selection_results_20260924.md).**
12,474 active records and the exact instrumental cut verified; four tests
pass. Timing-model qualification comes next, before fitting or physics claims.
**Current decision: [physical scale gate](docs/allfield_physical_scale_results_20260924.md).**
The fixed benchmark describes a hypothetical0.273kg black hole, not a stellar
source. Keep its numerical checks; select a justified measurable target before
further production. Eight focused tests pass; no discovery. Older entries follow.
**Latest: [full order-32 refinement completed](docs/allfield_u_matrix_results_20260924.md).**
7,000 entries; matrix/block and240 direct-probe checks pass;58 tests pass.
Next: physical error-budget and distinguishability assessment. No discovery.
**Latest: [refinement evaluator and held-out probes pass](docs/allfield_u_qualification_results_20260924.md).**
240 exact evaluator matches and240 direct node checks;49 focused tests pass.
Next is the full7,000-entry order-32 refinement; no physics discovery claimed.
**Latest: [11,200-entry integration completed](docs/allfield_grouped_matrix_results_20260924.md).**
Matrix and block convergence diagnostics pass;42 focused tests pass.
Next is matrix-wide internal quadrature refinement, not a discovery claim.
**Latest: [long-vector reuse passes](docs/allfield_vector_range_results_20260924.md).**
Six fresh scalar comparisons match exactly;32 focused tests pass. Preparing
grouped production while preserving the original3,500-entry checkpoint.
**Latest: [matrix31.25 percent complete](docs/allfield_integrated_matrix_batch4_20260924.md).**
3,500 entries and60 node-probe checks; projection-reuse pilot passes24
comparisons. Full integral and physical prediction remain open.
**Latest: [matrix21.875 percent complete](docs/allfield_integrated_matrix_batch3_20260924.md).**
2,450 entries saved;14 complete nodes pass direct-probe checks. Action-unit
conversion checks pass too. Full integral and physical prediction remain open.
**Latest: [matrix12.5 percent complete](docs/allfield_integrated_matrix_batch2_20260924.md).**
1,400 entries saved; eight complete nodes pass direct-probe checks. Local
Wick-phase controls also pass. Full integral/physical prediction remain open.
**Latest: [full integrated matrix underway](docs/allfield_integrated_matrix_progress_20260924.md).**
350 of11,200 entries computed; actual checkpoint resume and first completed
node matrices verified. Full integral and physical prediction remain open.
**Latest: [three coupled integral cross-checks](docs/allfield_laguerre_results_20260924.md).**
Weight-matched quadrature and finite-tail diagnostics pass across three
probes. Full physical correction remains incomplete; no discovery.
**Latest: [coupled proper-time integration pilot](docs/allfield_propertime_pilot_results_20260924.md).**
One probe passes integration-refinement and weak-limit checks. Full physical
correction and observable remain unfinished; no discovery.
**Latest: [structural Hessian sparsity](docs/allfield_structural_sparsity_results_20260924.md).**
Derived symmetry and derivative-order rules reduce required entries from
561 to 175 per angular node; checks pass. Physical prediction remains open.
**Latest: [full angular curvature matrix](docs/allfield_angular_hessian_results_20260924.md).**
All1122 node entries computed; integrated directional checks pass. Proper-time
integration and physical black-hole prediction remain open; no discovery.
**Latest: [verified angular reduction](docs/allfield_angular_reduction_results_20260924.md).**
Symmetry reduces the intended angular integration to two distinct polar
evaluations; directional checks pass. Full physical prediction remains open.
**Latest: [full local coupled curvature Hessian](docs/allfield_coupled_hessian_results_20260924.md).**
561 entries computed and directional controls pass. Not yet integrated or
converted into a physical black-hole prediction; no discovery.
**Latest: [exact local gauge reduction](docs/allfield_gauge_quotient_results_20260924.md).**
33-coordinate calculation can reconstruct the full local Hessian; the actual
coupled curvature Hessian and physical observable are still uncomputed.
**Latest: [complete six-field gauge inputs](docs/allfield_sixfield_results_20260924.md).**
Euclidean representation and full electromagnetic gauge jets verified;
coupled projection, gravitational constraints and physical flux remain open.
**Latest: [spherical electric curvature pilot](docs/allfield_electric_pilot_results_20260924.md).**
Independent Hessian and weak-limit checks pass for one physical-mode slot.
Full coupled projection and physical flux remain uncomputed; no discovery.
**Latest: [physical-mode inventory](docs/allfield_mode_inventory_results_20260924.md).**
Canonical/kernel units checked; a specific rank-changing physical derivative
identified for the next bounded test. No new physics or scattering result.
**Latest: [independent integrated-action comparison](docs/allfield_integrated_action_results_20260924.md).**
968-task check passes;12 focused tests pass. No new physics or physical flux.
[Next physical assessment](docs/allfield_physical_extension_assessment_20260924.md)
identifies the off-shell exclusion and reusable spherical-mode code.
**Latest: [restricted interchange justification](docs/allfield_interchange_argument_20260924.md).**
Local analytical scope established; independent numerical/physical validation still open.
**Latest: [coupled-current integration](docs/allfield_integrated_current_results_20260924.md).**
Selected integrated current converges; independent integrated validation/physical flux remain.
**Latest: [integrated field-direction check](docs/allfield_integrated_field_results_20260924.md).**
Selected integrated response converges; complete coupled current remains open.
**Latest: [all-field bulk/current check](docs/allfield_divergence_results_20260924.md).**
Restricted curved Green identity passes; integrated current and physical prediction remain.
**Latest: [all-field mixed-current comparison](docs/allfield_mixed_results_20260924.md).**
Coupled current value passes action check; bulk divergence and physical flux remain open.
**Latest: [all-field EM boundary check](docs/allfield_em_potential_20260924.md).**
EM potential passes action comparison; coupled current and physical observable remain.
**Latest: [all-field metric boundary check](docs/allfield_metric_potential_20260924.md).**
Covariant metric potential matches scalar action; EM potential and full current remain.
**Latest: [field-direction derivative check](docs/allfield_matrix_response_20260924.md).**
Independent matrix-function control passes; complete integrated current remains open.
**Latest: [nested gradient integral](docs/allfield_nested_results_20260924.md).**
Selected P integration passes; complete coefficient derivatives/current remain unfinished.
**Latest: [proper-time integration controls](docs/allfield_propertime_results_20260924.md).**
Selected Q/Z integrations pass; nested P integral and complete physical response remain.
**Latest: [all-field curvature extraction](docs/allfield_curvature_20260924.md).**
P/Q/Z kernel checks pass; weighted integration and physical current remain open.
**Latest: [all-field gradient coefficient](docs/allfield_first_gradient_20260924.md).**
First-gradient extraction checked; curvature extraction and integrated response remain.
**Latest: [all-field coefficient extraction](docs/allfield_second_derivative_20260924.md).**
Second-derivative kernel coefficient checked; integration and other current terms remain.
**Latest: [curved bulk/current identity](docs/weak_loop_curved_bulk_20260924.md).**
Weak-action calibration passes; full-field corrections and physical observable remain open.
**Latest: [curved weak-loop current check](docs/weak_loop_curved_current_20260924.md).**
Boundary representation and volume checks pass; curved bulk comparison remains open.
**Latest: [mixed weak-loop current](docs/weak_loop_mixed_current_20260924.md).**
Off-shell current/action identity passes; no physical flux or discovery claim.
**Latest: [weak-loop curvature potential](docs/weak_loop_curvature_20260924.md).**
Weak-loop boundary formula assembled and locally checked; physical flux still missing.
**Latest: [weak heavy-loop boundary map](docs/weak_loop_boundary_20260924.md).**
Action-specific boundary checks pass; physical coupled prediction remains incomplete.
**Latest: [metric-connection contribution](docs/gradient_metric_connection_20260924.md).**
Exact tensor checks pass; not yet a complete coupled current or new physics.
**Latest: [derivative EM current component](docs/gradient_em_current_20260924.md).**
Fixed-metric formula checked; not yet a coupled black-hole flux prediction.
**Latest: [curvature boundary scope](docs/curvature_boundary_scope_20260924.md).**
Conditional boundary simplification documented; full corrected observable still missing.
**Latest: [SSB cross-release comparison](docs/birefringence_row_identity_20260924.md).**
Direct prior transfer unqualified; inference lane stopped without a discovery claim.
**Latest: [selective SSB metadata retrieval](docs/birefringence_member_20260924.md).**
One event retrieved in ~28MB; prior-to-curated-data mapping still required.
**Latest: [birefringence sample integrity](docs/birefringence_quality_20260924.md).**
All 40 events pass integrity checks; full prior metadata still needed for inference.
**Latest: [birefringence schema qualification](docs/birefringence_schema_20260924.md).**
Forty event datasets verified; signed-handedness inference not supported as posed.
**Latest: [birefringence data acquisition](docs/birefringence_acquisition_20260924.md).**
Archive downloaded and replay-checked; physical inference not yet qualified.
**Latest: [superradiance inference comparison](docs/superradiance_estimand_results_20260924.md).**
Comparison closed: different constructions, no demonstrated new-physics discrepancy.
**Latest: [superradiance prior-art gate](docs/superradiance_prior_art_gate_20260924.md).**
Finite-time evolution already studied; proposed generic novelty rejected.
**Latest: [superradiance qualification](docs/superradiance_selection_20260924.md).**
Public data route located; physical discriminator and provenance still need qualification.
**Latest: [shield calibration gate](docs/shield_calibration_gate_20260924.md).**
Calibration requirements derived; experimental inference deferred for missing inputs.
**Latest: [entanglement attribution assessment](docs/entanglement_channel_results_20260924.md).**
State-model replay passes; independent interaction calibration still required.
**Latest: [nonlinear discovery gate: no-go](docs/nonlinear_discovery_gate_20260924.md).**
Reproducibility findings retained;event-level inference not justified.
**Latest: [release history resolved in part](docs/nonlinear_history_results_20260924.md).**
Older posterior/newer config explains mismatch;production attribution deferred.
**Latest: [released-run metadata mismatch](docs/nonlinear_release_metadata_20260924.md).**
Current config and retained posterior metadata differ;attribution deferred.
**Latest: [baseline residual attribution](docs/nonlinear_baseline_diagnostic_20260924.md).**
Mirror-mode reconstruction explains discrepancy;not new physics.
**Latest: [custom plugin runtime results](docs/nonlinear_plugin_runtime_results_20260924.md).**
Random-waveform behavior confirmed;strict baseline discrepancy retained.
**Latest: [nonlinear dependency qualification](docs/nonlinear_dependency_qualification_20260924.md).**
Dependencies resolved and coupling tables verified;exact fork runtime pending.
**Latest: [real surrogate smoke test passes](docs/nonlinear_surrogate_runtime_20260924.md).**
Waveform/remnant assets verified;custom nonlinear plugin test still pending.
**Latest: [sampler reproducibility audit](docs/nonlinear_sampler_audit_20260924.md).**
Source-level concern established;runtime impact not measured.
**Latest: [nonlinear waveform source audit](docs/nonlinear_ringdown_source_audit_20260924.md).**
Random waveform draws require sampler qualification before evidence inference.
**Latest: [nonlinear ringdown qualification](docs/nonlinear_ringdown_qualification_20260924.md).**
Pinned configurations audited;no production inference or new-physics claim.
**Latest: [O4a comparison finds no alpha-zero deviation](docs/gw_mdr_o4_comparison_results_20260924.md).**
40 new events center near zero;83-event cumulative reference reproduced.
**Latest: [O4a membership frozen](docs/gw_mdr_o4_membership_20260924.md).**
40 new events identified;43 old grids unchanged. No new density inference yet.
**Latest: [observing-period consistency checked](docs/gw_mdr_split_results_20260924.md).**
Both phase-dispersion groups and their difference include zero. No anomaly.
**Latest: [phase-dispersion baseline reproduced](docs/gw_mdr_baseline_results_20260924.md).**
Published43-event alpha0 interval recovered; includesGR. No new-physics claim.
**Latest: [phase-dispersion data qualification](docs/gw_mdr_acquisition_results_20260924.md).**
43 event-density grids verified. Prior checks precede combination; no anomaly
or new massive-gravity result claimed.
**Latest: [black-hole calculation go/no-go](docs/bh_absorption_gate_results_20260924.md).**
Production deferred: controlled complete observable not yet established.
No new-physics claim or new scattering run.
**Latest: [GW170817 pilot closed](docs/gw170817_sensitivity_results_20260924.md).**
Orientation-prior sensitivity and calibration degeneracy prevent a robust
deviation claim. Results retained; no new-physics discovery.
**Latest: [GW170817 provisional ratio check](docs/gw170817_ratio_pilot_20260924.md).**
Four hypotheses evaluated; no improved alternative toR=1 among them.
Calibration and small figure-reproduction differences prevent stronger claims.
**Latest: [GW170817 distance capsule](docs/gw170817_distance_results_20260924.md).**
15,444 samples verified; original distance/orientation prior recovered.
No new-physics result; calibration and published-figure cross-check remain.
**Latest: [host inventory and distance-test decision](docs/gw_host_inventory_20260924.md).**
GW170817 supports a single-source consistency check; proposed hosts do not
yet supply secure redshift leverage. Independent distance priors are essential.
**Latest: [propagation identifiability checked](docs/gw_propagation_rank_results_20260924.md).**
Independent redshifts and calibration matter; the shape parameter n is
unidentifiable at exactGR in this model. No new-physics claim.
**Latest: [propagation-distance ratios](docs/gw_xi_observable_results_20260924.md).**
Published joint samples remain compatible with ratio1 in the displayed intervals.
Large asymptotic Xi0 tails do not directly imply large nearby effects.
**Latest: [modified-propagation prior comparison](docs/gw_xi_prior_results_20260924.md).**
H0 prior changes accompany broader Xi0 constraints; a residual tail difference
remains after support filtering. Same-data diagnostic, not new physics.
**Latest: [production search completed](docs/gw_production_search_results_20260924.md).**
Exact replication deferred pending missing configuration. Next: prior sensitivity
of published modified-gravity results, explicitly not independent evidence.
**Latest: [reference result audited](docs/gw_reference_results_20260924.md).**
Published priors and sampler settings recovered; exact likelihood configuration
still missing. No independent inference or discovery claimed.
**Latest: [stopping-rule test completed](docs/gw_stopping_control_results_20260924.md).**
Toy uncertainty branch closed; corrections cannot yet be transferred to the
real campaign. Next recover the published baseline's production settings.
**Latest: [uncertainty coverage test](docs/gw_mixture_coverage_results_20260924.md).**
Unconditional interpretation failed; conditional control passed. The earlier
1.80% nominal uncertainty must not be treated as calibrated.
**Latest: [primary mixture moment evaluated](docs/gw_mixture_moment_results_20260924.md).**
Published approximation now implemented as a diagnostic; statistical coverage
and release applicability remain unverified. No discovery claim.
**Latest: [upstream mixture-method audit](docs/gw_mixture_implementation_20260924.md).**
Source retained and checked; uncertainty helper's scope differs from the needed
cumulative-campaign calculation. No discovery claim.
**Latest: [selection uncertainty method gate](docs/gw_selection_uncertainty_20260924.md).**
Exact toy calculation validates why sampling design matters; real campaign
uncertainty remains uncalibrated pending metadata.
**Latest: [injection leverage traced](docs/gw_population_leverage_results_20260924.md).**
Large control weights verified at raw-row level; low-redshift sampling coverage
needs investigation. These are simulations, not anomalous astronomical sources.
**Latest: [normalized population control](docs/gw_population_control_results_20260924.md).**
Real probability-density checks pass; concentrated weights need investigation
before population inference. No discovery claim.
**Latest: [real injection selection audit](docs/gw_selection_results_20260924.md).**
2.50 million stored rows audited; seven tests and full-file replay pass.
Bookkeeping verified, not an astrophysical population model or new physics.
**Latest: [actual Bilby prior verified](docs/gw_prior_runtime_results_20260924.md).**
Isolated runtime matches prior reconstruction and analytic mass densities.
Seven verification groups pass. Selection effects and full analysis still open.
**Latest: [distance-prior numerical audit](docs/gw_prior_interpolation_results_20260924.md).**
Interpolation reconstruction checked against continuous density on all samples;
three tests pass. No full-runtime reproduction, population fit or new physics.
**Latest: [prior and coordinate audit](docs/gw_prior_results_20260924.md).**
Detected a derived-coordinate cosmology mismatch, not new physics. Failed check
preserved; model-consistent coordinates independently verified. No inference yet.
**Latest: [verified single-event extraction](docs/gw_single_event_results_20260924.md).**
Full checksum passed;11,908 waveform posterior rows plus selected metadata
preserved in7.83MB. Four tests pass. Prior-density audit still required; no fit.
**Latest: [bounded partial-access pilot](docs/gw_range_pilot_results_20260924.md).**
Server supports the requested range but provided no ETag; strict identity gate
stopped extraction. No science fit, new finding or background job.
**Latest: [GW input audit](docs/gw_input_audit_results_20260923.md).**
235 event files matched by catalog checksum. Full-container route90.47GB exceeds
resource limits; compact access and inference configuration need verification.
Five provenance tests pass. No baseline fit or background jobs.
**Next plan: [GW propagation qualification](docs/gw_propagation_next_steps_20260923.md).**
Proposed input inventory, baseline reproduction, sensitivity and separate
prediction gates. Planning only; no new run or qualified discovery target.
**Latest: [three-target selection](docs/target_selection_results_20260922.md).**
No production target yet qualifies. BAO dark-energy sensitivity weakens sharply
when other parameters vary; GWTC-5 releases verified but empirical qualification
remains incomplete. Five tests pass. No new physics or background jobs.
**Latest: [approved follow-up results](docs/cross_probe_followup_results_20260922.md).**
Independent baseline verified.14 galaxy-age measurements do not prefer the
fixed candidate; this probe has poor distinguishing power.4096 simulations,
20 tests, exact replay. Candidate retired as a discovery lead, not ruled out.
SN calibration decomposition remains unresolved. No background jobs.
**Earlier real-data result: [DESI-to-Pantheon+ prediction](docs/cross_probe_results_20260922.md).**
13 BAO measurements,1590 SN light curves;1024 fixed simulations on32 workers.
Small predictive gain fails preset follow-up gate; no new physics. Calibration
comparison incomplete.12 tests and exact four-worker offline replay pass.
All input hashes, attempts and limitations saved locally. No background jobs.
Earlier entries below are historical.
**Completed: [extra-dimension steps1-5](docs/extra_dimension_results_20260922.md).**
24 responses,9 tests pass. Known restricted-model discrimination, not evidence
of extra dimensions. Published experiment/likelihood map completed; no empirical
fit without joint data/templates. No background jobs. Older statuses are history.
**Proposed next: [extra-dimensional response test](docs/extra_dimension_next_steps_20260922.md).**
One explicit model, linked predictions and matched alternatives; not executed.
**Completed: [relational closure steps1-6](docs/relational_closure_results_20260922.md).**
Known counterexample: identical pair data can produce different later outcomes.
12 cases,8 tests pass; no new physics. This concerns missing higher-order
correlations, not the number of spatial dimensions. Older status entries below
are history. No background jobs; steps7-8 not executed.
**Latest proposed plan: [relational equations and holography](docs/relational_equations_next_steps_20260922.md).**
One explicit conjecture, worked consequence and failure test. Planning only;
supersedes the earlier relationships-first proposed execution scope below.
**Proposed: [relationships-first exploration](docs/relationships_first_plan_20260922.md).**
Define relational inputs, test geometry ambiguity, and work through one explicit
conjecture. Planning only; no claim of new physics or automatic production.
**2026-09-22: [matched gravity benchmark](docs/matched_gravity_results_20260922.md) complete.**
Known quantum-pair versus mean-field distinction reproduced with matched readout
and a finite-position-spread bound;14 focused tests pass. No discovery or data
claim, and no full-QFT apparatus calculation. Earlier status entries are history.
**Latest completed batch: [unification claim audit, steps1-3](docs/unification_claim_results_20260921.md).**
No novel bounded comparison selected. Known transfer/partition and scaling
results do not justify another production run. [Specialist-review packet](docs/unification_specialist_packet_20260921.md)
prepared locally, not submitted. Steps4-10 not run; no automatic next batch.
The proposed-plan status below is preserved as history; its first batch was
approved and executed as recorded above. No new physics or observation.
**Proposed next plan: [ten steps toward a testable quantum-gravity contribution](docs/unification_next_steps_plan_20260921.md).**
Planning only. First approval would cover steps 1-3, a bounded claim/assumption
audit and go/no-go decision. No automatic production or reopening of closed
branches; a low-energy model test is not a complete theory of everything.
Cross-project overview: [Research Summary, 2026-09-15](docs/RESEARCH_SUMMARY_20260915.md).
**Latest completed batch: [black-hole prediction go/no-go](docs/black_hole_prediction_gate_results_20260921.md).**
NO-GO for production: observable-level error control and a bounded complete
derivation remain missing; exact novelty is unconfirmed. Four new sources,
three cached comparisons,zero new scattering or science runs. No automatic
next prerequisite batch. The [approved gate plan](docs/black_hole_prediction_selection_plan_20260921.md)
retains its historical proposal label.
Previous completed batch: [collapse-inference validation](docs/collapse_validation_results_20260921.md).
The exact paper-specific noise-limit criticism was already published by
Altamura/Vinante/Carlesso in2025. Closed as prior art;zero new synthetic cases
or empirical bounds. Three primary PDFs retained with receipts. Reselect a
new question before further production; no automatic branch continuation.
Previous completed batch: [direction selection, steps1-5](docs/research_direction_selection_results_20260921.md).
Nine primary sources audited;15 focused tests pass. A's parameter map is known;
B's benchmark requires hypothetical heavy particles; C exposes a conditional
noise-decomposition ambiguity, not new physics. No full production candidate
passed. Its [adversarial inference validation](docs/collapse_inference_validation_next_gate_20260921.md)
was subsequently approved and completed as described above.
The [direction plan](docs/research_direction_plan_20260920.md) is preserved
with its historical proposal label; the selection batch was approved and run.
Earlier approved plan: [next ten research steps](docs/research_plan_20260919.md).
Previous: [classical gravitational constraints and coupled flux](docs/nled_gravity_constraint_results_20260920.md).
Direct Einstein-Maxwell tensors, all six source equations and bulk-action
variation agree with the gauge fields restored. Both constraint identities
and the classical total-current normalization pass.32 actual workers,
one native thread each, exact replay and independent arithmetic/geometric
audits;472 main tests plus3 flux tests pass. No new-physics claim. Next:
[the complete correction and its boundary treatment](docs/nled_full_correction_next_gate_20260920.md).

Previous: [physical-mode Maxwell calibration and flux identity](docs/nled_mode_projection_results_20260919.md).
The actual ell=2 harmonic jets now work across the sphere; both Maxwell
signatures agree with an independent action reduction and rational audit.
24 workers, one native thread each, exact replay; 458 main tests plus three
new identity tests pass. A failed worker import and its repair are retained.
No discovery or full corrected wave action. Next:
[gravitational action and constraint closure](docs/nled_mode_gravity_next_gate_20260919.md).

Previous: [off-background mixed curvature response](docs/nled_jet_results_20260919.md).
General metric/gauge jets and a24-entry local Hessian now pass magnetic,
weak-field, gauge/covariance and independent-derivative checks.24 workers,
exact replay,448 tests pass; one failed test-only call and repair retained.
Not a full wave correction or discovery. Next:
[physical mode insertion and novelty gate](docs/nled_mode_action_next_gate_20260919.md).

Previous: [complete magnetic curvature/gradient background insertion](docs/nled_curvature_results_20260918.md).
The published all-field one-loop insertion now passes independent geometry,
weak-field, quadrature and exact-replay checks. Nine workers;435 tests pass.
Dropping field gradients can reverse its sign. This is background-action
calibration, NOT a bound on scattering or a discovery. Next:
[off-background variation and propagation](docs/nled_curvature_variation_next_gate_20260918.md).

Previous: [physically normalized coupled scattering](docs/nled_scattering_results_20260918.md).
At one frozen strong-field frequency, retaining both Dirac invariants changes
gravitational absorption from11.63% to12.12% in this specified local model.
64 radial solves,16 workers, exact replay and421 tests pass. No observed
effect, full EFT bound or discovery claimed. Next:
[independent scattering identity and omitted-operator budget](docs/nled_scattering_validity_next_gate_20260918.md).

Previous: [finite gravitational response with horizon correction](docs/nled_finite_results_20260918.md).
The nonextremal finite gg model coefficient agrees across exact integration,
moving-horizon checks and 60 radial solves. A failed precision test and its
verified repair are retained. Fifteen workers; exact replay; all405 main
tests pass. No discovery or convention-independent observable claimed.
Next: [physical coupled absorption and conversion](docs/nled_scattering_next_gate_20260918.md).

Previous: [complete two-invariant quartic logarithm](docs/nled_log_results_20260918.md).
The far-zone recurrence, Green residue and published restricted limit agree.
Retaining both Dirac operators changes the mixed/electric log coefficients
to -3/4 and -1/6 of their restricted values. This is a checked model result,
not new physics or an observed effect. All 392 main tests and exact replay
pass. Next: [finite gravitational response](docs/nled_finite_gravity_next_gate_20260918.md),
whose scratch formula remains unverified.

Previous: [static physical fields and the missing-invariant log](docs/nled_static_results_20260918.md).
The metric/electric reconstruction agrees with direct physical equations;
an exact far-zone log difference is derived without fitting. All381 main
tests and exact replay pass. This is conditional known-action progress,
not a discovery, complete Love matrix or full EFT prediction. Next:
[complete log matrix and finite matching](docs/nled_love_matching_next_gate_20260918.md).

Previous: [coupled full-invariant boundary response](docs/nled_boundary_results_20260918.md).
The specified local one-loop model now has a checked exterior response.
Two solvers, an exact RN control and a cross-solution integral agree;
retaining the known omitted term changes the model response. All371 main
tests and exact replay pass. No new physics, measured effect or complete
EFT prediction. Next: [physical-source and asymptotic matching](docs/nled_observable_next_gate_20260918.md).

Previous: [full-field response exposes an omitted invariant](docs/constitutive_response_results_20260918.md).
A background-only approximation misses a known Dirac-loop response term.
Independent proper-time/digamma checks and an older BH master equation
support the correction. Both apparent background-screen passes fail the
additional small-response test. No new physics or discovery claimed.
All358 main tests and exact scientific replays pass; records saved locally.
Next: [full two-invariant magnetic response](docs/full_nled_response_next_gate_20260918.md).

Previous: [integrated causal response; calibration branch closed](docs/lightfront_response_results_20260918.md).
The full spatial projection and absolute normalization pass flat-spectrum,
local-action and finite-pulse checks. Six workers, exact replay,335 main
tests pass. Known physics, not a discovery. Next:
[strong-field charged-black-hole validity gate](docs/strong_field_love_next_gate_20260918.md).

Previous: [full separated stress tensor and gravitational-mode projection](docs/stress_bitensor_results_20260918.md).
All256 components are checked off-axis with conservation at both endpoints.
Five parallel settings and seven flat-spectrum cases pass; **322 main tests
pass**, with exact scientific replay. Deliberately wrong complex-mode
projection produces a false signal that the correct calculation removes.
No discovery or black-hole prediction. Next derive the actual integrated
causal response; all methods, evidence and limits are saved locally.

Previous: [finite-mass separated stress response](docs/separated_response_results_20260918.md).
A fixed-state plane-wave control now has a reproducible finite-mass causal
stress susceptibility:18 point settings, four smooth time smearings, scalar
normalization and separated conservation checks pass. A deliberately omitted
trace term fails the curved control. **309 main tests pass**, with exact
scientific replay. Known ingredients, not new gravity or a black-hole
prediction. Next build the full tensor/mode projection; do not extrapolate
this local worldline observable to black-hole ringdown. All evidence local.

Previous: [official quartic sign and independent master-equation check](docs/quartic_sign_audit_results_20260918.md).
An independent team's static potentials match our local-action sign and
normalization after action/dual convention conversion. The official journal
still prints the conflicting sign; that formula remains excluded, not silently
repaired. Five potential diagnostics and **297 main tests pass**. No new
physics or finite-ell QNM prediction. Next specify the finite-mass causal
response beyond these known local terms, with state and contact terms explicit.

Previous: [black-hole eikonal hierarchy audit](docs/eikonal_hierarchy_results_20260918.md).
The omitted cubic term dominates the quartic polarization splitting in our
declared single-scalar low-energy screen: the leading ratio is at most 0.004.
18 fixed diagnostic settings, 10 new tests and **289 main tests pass**.
An unresolved source-sign disagreement is explicitly flagged; a combined
physical prediction remains null. Known physics, not a discovery. Next
check the official source version/conventions before any signed prediction.
Two versioned PDFs and full reproduction records remain local.

Previous: [absolute quartic-curvature phase matching](docs/quartic_matching_results_20260918.md).
The local principal scalar-loop phase now matches a published R4 action in
both absolute polarization coefficients, without fitting a factor. All 16
exact settings, 128 amplitude checks and **279 main tests pass**. Known
physics, not a discovery or full black-hole prediction. Next audit omitted
cubic-curvature/beyond-Penrose terms before a nonlocal response calculation.
Versioned reference PDF retained; all methods, receipts and limits local.

Previous: [plane-wave mode and scalar vertex](docs/plane_wave_vertex_results_20260918.md).
All 184 fixed rows and **270 main tests pass**. The full curved mode and
relative vertex are checked; dropping the longitudinal mode component fails.
The small-separation polarization ratio 11 agrees with known scalar-loop
quartic-curvature coefficients. No new physics or full causal kernel claimed.
Next: independently vary that effective action to check absolute normalization.

Previous: [independent scalar-loop normalization](docs/scalar_loop_results_20260918.md).
Two local derivation routes reproduce the known flat tensor response without
fitting a factor. 47 fixed checks and all **259 main tests pass**. This is
known physics, not a new theory or a black-hole quantum prediction. Curved
vertices/contact terms and state remain the next calculation. No new downloads.

Previous: [curved-response formula audit and photon-orbit geometry](docs/curved_response_results_20260918.md).
Two internal arXiv-v2 formula inconsistencies verified; do not use the unresolved
kernel for black-hole predictions. Publisher PDF unavailable, not compared.
Exact geometry and six threshold cases checked; 248 main tests passed then.
No new physics or measured effect. Three PDFs/receipts added, all documented.
The independent flat normalization is now checked above; curved work remains.
The ongoing research goal remains active; no numerical job is left running.

Previous literature follow-up: [horizon-growth observable screen](docs/horizon_growth_screen_20260918.md).
The source already distinguishes growing field correlations from mean stress;
equal-time data alone cannot determine a causal gravitational response.
The audit above examined state-specific stress noise and induced metric
fluctuations; distributional/state/response requirements remain unresolved.
Current strategy: [Dirac-Inspired Next Steps](docs/dirac_inspired_next_steps_20260918.md),
now followed by [finite-mass retarded-response calibration](docs/retarded_response_results_20260918.md).
Three primary sources retained and audited; 39 fixed flat-space cases pass.
Finite threshold, causal sign, derivative expansion and tensor projector checks
verified. This is a known Minkowski response, NOT a curved black-hole kernel,
physical QNM correction or discovery. A recent fractional-operator candidate
has an unresolved dimensional normalization and is not adopted. At that point
236 main tests passed. The literature follow-up screens the growing-correlation
lead without a new numerical batch. Standing research instruction active.

Previous: [heavy-curvature matching](docs/heavy_curvature_results_20260918.md)
and [collective-species reach](docs/heavy_species_results_20260918.md).
Known pure-curvature coefficients matched across two primary calculations;
220 exact Weyl-identity evaluations and six vacuum response combinations
checked. The single-field positive rho envelope is about 1.05e-11; the
many-species absolute envelope about 5.08e-10 under an explicitly selected
collective-loop screen. Neither bounds the full theory or supplies a discovery.
All 224 main tests passed at that checkpoint. The later flat-response
calibration above is not a finite-mass black-hole solver. Do not resume a
larger scan of the suppressed heavy-field effect.

Prior batch: [bounded RN validity audit](docs/rn_validity_results_20260918.md).
The specified leading-matter positive lifetime contribution is at most about
1.18e-6 at the four saved settings under the declared heavy-mass/weak-loop
screens and diagnostic numerical padding. This is NOT a complete EFT bound;
unknown gravity terms, omitted corrections and curved-space discharge remain
unresolved. Stop expanding these settings for an order-one matter effect.
Eight diagnostic combinations, 40 normalization checks, all 206 main tests
pass. No new QNM solve, observation, fit or retained source acquisition.
Independent response replication and a full error-controlled domain remain
open. Read the [researcher/method shortlist](docs/research_inspiration_shortlist_20260918.md)
for Avramidi, Barvinsky-Vilkovisky, Jacobson and Sorkin; no new branch launched.
The [prior numerical pilot](docs/rn_response_pilot_results_20260918.md) remains
unchanged: 36 RN baselines and 16 response cases pass their frozen controls.
The [input audit](docs/dirac_response_audit_results_20260918.md),
[earlier matching result](docs/dirac_batch1_results_20260918.md) and original
proposal remain unchanged. No observations or fits in this numerical batch.
Prior strategy: [Theory Discovery Plan](docs/theory_discovery_plan_20260918.md),
original proposal retained; its approved first batch is complete as a bounded
attempt, not a novel-result pass. Read [the equations and decision](docs/theory_discovery_batch1_results_20260918.md).
The correlated-mode restriction follows from prior work; stop this candidate
as a discovery claim. Five new papers verified, all 164 main software tests
pass. No new physics, observations, numerical science runs or holdout use.
Steps 5-10 are not executed. All batch jobs finished.
Previous strategy and completed batches: [Discovery-Focused Plan](docs/quantum_gravity_discovery_plan_20260917.md).
Previous batch: [Apparatus Phase/Noise Audit](docs/mediation_phase_budget_results_20260918.md).
All four tasks complete; no matched measured calibration region identified.
Stop apparatus-specific inference until the missing measurements are available
or a separately justified empirical question is selected. All 160 main tests
pass. A public component-data lead is recorded, not downloaded or used as
two-probe calibration. No new physics or gravity-entanglement detection.
Previous batch: [Prior Art And Apparatus Audit](docs/mediation_prior_art_results_20260917.md).
All three approved audit steps complete. The transfer ceiling is a corollary
of known work, not a new discovery; stop expanding this branch. Seven papers
are cached and verified; all 156 main tests pass. No quantum-gravity detection.
Its proposed force/phase/noise audit is now complete as recorded above.
Previous: [Matter-Transfer Calibration](docs/quantum_mediation_calibration_results_20260917.md),
all five steps complete; its 269-case restricted benchmark remains valid.
Previous batch: [Causal-Filter Results](docs/discovery_filter_results_20260917.md), branch stopped.
Prior selection: [Twelve-Paper Audit](docs/discovery_batch1_20260917.md).
Earlier theory work: [Geometry Bridge, Step 5](docs/geometry_bridge_nonuniqueness_20260917.md),
following the [Step 4 audit](docs/geometry_bridge_first_law_20260915.md).
Known conditional relations and counterexample controls, not a new theory.
The workspace now includes Mercury tracking and a black-hole ringdown pilot;
older JWST-only instructions below remain useful for that separate lane.

Local workspace for studying whether black-hole activity leaves detectable
traces in infrared light, spectra, and galaxy evolution phase space.

The workflow is intentionally metadata-first:

1. Fetch small JWST/MAST catalog metadata.
2. Rank datasets for black-hole, AGN, early-universe, and oscillation relevance.
3. Build a download manifest with an explicit disk budget.
4. Download only a pilot set of images, spectra, and catalogs.
5. Train models on image cutouts, spectra, and catalog-derived cycle variables.

See [docs/research_plan.md](docs/research_plan.md) for the study design.
See [docs/multi_observatory_plan.md](docs/multi_observatory_plan.md) for the
cross-telescope strategy.
See [docs/prior_work.md](docs/prior_work.md) for established research context.
See [docs/frontier_research.md](docs/frontier_research.md) for the current-edge research agenda.
See [docs/next_implementation_plan.md](docs/next_implementation_plan.md) for the next build sequence.
See [docs/data_expansion_and_search_plan.md](docs/data_expansion_and_search_plan.md) for the next data acquisition and candidate-search plan.
See [docs/performance_plan.md](docs/performance_plan.md) for the 32-thread fast-hunt workflow.
See [docs/retention_plan.md](docs/retention_plan.md) for the disk-reclaim ledger.
See [docs/mercury_benchmark.md](docs/mercury_benchmark.md) for the classical residual benchmark.

## Quick Start

Create a Python environment and install dependencies:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

Build the initial JWST HLSP index:

```bash
python scripts/jwst_hlsp_index.py --mission jwst --out data/index/jwst_hlsp_index.csv
```

The script writes a CSV index and a ranked manifest preview. It does not
download science files.

Run the current QSO1A and Abell 2744 analysis scripts:

```bash
python scripts/qso1a_ifu_line_maps.py
python scripts/qso1a_ifu_velocity_maps.py
python scripts/rank_space_candidates.py
```


First concrete target: [docs/first_find_abell2744_qso1.md](docs/first_find_abell2744_qso1.md).
Latest autonomous progress: [docs/overnight_progress_report.md](docs/overnight_progress_report.md).
# Latest Research Update

See [the published quantum-WEP audit](docs/quantum_wep_publication_audit_20260925.md):
corrected publication identity and version; constant-eta discovery fitting
closed pending independently qualified calibration. No new physics established.

</details>
