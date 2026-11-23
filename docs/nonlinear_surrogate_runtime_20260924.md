# Real Surrogate Runtime Check

## Result

Existing `.tools/ringdown` has LALSuite 7.26.4 and NumPy 2.2.6, with no PyCBC,
custom tgr plugin or dynesty. This differs from the main `.venv` and the
author's full environment. No environment was modified or packages installed.

Two real NRSur7dq4 waveform evaluations for a fixed synthetic binary generated
21 modes through ell=4 with identical arrays, epochs and peak amplitudes.
The (2,2) and (4,4) components were finite and nonzero. A remnant evaluation
returned mass 61.8635086484 solar masses and spin norm 0.6890819745.
Input masses were 35 and 30 solar masses, aligned spins 0.1 and -0.1,
distance 400 Mpc, frequencies 20 Hz and sampling 4096 Hz.

This is a real surrogate smoke test, not an observation, new GR prediction,
independent validation of numerical relativity, or execution of the custom
nonlinear-removal waveform. The binary was not fitted to GW250114. Both source
model outputs are known-GR calculations and do not support a new-physics claim.

## Assets and Verification

[LALSuite source documentation](https://lscsoft.docs.ligo.org/lalsuite/7.26/lalsimulation/_l_a_l_sim_i_m_r_precessing_n_r_sur_8h_source.html)
identifies the required waveform data. The
[pinned Zenodo release](https://zenodo.org/records/14999310), CC-BY-4.0, supplies:

- NRSur7dq4_v1.0.h5: 17,489,768 bytes;
  MD5 ec4a0a9c6af39ad14dc91d42957144e9.
- NRSur7dq4Remnant_v1.0.h5: 130,964,640 bytes;
  MD5 150c9b577bf7c3bdbe94eeeea3646ef7.

Both match published sizes and MD5. Local SHA256 receipts are retained in
`data/raw/nonlinear-surrogate-v1/receipt.json`. The fetch enforces a 100 GiB
free-disk floor and exact size limits; no unrelated release files acquired.
Total added 148,454,408 bytes; cumulative retained sources 4,185,785,468 bytes.

The initial API probe found no exported `SimNRSur7dq4Remnant` symbol; the
documented Python `lalsimulation.nrfits.eval_nrfit` interface was used instead.
No scientific result is inferred from that API lookup failure.

Scripts: `scripts/nonlinear_surrogate_fetch.py` and
`scripts/nonlinear_surrogate_smoke.py`. Output:
`data/derived/nonlinear-ringdown-inventory-v1/surrogate_smoke.json`.
The second complete smoke execution passes exact JSON replay, including mode
hashes; separate asset verification passes. No running processes remain.

## Next

Core surrogate readiness is established. The missing pieces for the actual
repeated-waveform test are the pinned PyCBC/plugin runtime and plugin coupling
tables. Qualify those in a separate environment without modifying the existing
pilot; bound installation/download size first. A baseline NRSur smoke pass
must not be relabeled as resolution of the stochastic-likelihood issue.

For the plugin test, freeze one binary and early start, then compare repeated
unseeded evaluations, explicitly seeded evaluations, and amplitude-zero baseline
recovery. Measure physical waveform variation before contemplating a likelihood
or evidence calculation. Do not run a sampler or additional synthetic parameter
grid. Published-run HDF provenance remains a separate required check before
attributing any runtime issue to a published result. Goal remains unresolved.
