# Revision 3: Continuation Decision Register

2026-09-15. **APPROVED; FIRST BOUNDED MILESTONE FINISHED, COST GATE FAILED.**
Subsequent continuation: the [published-table audit](physics_bridge_v3_table_audit_20260915.md)
is complete. It does not modify the frozen sampling choice or reopen the cost
gate below. The larger programme remains incomplete.
The subsequently approved [matched-layout benchmark](physics_bridge_v3_layout_benchmark_20260915.md)
also completed: exact toy equivalence, valid real preflights, two failed short
sampling gates and new sub-1800 s cost forecasts. It does not reopen the old
repair or establish a GR test. No longer runs were included in that benchmark.
See the [execution report](physics_bridge_v3_milestone_20260915.md). The choice
and equations below were recorded before the new pilot; terminal outcomes are
now added without changing that choice or its acceptance criteria.
The user renewed approval after an interrupted turn. Process inspection found
no remaining numerical jobs or partial repair implementation. The approved
[ten-step revision](physics_bridge_next_steps_v3.md) is not marked complete.

## Questions And Falsifiers

| Claim level | Question and observable | Required check | Current status |
| --- | --- | --- | --- |
| Software | Does a unit-square damping transform preserve the original physical prior and likelihood? | Forward/inverse, normalized prior, Jacobian, density and gradient checks against original and independent Gaussian calculations | Passed 19 ringdown tests and 37-point real-data preflight |
| Measurement | Can two independent seeds reliably sample the free two-oscillation primary model? | Same Rhat/ESS/divergence gates, including physical and original latent coordinates | Pilot completed, sampling failed; both long fits NOT_RUN_COST_GATE |
| Classical GR | Does an independently identified spectrum fail a calibrated Kerr prediction? | Measurement, systematics, noise/injection and independent-data gates | Not reached; no theory fit |
| Quantum gravity | Which explicit predictions separate quantum-gravitational mediation from specified classical/matter alternatives? | Assumption table, calculable observable and applicable experiment; no inference from a name or oscillation alone | Source/assumption review and exact two-qubit controls complete; no physical quantum-gravity measurement |
| Unification | Does one consistent framework recover GR and successful quantum matter/particle physics? | Matter/action matching, controlled limits and distinguishing predictions | Not established; neither shortlisted EFT is a final theory |

All previously inspected Mercury, JWST and GW250114 material remains development
data. Known-answer mathematical controls are synthetic, not observations or
blind experiments. The existing holdout register remains untouched. No discovery
threshold, observation selection, alternative family or data allowance changed.

## Sampler Choice Before New Draws

The failed primary seed's physical minimum tail ESS values include f[0] = 258.9
and g[1] = 233.8; old g_latent[1] has 208.1. The physical failure cannot be
removed by dropping an inconvenient internal diagnostic. Read the retained
Batch 4 parameter-diagnostic CSVs for seeds 2026091501/2026091502.

For independent uniform u,v on (0,1), let G = g_max-g_min:

```text
s = u / (1 + sqrt(1-u))
g0 = g_min + G s
g1 = g0 + G sqrt(1-u) v
|d(g0,g1)/d(u,v)| = G^2 / 2
p(g0,g1) = 2/G^2, for g_min < g0 < g1 < g_max
```

The inverse is `u=s(2-s)`, `v=(g1-g0)/(g_max-g0)`. This is the same normalized
ordered uniform physical prior. The old implementation's physical density
omits a constant; its parameter-dependent Jacobian must still be removed when
comparing densities expressed in different coordinates. No Bayes factor is
computed. Frequency/amplitude priors, input arrays, start and likelihood are
unchanged. The original g_latent is retained as a derived diagnostic, and
g_unit diagnostics are included too. A convergence pass is not a detection.

The single repair is frozen in `config/gw250114_multimode_repair_v1.json`.
Use seeds 2026091521/2026091522, the original physical starting points and
unchanged NUTS settings. Pilot: 128 warmup/128 draws per chain, <=900 s.
Long runs: 512 warmup/1024 draws per chain, <=1800 s. Four chains per run.
At most one pilot and two long runs; no replacement seeds or automatic retry.
A conservative pilot cost forecast gates the long fits. Permanent per-run
locks prevent duplicate sampling after interruption; they are not live-process
flags. Verification-only calls do not consume a sampling trial.

## Dependencies And Boundaries

Freeze this decision before repair sampling. Software verification precedes
the pilot; a valid affordable pilot precedes two concurrent primary fits on
disjoint physical cores. If either long seed fails, stop the repair batch;
do not make the broader identifiability or gravity claim. Theory-map and witness
reviews proceed during numerical waits, with separate sources and caveats.

No new raw observation, injection calibration, reserved-data inspection,
alternative-gravity fit, paid service or outreach in this milestone. Keep the
32-logical-CPU total, one inner numerical thread, 100 GiB disk reserve and
inherited cumulative acquisition/HTTP limits. Documentation and failed outputs
remain local and will be checkpointed at the terminal milestone.
