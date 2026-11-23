# Tail feasibility: norm-reduction refinement

The initial v1 run is preserved with all inputs and its failed Fourier
norm replay. Fourier and inverse-transform squared norms differ by2.80e-12
relative, above the unchanged1e-12 gate. This is small absolutely but is
not silently accepted. All other seven arithmetic checks pass.

Test the hypothesis that multi-million-entry float64 reductions cause the
discrepancy. A separate v2 script accumulates each Frobenius component with
NumPy longdouble sums, for both the spectral energy and the inverse-transform
derivative energy. Frequencies, FFT, field array, domain, source and tolerance
remain unchanged. Preserve component sums and the two energies. This tests
summation accuracy, not the physical correctness of periodic norms as true
continuum bounds; they remain explicitly conditional proxies.

Use a new output directory and record both scripts, both protocols and the
failed v1 report as inputs. Do not overwrite v1 or loosen the gate. Bounds
and their numerical usefulness remain subject to the analytic tail review.
