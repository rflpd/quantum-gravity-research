# Exterior Fourier ring controls

The previous goal turn completed an exterior pilot that failed source and
angular convergence. Before scaling it up, qualify a candidate acceleration
at paired points sharing a depth. This does not narrow the entropy goal or
replace the original source/state. No source compression or periodic box.

The constructor reuses original source centers, weights and capped Fourier
amplitudes. For s>R, transform exactly the same finite radial image measure
as the direct method, with denominator Q36 retained even for radial order48.
P=N/2 sum_r w_r[exp(-p(s-r))+exp(-p(s+r))], P_s=-pP.
Positive k/q pairing is a real reformulation of the symmetric quadrature;
each leg is squared before summing original weights. Fourier inversion and
direct finite Gaussian/cap quadrature are different approximations to the
continuous boundary legs, not exact finite-quadrature identities.

Initial unit checks found a near-boundary mismatch4.86e-4 with image20/28,
above threshold1e-4. Diagnostic refinement gave mismatch1.209e-4 at40/48
and3.840e-5 at64/80, while Fourier changes were about2.8e-9. The unit-test
reference at s=.401 was refined to64/80 without relaxing its1e-4 threshold.
The control run retains all three direct settings, including failed gates.
Single-point methods now explicitly use the new exterior multiplier, fixing
an inherited-interface inconsistency identified in independent review.

Control stages:

1. At source2,s=.401,two planar points, vary Fourier order16/24, q cutoff
   128/256, transition64/96, radial36/48 and direct Gaussian20/28,40/48,64/80.
   Record all tensors/squares, differences and original masses. Fix the local
   comparison threshold at1e-4; keep coarse failures visible.
2. At source8,s=.8,four planar points, compare Fourier16/cut128 with direct
   image12/16 and20/28. Time setup and evaluation separately using one library
   thread. One timing sample is not a general solver-speed benchmark.
3. At both actual observers, generate the distance6 pilot geometry with
   radial4,polar4,azimuth8 and inspect EVERY distinct-depth ring. Compare
   Fourier orders16,24,32 at cutoff128. Fix the tensor/square relative
   threshold at1e-3, recording absolute differences and reference norms too.
   This checks far-lateral and deep geometries, not just favorable local ones.

Fixed panel widths can fail for large lateral phases; increasing cutoff
alone does not fix that. Large source depth also needs low-momentum
resolution. A local passing result cannot qualify all exterior integration
nodes. Failed geometry controls must prevent unqualified production use.
Any adaptive panels or direct-image fallback need their own checks; do not
declare the tail bound to cover quadrature aliasing.

Exclusive output directory and immutable input/checkpoint hashes preserve
the controls. The final report is written before a failed-gate exit. These
checks do not calculate the exterior response or complete the metric,
state dictionary, modular volume/surface, matter or entropy ledger.
