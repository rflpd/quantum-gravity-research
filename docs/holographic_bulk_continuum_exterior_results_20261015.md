# Nonperiodic Exterior Stress: Refinement, Decay and Overlap

## What was implemented

Implemented the exact compact-normal two-image representation for z>R,
convolved with the actual Gaussian heat kernel and cap INSIDE the source
integral. Both reflected caps and the original source weights are included.
No Fourier zero mode is removed and no periodic images are added.
Coordinate derivatives give the same minimally coupled scalar stress with
m^2=-3/4 and connected coefficient -sqrt(2); S is computed separately.
This implements the exterior route in holographic_bulk_continuum_tail_next_20261015.md.

Fixed epsilon=.04,R=.4,ell=.16. Baseline source16, x-Hermite12, y-Legendre16
per subinterval, radial16 per half-collar. The y Gaussian is truncated only
at standardized +/-10 with an explicit per-leg omitted-tail bound; split
at both cap joins and at -5,0,5 to resolve Gaussian mass. Radial w is the
same normalized C2 compact weight, split at R/2.

An initial calibration showed that an UNSPLIT16-node Legendre integral on
[-10,10] misses standard-normal mass by9.80897133564e-3. Additional Gaussian
subintervals corrected this before production. The uncapped-mass regression
test now checks absolute accuracy1e-12. This was a quadrature issue, not a
change in the physical regulator or a fitted normalization.

## Actual-source accuracy checks

At (.8,.3,.4),(2,0,0),(8,0,0), tensor refinements use full Frobenius norms:

| Refinement | Maximum relative tensor change |
|---|---:|
| Source16 to24 | 7.94051e-5 |
| x heat12 to20 | 1.36519e-11 |
| y heat16 to24 per segment | 5.15673e-10 |
| Radial16 to24 per half-collar | 2.42963e-15 |

All pass1e-3. Tensor reflection agrees2.82144e-16. A later explicit check
of S, absent from the first runner's gates, gives changes6.64571e-5,
1.35315e-13,2.82967e-10,1.16522e-15 for the same refinements, all passing.
This addresses the independent review's concern about ungated S in the
initial runner. It is a parent supplement, not a reviewer production run.

Per-leg omitted y-tail bounds at the shallowest point are3.399e-23 for the
field and4.036e-22 for the coordinate-gradient norm. They are NOT complete
stress or quadrature error bounds. Small tensor components are not separately
certified by Frobenius-norm comparisons. No uniform whole-space error bound
or regulator-removal estimate has been obtained.

## Retained far-field failure and extension

For mass m_b=integral f_b, the independently derived fixed-axis coefficient is

    z^5 T_ab -> -sqrt(2)/(2pi) sum_b weight_b m_b^2 diag(3/2,-3/4,-3/4).

The target uses known cap masses, not a fit to the stress data. It shares
source/cap quadratures with the calculation, so its check alone cannot
detect errors common to those quadratures. Separate refinements above remain
necessary. Relative deviations from this coefficient are:

| z | Relative deviation |
|---|---:|
| 8 | .449247 |
| 16 | .139772 |
| 32 | .0370805 |
| 64 | .00941181 |
| 128 | .00236194 |

The original depth32<1% criterion FAILED and remains in its report, which
exited1 after saving all18 cases. The deeper supplement passes the same
1% endpoint threshold at128, with decreasing error. This demonstrates
the expected decaying exterior behavior at sampled points, unlike the
periodic constant-mode artifact; it is not a global L2 numerical bound.

## Overlap with the periodic representation

A separable Fourier point-evaluation routine was independently checked
against the original full-grid stress at a small matched configuration.
Then compare its value at(.8,.3,.4) to the nonperiodic source, retaining
identical spacing10/257 while extending aligned boxes:

| Box length | Relative tensor difference from nonperiodic value |
|---|---:|
| 10 | .0873358 |
| 20.0389 | .0103151 |
| 30 | .00315188 |
| 40.0389 | .00141190 |
| 50 | .000805079 |

The size30 overlap gate FAILED; the first supplement exited1 and remains
unchanged. The final size50 comparison passes1e-3, with monotonic decrease.
No power law, constant-mode subtraction or extrapolated coefficient was
fitted. This is one finite-depth overlap check, not a certification of
the original periodic implementation at arbitrary depth or all positions.

## Independent review and tests

holographic_bulk_continuum_exterior_independent_review_20261015.md accepts
the exterior kernel, half-image factors, cap placement, reflection, minimal
stress, asymptote and per-leg omitted-tail bounds. It independently ran the
three targeted tests and small convention checks, not the production jobs.
Its caveats about shared quadratures, small components and whole-plane/
interior errors remain. The older TT review hash was unchanged. Reviewer
is closed; this is independent agent review, not external publication review.

Twenty-one focused tests pass across the exterior/overlap and prior source,
trace and interior-variation modules. No entire historical-suite pass is
asserted; original unrelated failures remain.

## Reproduction and next task

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_continuum_exterior_run.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_continuum_exterior_supplement.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_continuum_exterior_box_refine.py

Exclusive output directories preserve earlier evidence. Replays require
a separate workspace with these outputs absent. Input hashes7/3/4 match
for the three reports; this is integrity verification, not full replay.

Report SHA256 values:

    continuum-exterior-v1:
    0c7cd8f0bb47e5219384323df1ff83300e7edc89f11a8bd8ab48a69471dd43e9
    continuum-exterior-supplement-v1:
    17b88b08b9f8d5dc6ae1e9f0e0a94a3a4f3819c2709e44fc4052839a1bfc6607
    continuum-exterior-box-v1:
    bd68b1a21db072919b6a6fb7de2a842d4b6ee07f978d336215967eacd2ed1517
    independent review:
    6493d232c4e7c3e8132c7a8fc3a9b9b900d75adda06ffb2bf58667a796832f88

Next obtain a consistent nonperiodic collar-interior source, retaining
the inhomogeneous scalar equation and preparation stress. Do not simply
continue the exterior image-jet formula through its singular support or
hard-splice two tensors while ignoring conservation. Then evaluate the
complete regular TT kernel on the total source and add the physical trace
once, using the reviewed Hilbert-space projection shortcut. The full
metric, selected modular surface, matter/counterterms and unfitted entropy
sum remain required. Previous/current turns progress; all owned jobs
terminal; full objective ACTIVE. No novelty or unification claim.
