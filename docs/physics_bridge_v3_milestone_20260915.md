# Revision 3: First Bounded Milestone

2026-09-15. **MILESTONE FINISHED; SAMPLER REPAIR NOT READY FOR LONG RUNS.**
The approved ten-step research programme remains incomplete. No new physical
discovery, independent GR test, or quantum-gravity/unification result.
All numerical sessions in this milestone are finished.

## Outcome

The unit-square damping reparameterization is mathematically verified and
preserves the physical prior and likelihood. Its single permitted pilot
completed but failed sampling diagnostics. The conservative long-run forecast
is **2,524.52 s**, above the frozen **1,800 s** limit. Both longer seeds are
recorded as `NOT_RUN_COST_GATE`; neither fit was launched. This does not prove
that a longer run would take that time or that another sampler cannot work.

The separate theory review found the overtone-specific reference needed beyond
our older fundamental-mode tables and clarified its incomplete higher-order
error treatment. New two-qubit mathematical controls reproduce a truncation
artifact and distinguish a classical control parameter from a quantum mediator.
These are verification examples, not simulated or measured quantum spacetime.

## Completed Deliverables

- [Continuation decision register](physics_bridge_v3_decision_register.md):
  claim levels, equations, falsifiers, fixed repair choice and stopping rules.
- `config/gw250114_multimode_repair_v1.json`: one pilot and two conditional
  primary runs, physical starting points inherited from v1, new frozen seeds.
- `scripts/gw_multimode_reparameterization.py`: normalized ordered prior with
  constant `G^2/2` Jacobian. Both physical and old latent coordinates remain
  in the convergence diagnostics; internal `g_unit` diagnostics are added.
- `scripts/sample_gw250114_multimode.py --repair-v1`: independent preflights,
  conservative pilot gate, source snapshots and permanent no-retry locks.
- [Theory and quantum-witness review](physics_bridge_v3_theory_review.md),
  `scripts/quantum_channel_checks.py` and its exact mathematical audit.
- `scripts/assess_gw250114_repair.py`: integrity-checked pilot assessment and
  explicit records for the two unlaunched validation jobs.

## Pilot Evidence

Run directory:
`data/derived/gw250114-reference/multimode_repair_v1_20260915T090355970938Z_agnostic_two_10M_seed2026091521_pilot/`.
Seed 2026091521, four chains, 128 warmup/128 retained draws per chain.
CPUs 0-3; numerical-library threads capped at one. Total 512 retained draws
from one observation, not 512 independent astronomical measurements.

| Software check | Maximum error | Unchanged tolerance |
| --- | --- | --- |
| 37-point likelihood-ratio comparison | 1.05e-8 | 1e-7 |
| Likelihood gradients | 1.94e-9 | 1e-6 |
| Independent Gaussian density | 0 at reported precision | 1e-7 |
| Coordinate-matched joint density | 2.56e-9 | 1e-7 |

| Sampling diagnostic | Pilot | Acceptance requirement |
| --- | --- | --- |
| Maximum Rhat | 1.06778 | <=1.01 |
| Minimum bulk ESS | 49.16 | >=400 |
| Minimum tail ESS | 22.40 | >=400 |
| Divergences | 0 | 0 |
| Tree-depth-limit fraction | 0 | Diagnostic, not a substitute for convergence |

The physical g[1] itself has the minimum bulk/tail ESS; f[0] has the maximum
Rhat. The failure is not caused solely by retaining old latent coordinates.
No posterior interval from this pilot is promoted to a measurement or a claim
about whether the second mode exists. No Bayes factor was computed.

## Cost Decision

Preflight 17.39 s, warmup including compilation 121.32 s, sampling 252.73 s.
Total wall time 394.28 s, CPU time 843.03 s, peak RSS about 2.73 GiB.
The unchanged conservative forecast is:

```text
17.391235 + 4 * 121.317008 + 8 * 252.732430 = 2524.518712 seconds
```

It scales compilation conservatively too and is not a measured production
runtime. This one seed is not a controlled global ranking of coordinate systems.
Mean leapfrog steps per chain are 67.81, 10.02, 14.25 and 10.44; the slowest
chain can dominate a synchronized four-chain batch. No tree-limit hit or
divergence explains the cost by itself. A changed budget, warmup policy or
independent-chain scheduling needs a new costed comparison before sampling;
do not quietly rerun this repair with new seeds.

