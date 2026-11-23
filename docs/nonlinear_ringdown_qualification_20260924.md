# Nonlinear Ringdown: Configuration Qualification

## Why This Candidate

Previous alpha-zero dispersion work closed with no deviation. Heavy-field
curvature results and the deferred magnetic-hole calculation were reread;
neither supplies a measurable new signal that justifies another grid.
The existing ringdown forecast also warns that mass/spin freedom can absorb
a single-mode shift. This batch does not override those gates.

[Wang et al. v2, 16 September 2026](https://arxiv.org/html/2601.05734v2)
reports a quadratic-mode search in GW250114 using an inspiral-informed model
and a bundled nonlinear contribution. The authors report evidence for that
contribution, consistent with GR, not beyond-GR physics. Their section II
compares the total signal to total minus the target component. The method
uses numerical-relativity surrogate information; it is not an unrestricted
ringdown-only measurement. Their nominal target SNR near the early start is
about 2.2, so sensitivity to much smaller perturbations cannot be presumed.

Our proposed question is distinct from claiming their detection: can a
putative ringdown deviation be distinguished from omitted classical nonlinear
content, with the residual model and pre/post-merger information handled
consistently? This is a necessary modeling check, not a theory of everything.
No new fundamental coupling or forecast is invented here.

## Acquired Evidence

[Author repository](https://github.com/yi-fan-wang/nonlinear-ringdown-GW250114)
pinned at `74aca485e28cd5a46de595bb55e211f2ebfc3d02`.
Retained tree metadata, README, requirements, and three configurations:
`inference-all4.ini`, `inference-removeq4.ini`,
`inference-test-amplitude4.ini`. Git blob hashes and SHA256 verified, then
checked offline. Payload 41,231 bytes; cumulative retained sources
4,036,698,322 bytes. No posterior files, strain, plugin or packages acquired.
No upstream code executed. The README's runtime estimate is not our benchmark.

Structured parsing finds five baseline-to-removal configuration differences
and nine baseline-to-amplitude-test differences. Exact report replay passes.
All three use the same data settings, hierarchical inspiral/ringdown model,
and explicit toffset=0.001 seconds. The filename's `4` is not independently
verified as an exact mass-scaled time for every posterior sample.

The baseline uses NRSur7dq4; the removal model names a custom approximant.
Baseline metadata lists six quadratic mode labels while the removal config
lists ten. It is not established that the stock baseline consumes these
options; therefore this is NOT a demonstrated six-versus-ten waveform bug.
The removal setup also specifies an omitted parent mode, Gaussian parent-fit
draws and a five-point fit-time grid. The amplitude test adds a parameter
with uniform range [-5,1]; its physical endpoint meaning requires plugin
inspection rather than inference from the name.

Local absolute frame paths require mapping to the exact GWOSC products.
Both submodels reference the same data segment with different gates. The
gates alone do not prove statistical independence for colored noise; the
likelihood/inpainting implementation and cross-segment treatment must be
checked before making that assertion. This is a qualification question,
not a claim the authors' method is invalid.

## Decision and Next Bounded Work

QUALIFICATION_ONLY. No production fit or detection claim. Preserve earlier
independent-mode convergence and cost gates. Do not download the multi-file
posterior collection or start a days-long nested-sampling job yet.

Next inspect the linked custom plugin as text at a pinned commit, including
the amplitude convention, target subtraction, random parent-fit handling and
likelihood contract. Cap new sources at 4 MiB. Then specify one deterministic
waveform-level null/injection test that can distinguish nonlinear omission
from a frequency shift after nuisance projection. If the implementation or
required independent inputs cannot support that test, record the gap rather
than substitute a posterior replot as independent physics evidence.

Scripts: `scripts/nonlinear_ringdown_inventory.py` and
`scripts/nonlinear_ringdown_config_audit.py`. Artifacts:
`data/raw/nonlinear-ringdown-inventory-v1/receipt.json` and
`data/derived/nonlinear-ringdown-inventory-v1/config_audit.json`.
All processes completed. Goal remains active; no new-physics result.
