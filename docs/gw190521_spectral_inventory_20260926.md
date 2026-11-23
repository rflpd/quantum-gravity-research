# GW190521 Spectral Reuse Gate

Previous goal turn: progress (independent predicted-response comparison).
This batch pins actual event configurations. GW190521 is a candidate for
qualification, not a selected discovery or a confirmed independent 330 detection
in our analysis. No event posterior or strain has yet been acquired this batch.

## Retained Inputs

[Author release](https://github.com/gwastro/BH-Spectroscopy-GW190521)
at commit `366e91b8eb90f62bf128386739e36f206da78592`.
Retained commit/tree metadata, README, and three 06MS configurations: agnostic,
Kerr 220/330, and non-GR 220/330. Total 79,205 bytes. SHA256 and upstream Git
blob hashes verified on acquisition; offline SHA256/configuration replay passes.
Configuration parsing disables interpolation; no upstream expressions executed.

## Configuration Findings

These findings concern the pinned files, not verified runtime behavior:

- Agnostic uses TdQNMfromFreqTau and arbitrary harmonics. Its frequency bands
  are 15-50, 50-80, 80-256 Hz; damping-time priors are uniform over 1-100 ms.
  The labels 110/220/310 are not sufficient to assign physical 210/220/330
  modes. That assignment and the extra low-frequency component need inspection.
- Kerr uses mass/spin with TdQNMfromFinalMassSpin. Such a posterior cannot be
  relabeled as four independently measured spectral coordinates.
- Non-GR adds delta_f330 and delta_tau330, with respective ranges [-.3,.3]
  and [-.9,3], plus a frequency-above-75-Hz constraint. It is potentially a
  four-coordinate spectral parameterization, but reusing it requires an
  invertible map, transformed extraction prior and compatible nuisance model.
  Effective Kerr-reference mass/spin must not be identified with physical
  EdGB mass/spin without that map.
- All three fix sky coordinates and use gated_gaussian_margpol, common strain
  product names and a 2048 Hz sample rate. Agnostic and Kerr gates end at
  tref+0.006; non-GR ends at tref+0.007 despite its 06MS filename and .006
  toffset. Its tc transform is gate_end-.001. The runtime meaning of these
  separate variables needs tracing before declaring any inconsistency or bug.
- The lmns strings use 221/331; do not assume those final digits mean the
  overtone index. The waveform API convention remains to be inspected.

Local original frame paths require mapping to public products before execution.
These are not ready-to-run local configurations.

## Alternative Interpretation

[Siegel et al. release](https://zenodo.org/records/8169824) provides alternative
mode models, timing/sky distributions, and comparison fits. Its 220/330 archive
is about 8.2 GB, whereas configurations are only about 2.4 kB. This page was
browser-reviewed, not locally archived. Different analyses of the same event
are methodological crosschecks, never independent astrophysical observations.

## Next Bounded Data Work

Acquire the pinned agnostic 06MS HDF (16,905,579 bytes) and non-GR 06MS HDF
(10,966,954 bytes), capped at 32 MiB combined payload. Verify Git blobs and
SHA256; inspect HDF metadata, actual stored configuration, parameter columns,
sample weights, timing and priors without running sampler code. No bulk clone
or multi-GB alternative archive is needed for this decision.

Then decide whether posterior-to-likelihood reuse is justified. Missing support,
mode ambiguity, or incompatible nuisance integration must not be concealed by
a narrow fit. A 330-identification claim still needs competing-mode and
sky/start-time controls. Theory-domain and METRICS convergence gates stay open.

Reproduce inventory:

    .venv/bin/python scripts/gw190521_spectral_inventory.py

Artifacts: `data/raw/gw190521-spectral-inventory-v1/`.
All jobs terminal; no new physics; broad goal remains active.
