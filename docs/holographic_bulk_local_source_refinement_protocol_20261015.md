# Post-hoc local source refinement protocol

The sealed544-checkpoint diagnostic identifies joint6/source48 versus64,
observer0/chunk05-00 as its largest tensor and contracted-term norm
discrepancy: roughly6.5% and7.0%. This was selected AFTER inspecting those
results. It does not invalidate or replace the frozen full spatial study,
and a local difference is not a known error against the continuum solution.

Test only this16-node geometry with original full source quadratures80 and96,
Fourier orders24 and32, cutoff128, transition64, radial36 and unchanged collar
normalization. Reuse sealed48/64 arrays. Do not renormalize source weights,
compress legs, fit coefficients or adopt the experimental factorization.
For all four new fields compare the first two nodes against the original
ExteriorFourierRing reference at rtol2e-12/atol2e-14. Save arrays, source mass,
normalization, per-field metadata and both reference arrays before accepting.

Report source48->64,64->80,80->96 and new Fourier24->32 comparisons with
absolute differences, denominator norms and absolute-node contracted changes.
Use the existing0.1% threshold only for explicit SAMPLE diagnostics on tensor,
square and contracted array norms, summed chunk response and absolute-node
change over chunk sum. A null denominator cannot pass. Preserve failed gates.
No uniform pointwise, whole-space, quadrature-error bound or entropy inference
follows. Passing80->96 would motivate broader tests, not immediate adoption.

Hold shared production guard/run locks in that order. Capture loaded binary
inventories before/after, bind the backend to qualification and rehash input,
reference and output files. Save immutable per-case outputs and a failure
receipt on exceptions. Output:holographic-bulk-local-source-refinement-v1.
Keep all production manifests/scripts/checkpoints unchanged.
