# Baseline Residual Attributed to Mirror-Mode Reconstruction

## Fixed-Binary Result

The previously measured 2.835796447470943e-7 zero-subtraction residual is
accounted for by the plugin's negative-(4,4) reconstruction. No parameter
scan, tolerance relaxation, source modification or new acquisition occurred.

The plugin uses the conjugate of h44 for its negative-m counterpart. Our
original independent projection used the returned h4,-4 directly. Holding
all other modes and harmonic weights fixed gives the predicted difference

```text
delta_h = (conjugate(h44) - h4,-4) * spin_weighted_Y(4,-4).
```

Over the original 122 post-start samples, normalized by the same baseline
polarization norm:

| Check | Relative norm |
| --- | ---: |
| Original full-mode baseline discrepancy | 2.835796447470943e-7 |
| Predicted mirror-mode contribution | 2.835796447554524e-7 |
| Residual after that contribution | 1.895650205039649e-16 |
| Plugin versus mirror-reconstructed baseline | 1.795334503061620e-16 |
| Explicit versus default mode-selection change | 0 |

Both mode-selection variants use complex128 arrays. The algebraic identity
between the two reconstructed baselines holds to 7.13e-17 in this norm.
Thus an implicit single-precision array or selected-mode difference is not
needed to explain this particular mismatch. This does NOT establish the
underlying cause of imperfect symmetry in the surrogate's returned modes.

The original 1e-10 baseline gate remains failed. The mirror-aware diagnostic
is a separate successful attribution, not a rewritten baseline requirement.
The plugin's reconstructed GR baseline and the original full surrogate
projection are distinguishable at that strict tolerance. No detector noise
weighting, likelihood change or published-result bias was calculated.

## Interpretation and Boundaries

This is an implementation convention in a known-GR model, not new physics.
It is separate from the confirmed random parent-amplitude behavior. An
aligned-spin test does not validate conjugate reconstruction for arbitrary
precessing configurations. Do not extrapolate this small residual to the
actual event posterior or silently assume it is negligible in inference.

For a paired stochasticity test, the deterministic baseline must be declared
consistently and any full-surrogate replacement separately identified. A
seed controls repeatability but still does not integrate nuisance uncertainty.
The published-run metadata gap remains: repository configs and current pinned
code have not yet been tied to the exact released production HDF contents.

## Reproduction and Next Action

Script: `scripts/nonlinear_baseline_diagnostic.py`.
Artifact: `data/derived/nonlinear-ringdown-inventory-v1/baseline_diagnostic.json`.
The artifact includes the original result-file SHA256 and both diagnostic
variants. No original results or upstream sources were changed.
The second execution passes exact JSON replay. Both diagnostic runs completed;
no process remains running.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/nonlinear-runtime/bin/python scripts/nonlinear_baseline_diagnostic.py
```

Next inspect one pinned released early-time HDF file's stored configuration,
version metadata and sampling variables, without searching posterior values
for significance. Use the existing repository tree to select the amplitude
test at the already chosen early time, cap acquisition at100MiB, and verify
the Git blob hash. Establish whether the measured runtime behavior applies
to that release before a likelihood-sensitivity experiment. No multi-file
posterior collection or new sampler is justified yet.

Scientific-source total unchanged4,200,170,213bytes. Goal unresolved; no
new-physics finding and no production inference.
