# Separate refinement after the preserved source-inversion failure

The input-only diagnostic found two numerical issues. At panelorder8,
increasing the y cutoff leaves a quadrature floor. At orders12,16,24,
cutoff128 still gives product error9.753e-4 and cutoff256 gives3.177e-5.
Cutoff512 with orders16 or24 resolves each y factor to3.172e-7 of its
Gaussian peak; the product error is3.161e-7. The x factor at order12 is
already within1.621e-14. These are the declared sampled input checks.

The original regulated-coincidence-v1 failure and all thresholds remain
unchanged. Run a separate v2 with k-panelorder12, q-cutoff512 and
q-panelorders16/24 for the original coarse/fine sourceorders8/12 and
tailorders24/36. Keep normal radialorder36, cap-transition64, all points,
splits, tensor formulas and all8original report gates unchanged.
The anisotropic orders use the independently measured x/y resolution;
they do not change the source functional or physical regulators.

Record full v2 receipts and hashes, and compare source amplitudes to the
original failed run. Passing an input inversion does not certify bulk
quadrature, source integration, a global metric or regulator removal.
The mixed source/angle/quadrature changes remain descriptive comparisons,
not an isolated source error estimate. Preserve every original failure.
