# Physics Bridge Protocol V1

Frozen 2026-09-14 after approval and before new baseline fits in this execution.
Machine-readable rules: `config/physics_bridge_protocol_v1.json`. Preserve this
version; amendments get separate files and a change rationale.

## Evidence And Independence

All previously inspected MESSENGER arcs, GW250114 inputs and JWST products are
development material. Published full-signal GR mass/spin estimates are
model-dependent estimates. Frequencies computed from them are conditional GR
predictions, not independent mode measurements. The 2,048 mode-level trials are
synthetic controls with analyst-known answers. No project discovery is asserted.

The existing raw-product manifests, source checksums and decoded tracking
identities anchor the baseline. A new execution manifest will record product
hashes, evidence class, uncertainties/limitations, shared inputs, commands and
additional bytes. The prior immutable checkpoint is
`data/verification/research_checkpoint_20260914T103542239711Z.tar.gz`.

Future Mercury and merger validation selection is fixed in the JSON before
examining additional residuals. Do not silently replace an inconvenient or
expensive validation observation. Within-instrument chronological validation
does not remove shared instrumental systematics. Cross-experiment agreement
requires a dependency-aware model, not multiplication of unrelated fit scores.

## Acceptance Checks

Mercury: identical input observations for paired numerical diagnostics; track
all quality exclusions and sensitivity to timing, interpolation and geometry.
A lower reference residual is not sufficient. The orbital baseline needs a
dynamic state fit, nuisance parameters, numerical convergence and comparison
with a documented reference method. Empirical uncertainty and covariance must
be reported before gravity sensitivity is interpreted.

GW: compare a documented released analysis configuration, data release,
conditioning, likelihood and priors. Short sampler runs are software checks
only. For accepted sampling require R-hat <= 1.01, bulk and tail ESS >= 400 for
reported scalar physics parameters, no divergent transitions, and at least
two independent seeds. Report Monte Carlo errors alongside reference median
and credible-interval differences. Matching a broad credible interval alone
does not establish reproduction; undocumented choices keep the gate open.

For a bounded first check, select one late-time dominant Kerr-mode reference
configuration when available, then one reference two-mode configuration. Do
not choose the start time that gives the most attractive physics result.
Published start-time conventions and nearby-time sensitivity must be checked.
Use established domain software; account for any version differences explicitly.

## Search And Reporting

At most two physically specified alternative families may follow validated
baselines. An arbitrary phenomenological shift is an injection diagnostic, not
a candidate quantum theory. Search controls must repeat the entire selection,
nuisance fit and hypothesis procedure. No numerical discovery threshold is
claimed now: freeze a justified threshold amendment before independent-data
evaluation, supported by enough null information to estimate its error rate.

Report completed deliverables, unresolved gates and exact failed commands.
Sampling or numerical failures are inconclusive, not evidence against a model.
Stop uninformative retries, advance another ready branch, and preserve the
negative result. The resource limits and validation selection are in the JSON.
