# Pinned Nonlinear Plugin: Runtime Results

## Result

The custom plugin now executes in `.tools/nonlinear-runtime`, built from the
author-pinned PyCBC and tgr source trees. Real waveform evaluations confirm
the early-time stochastic behavior identified in source. This is intended
behavior in upstream tests, not our discovery or a demonstrated published
inference bias.

Two separate processes used the same synthetic 35+30 solar-mass binary and
early start t0=0.001 seconds, Gaussian parent-fit draws and mass-scaled grid
6,7,8,9,10. No observed strain, detector PSD, likelihood or evidence was used.

- Seed42 evaluations agree exactly within each process and across processes.
- Amplitude-zero evaluations agree exactly despite unseeded parent draws.
- Unseeded nonzero-subtraction evaluations differ. Pairwise relative waveform
  norms versus each process's first draw range from 0.00336 to 0.02861 across
  six comparisons. These are normalized by the unwhitened baseline polarization
  norm over 122 post-start samples, not detector mismatch, SNR or significance.
  Four draws per process cannot estimate a population distribution.
- The separately reconstructed mode-sum baseline differs from the amplitude-zero
  output by 2.835796447470943e-7 in that norm. This FAILS the frozen 1e-10
  diagnostic tolerance. Both processes reproduce the discrepancy exactly.
  Precision, mode selection, mirror-mode treatment and reconstruction conventions
  must be checked before assigning a cause. Do not silently relax the tolerance.

Seeded waveform SHA256:
`7c7b2b2adce5fdba0a8963b109440c583b44232b280fe95fdb0d99d8761a7dc6`.
The random-run arrays are not expected to replay exactly; reported seeded and
zero-baseline diagnostics do. No fixed-seed evidence estimate is proposed.

## Build and Provenance

Pinned PyCBC b376d71884b8fc5fcd8e7f408fbc17a5a5d33eae built as 2.12.dev1;
tgr 93f98891ab2eb3431dcff3727116eca8eb5dc1a2 built as1.2.0. NumPy2.3.5,
SciPy1.16.3, LALSuite7.26.4. Released PyCBC2.10.0 was a dependency-bootstrap
wheel and was replaced, not used as the final custom runtime. `pip check`
passes. No other existing environment was changed.

All 1,061 PyCBC and73 plugin source blobs match pinned Git trees before build.
The first extraction rejected an example symlink. The acquisition script was
updated to validate its target remains within the build tree and verify its
link-content Git hash; no unrestricted archive extraction was used.
Generated version/build files are not represented as original source blobs.

Seven installed scientific call-path files, including the sampler callbacks,
gated model, waveform generator, conversions and plugin, match their pinned
Git blobs. Full installed package versions are recorded in
`data/derived/nonlinear-ringdown-inventory-v1/installed_runtime.json`.
Built compiled extensions are not independently rederived.

Coupling object arrays were first decoded with a restricted unpickler allowing
only ndarray/dtype reconstruction, then checked to contain finite numeric
arrays. Installed table hashes and plugin source match retained inputs before
plugin import. No blanket pickle safety claim is made.

## Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/nonlinear-runtime/bin/python scripts/nonlinear_plugin_runtime.py
.tools/nonlinear-runtime/bin/python scripts/nonlinear_runtime_receipt.py
.tools/nonlinear-runtime/bin/python -m pip check
```

Results are `plugin_runtime_20260924T143307734806Z.json` and
`plugin_runtime_20260924T143344289599Z.json` under
`data/derived/nonlinear-ringdown-inventory-v1/`.
Script `scripts/nonlinear_build_sources.py` and raw archive receipt preserve
acquisition identity. The original source-tree extraction check is a pre-build
check; generated build modifications can prevent a later byte-identical replay.

Added source archives14,374,155bytes; scientific-source total4,200,170,213bytes.
Installed runtime~652MB, build tree~100MB, below2GiB footprint cap. Package
cache and generated files are outside the scientific-source total, not ignored
for disk usage. No sampler, running job or astrophysical discovery.

## Next

Resolve the deterministic baseline discrepancy by comparing mode selection,
projection, mirror symmetry and precision at this same fixed binary. Do not
scan more binaries or broaden the tolerance. Preserve the current failure.
Then quantify whether random waveform variation matters under a declared
detector likelihood, using explicit nuisance treatment rather than assuming
unwhitened variation implies evidence bias. Actual published-run HDF provenance
must be checked before attributing the runtime behavior to published numbers.
The overarching quantum-gravity objective remains unresolved.
