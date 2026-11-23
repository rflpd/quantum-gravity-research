# Mean-field preflight failure: resolution diagnosis

2026-10-24. Preserve the failed first preflight unchanged. Its field gate
passed, but L32 mode-block imaginary leakage reached1.02e-8 despite a
global Fourier conjugacy defect4.34e-16; L48 did not show this defect.
The inside-collar discrepancy about0.456% barely changes with box size.
No integrated response was launched.

Two independent diagnostic questions are fixed here. First compare direct
original-source Fourier point sums (no mode rotation) at both existing
points and periods32/48, with x mesh1/16 and y meshes1/16,1/32,1/64,1/128.
Use the original source8 and radial/kernel/cap orders, explicitly removing
Nyquist lines. Keep the same nonperiodic reference from the failed receipt.
This isolates y-frequency truncation at fixed physical box, plus box
variation at each cutoff. All16 cases are retained; no target fit or gate
relaxation. The proposed stricter field criterion for a future grid is
relative discrepancy below1e-3 at both points and both boxes. This is
still a sampled diagnostic, not a continuum error certificate.

Second, apply the discrete Hermitian projection (F+conjugate(F_-p))/2 to
the existing L32 Fourier mode arrays in memory only. Record its global
relative change and every mode's relative change and norm. Re-evaluate
the two point fields and the existing per-mode-block reality check.
Require global correction below1e-12 and imaginary leakage below1e-10;
do not claim small relative errors for nearly null individual modes.
The spatial stress change should be below1e-10 relative. The source
representation is real; this projection corrects a floating symmetry
defect rather than discarding modes or changing the source convention.

Write exclusively to holographic-bulk-mean-resolution-v1 under
data/derived, including hashes, all failed/refined values and limitations.
The old script/packs remain frozen. A future rectangular-grid implementation
must be separately frozen and pass its own preflight before integration.
