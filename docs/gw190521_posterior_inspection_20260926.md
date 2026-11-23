# GW190521 Posterior Inspection

Previous goal turn: progress (pinned configuration inventory). This batch
acquired the planned two HDF files, exactly 27,872,533 bytes, below the 32 MiB
cap. Both match their upstream Git blob IDs and retained SHA256 checksums.
The versioned URLs and re-download information are in the acquisition receipt.
No sampler, external Python object, or waveform expression was executed.

## Actual Contents

AGNOSTIC-06MS contains 93,085 rows and three independent frequency/time columns
renamed f_a/f_b/f_c and tau_a/tau_b/tau_c. The explicit remapped_params attribute
identifies the correspondence to the configuration's band labels. It is not
an identification of the high-frequency component as physical 330.

NONGR-220_330-06MS contains 81,006 rows, reference final_mass/final_spin,
delta_f330/delta_tau330, derived f220/f330/tau220/tau330 and nuisance columns.
Do not assume derived f330/tau330 already include the deviations; the exporter
must be checked. Applying a correction twice would corrupt the spectral map.

Both files are marked posterior_file but retain varying logwt and loglikelihood
columns. Whether they were resampled to equal weights is not established by
these attributes alone. No weights are applied, and no posterior credible
intervals or effective sample sizes are claimed. The inspection's unweighted
quantiles are explicitly descriptive pending that check.

The non-GR reference-spin row median is approximately 0.861, with an unweighted
5th-95th range 0.746-0.921. This is not a physical EdGB spin posterior or a
validated credible interval. It warns that the METRICS grid ending near 0.85
cannot simply be assumed to cover the event. Do not clip samples to force fit.

## Embedded Configuration

The stored configuration is serialized StringIO data. Static pickletools opcode
inspection extracts its literal INI string without unpickling or calling any
referenced constructor. Structured parsing, normalized for whitespace, matches
the separately acquired configuration in both files.

Thus the non-GR embedded gate ends at tref+.007 and the agnostic gate at
tref+.006. Both tc transforms subtract .001 from gate_end, while their static
toffset attributes are .006. The difference is real in the stored configuration;
its effect still requires waveform/gating API interpretation. No software bug
or timing bias is established.

## Decision And Next Work

Keep inference deferred. Inspect the pinned author's plotting/export code and
the corresponding PyCBC posterior-file contract to resolve sample weighting,
frequency transformations and timing. Use stored columns only after matching
their definitions. Then assess theory-domain support through the correctly
mapped parameters, not through a silently truncated Kerr-reference posterior.
Alternative-mode, sky and start-time uncertainty remain required for a physical
330 interpretation. This download is usable research input, not a discovery.

Reproduce:

    .venv/bin/python scripts/gw190521_posterior_inspect.py --verify
    .venv/bin/python scripts/gw190521_embedded_config_audit.py --verify

Both offline replays pass. Artifacts:
`data/raw/gw190521-posterior-inspection-v1/` and
`data/derived/gw190521-embedded-config-v1/report.json`.
Source release commit remains `366e91b8eb90f62bf128386739e36f206da78592`.
All jobs terminal; goal active/incomplete; no new physics.
