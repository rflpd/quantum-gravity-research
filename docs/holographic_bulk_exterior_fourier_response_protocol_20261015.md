# Matched exterior response control

After fine evaluator checks pass, test the actual tensor convolution on the
EXACT saved node/volume arrays of the failed exterior pilot. Do not replace
its source/angular convergence failure with a backend-agreement claim.

Use baseline, source12, azimuth12 and distance6 cases, at both observers.
Group original node indices by their exact shared depth; each job computes
Fourier orders24 and32, cutoff128, transition64, radial order36, fixedQ36.
Keep original center weights and all legacy geometry/volume values. Compare
both momentum orders at source-tensor and square level on every ring, and
after the full 16*pi*s^4*dvol lower-kernel contraction. Compare order32
integrated totals with the legacy direct-image pilot at identical nodes.

Threshold1e-3 for all relative diagnostics. The direct method's Gaussian
orders8/8 are still finite approximations: agreement is a control, not an
exact discrete identity or continuum error certificate. Keep failures.
Use all original spatial indices exactly once; reconstruct node order before
summing, verify masses/normalization, and retain inputs/checkpoints/digests.

Require only the successful FINE gates of the ring evaluator: local24,
transition96, radial48, direct64, benchmark agreement, geometry24->32.
Retain failed coarse image20/40 and geometry16->24 gates in the manifest.
The legacy pilot's physical convergence gates remain failed and unchanged.

Use up to32 workers with one numerical-library thread each. Outputs are
exclusive; no resume interface. Write the final report before failed-gate
exit. This does not perform the required higher source/angular integration,
complete exterior domain, collar tails, metric, matter or entropy calculation.