Assessment and checksums:
`data/derived/gw250114-reference/multimode_repair_assessment_20260915T091302234312Z/summary.json`.
Both seeds 2026091521/2026091522 are `NOT_RUN_COST_GATE`. The pilot's permanent
lock is `multimode_repair_v1_pilot_seed2026091521.lock` in the same base directory.
It records the output/PID but does not imply that PID is still active.

The validation CLI guard was exercised once with this completed pilot. It
returned exit code 2, reporting that the forecast exceeds the frozen limit,
before imports, a new run directory, a validation lock or sampling. This is
an expected guard rejection, not a failed or completed long fit. Log:
`data/verification/research_v3_repair_cost_gate_20260915.log`.

## Parallel Theory Work

The source review and two-qubit audit proceeded during pilot execution. The
small mathematical audit used CPUs 8-9, disjoint from the pilot. No 32-thread
throughput claim is made; ready work and effective sampling, not CPU occupancy,
are the objective. The earlier failed 32-chain configuration was not reused.

The revised theory note now distinguishes 2023 fundamental-mode accuracy from
the 2024 overtone calculation. The latter is a usable source lead, not a locally
validated coefficient/error package. The chosen dilaton's linked mass rescaling,
dynamics and light-time mapping remain necessary; Mercury's baseline is open.
Neither model supplies a unique string construction or a final theory.

Quantum-channel result:
`data/derived/physics-bridge-v3/witness_20260915T090741757457Z/`.
The maximum exact-identity error is 2.78e-16. An explicitly first-order state
approximation at dimensionless phase 0.1 has apparent negativity 0.00980392,
while exact local evolution remains separable. A separate direct quantum
interaction can entangle under a classical scalar control, without modelling
gravity as a mediator. These finite-dimensional controls do not settle the
disputed relativistic calculations or demonstrate experimental reach.

## Verification And Resources

83 tests pass: 58 main + 19 ringdown + six native timing tests. Logs under
`data/verification/`:

- `research_tests_v3_main_final_20260915.log`
- `research_tests_v3_repair_20260915.log`
- `research_tests_v3_native_20260915.log`
- `research_v3_repair_pilot_20260915.log`

Earlier test logs and Batch 4 outputs are retained. All old configuration,
protocol and input-manifest hashes remain unchanged. Repair config SHA256:
`debf37bc24e795b5b9dde0e18f303d80c3c422553f7f74d95fc9d8e574caa59c`.
The assessment verifies every pilot sample/source snapshot checksum.
No new observation downloaded, no reserved data inspected, no raw files deleted,
no paid services or outreach. About 136 GiB remain free; the cumulative
acquisition ceiling and 100 GiB reserve are unchanged.

## Plan Status And Next Decision

| Revision-3 step | Status at this milestone |
| --- | --- |
| 1: Questions and rules | Continuation register complete; no discovery threshold introduced |
| 2: Bounded repair | Software and pilot complete; long fits deferred by cost gate; independent-mode measurement unresolved |
| 3: Systematics separation | Not newly executed; fresh detector/start controls still needed |
| 4: Injection calibration | Not launched; required preceding gates remain open |
| 5: Theory predictions | Source/mode mapping improved; executable EFT/error package incomplete |
| 6: Cross-regime constraints | Coupling/mass-map caveats reviewed; no new constraint or Mercury baseline fit |
| 7: Quantum discriminant | Assumption review and toy controls complete; physical discrimination/reach not established |
| 8: Next measurement | No acquisition selected; prospective reach assessment remains necessary |
| 9: Reserved predictions | Not reached; holdout register unchanged |
| 10: Audit/archive | This milestone documented; verified local snapshot generated by the checkpoint command; wider programme incomplete |

Do not run another sampler variation simply to get a pass. The next numerical
proposal should compare costed initialization/warmup or independent-chain
scheduling against the same physical model and a declared accepted-ESS target.
The parallel theoretical priority is the mode-specific coefficient/error
verification package, followed by a nuisance-aware reach calculation. The
quantum branch still needs a specified physical observable and experiment,
not more two-qubit examples presented as gravitational evidence.
