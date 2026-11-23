# Direct-wave horizon inference: source gate

Date: 2026-09-26. Previous turn was progress: MAGIC event/response inspection
closed a noncompetitive photon-decay fit. This batch qualifies a distinct
black-hole modeling question; no GR violation or new discovery.

## Question

Does the filtered near-merger signal determine horizon quantities, or can
ordinary source evolution and filtering mimic changes in those quantities?
This differs from the previously closed nonlinear-mode plugin and expensive
ringdown posterior reruns. Local docs search found no prior direct-wave audit.
Do not restore retired raw strain or restart old samplers for this gate.

## Primary evidence

[Lu et al., Nature](https://www.nature.com/articles/s41586-026-10696-0)
reports a direct-wave component of GW250114 consistent with Kerr predictions.
It describes evolving damping with screening, not simply a constant sinusoid.
[Kankani and McWilliams](https://arxiv.org/abs/2607.02380v1) challenge the horizon
interpretation using known-GR numerical-relativity waveforms across spins,
including SXS:BBH:0305 and the higher-spin SXS:BBH:0178. This is an existing
scientific disagreement, not our finding. Neither abstract alone resolves it.

[Public release](https://zenodo.org/records/20017347) supplies analysis products
and plotting notebooks; this is not a new independent detector observation.
Its 53 MB archive has not been downloaded. Also screened, but not acquired:
[horizon-redshift transfer](https://arxiv.org/abs/2607.08570), which explicitly
distinguishes an observed finite-window damping rate from local surface gravity.
Read that model before making an exact-rate-equality assumption.

## Acquired and verified

`data/raw/direct-wave-gate-v1/` contains Zenodo metadata, critique HTML, Nature
HTML and GitHub HEAD metadata. Every download has SHA256 and URL receipts.
Nature redirected with a cookie-error query, but title and 194 article
paragraphs verify that scientific content was acquired, not an error-only page.

Repository: `Sizheng-Ma/qnm_filter`, pinned commit
`55f14436d4ea510b71754b95da9701009e8a1c12`.
`data/raw/direct-wave-tree-v1/tree.json` is nontruncated.
`data/raw/direct-wave-code-v1/` holds README.md, utility.py, sxs_helper.py.
All three files were independently checked against the Git tree blob SHA1 as
well as recording SHA256. No imports or upstream code execution occurred.

The inspected SXS helper applies a frequency-domain rational filter followed
by a Fourier transform; it exposes padding/truncation choices. These choices,
complex-frequency conventions, mode content and units need explicit controls.
Pinned current code is not automatically the exact production version of the
published analysis. No waveform or posterior has yet been reproduced.

## Bounded next test

1. Inspect the actual filter implementation and Fourier conventions. Test a
   known damped mode with fixed padding/window to ensure intended subtraction
   and avoid confusing boundary artifacts with a direct wave.
2. Acquire only the necessary version-pinned simulation metadata and one
   waveform mode for 0305 and 0178, with resolution and extraction choices
   explicit. Do not download a simulation catalog or scan arbitrary targets.
3. Compare the declared extraction across those two known-GR cases; repeat
   with an independent implementation and padding/window controls. Quantify
   sensitivity to model choices rather than assuming a constant horizon rate.
4. Only if extraction and physical mapping pass should event-level inference
   be considered. A false deviation in known GR disqualifies that mapping; it
   does not invalidate GR or by itself refute all direct-wave interpretations.

The work addresses a prerequisite for reliable black-hole tests, not a claimed
bridge to quantum mechanics. All downloads terminal; goal incomplete.
