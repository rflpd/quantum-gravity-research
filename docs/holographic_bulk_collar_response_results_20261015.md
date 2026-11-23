# First nonperiodic collar contribution to the G2 response

## Construction and limits

This milestone advances from source checks to an actual contribution to
the gravitational response, but is NOT the complete metric. The integration
domain is source s in (0,.4), X,Y in [-2,2]. Observations are (.8,.3,.4)
and (1,0,0), so there is no coincidence inside this particular contribution.
The exterior scalar stress and omitted spatial tails remain required.
No windowed source is substituted for the full physical conserved source:
this is explicitly a partial integral of the intended full response.

holographic_bulk_euclidean_kernel.py retains all five invariant structures,
including the accepted trace-reconstructed g2=4g5-3g4 and full scalar
projector contribution. Geometry uses covariant distance gradients and the
parallel bitensor. The closed coefficients use long double, with the
60-digit hypergeometric reference for x<1.01 or x>100, x=(1+cosh d)/2.
This is a tested numerical strategy, not a uniform floating-point bound.
Exact coincidence is rejected; it must be integrated, not point-evaluated.

The contraction helper does NOT raise the source or include volume factors.
For the covariant total source returned by the plane evaluator:

    hTT_ab/G = 16*pi integral ds dX dY s G2_ab;cd Ttotal_cd,
    psi_extra/G = -integral ds dX dY s^-3 (4*pi*G3) F,
    F = C/2 + s^2 Tprep_zz.

The single factor s is source raising s^4 times volume s^-3. The trace
helper returns 4*pi*G3 already, so no extra4*pi is introduced there.
Physical h also requires 2(-pi G S+psi_extra)g; this runner does not assemble
that complete conformal metric. A tracefree kernel output is not proof of
the Einstein equation or completeness of the response.

## Plane batching and real pairing

holographic_bulk_continuum_plane.py batches source indices and Cartesian
observation planes. Each radial kernel/moment set is computed once per
plane. The scalar and preparation expressions agree with existing point
evaluators at identical finite quadratures, including the cap transition,
gap and zero preparation extension beyond R. No Fourier box is introduced.

holographic_bulk_continuum_plane_real.py is an independently checked faster
representation. Since the operator is even in kx and ky, the symmetric
quadrature can be paired exactly:

    C(k>0) = wk/pi exp(-ell^2 k^2/2) cos(k(x-bx)),
    D(q>0) = wq/pi Re[Fy_b(q) exp(i q y)].

x derivatives differentiate the cosine (including its minus-sine first
derivative); y derivatives take Re[(i q)^a Fy exp(i q y)]. The matrices
then use only positive momenta and real arithmetic. This does not delete
physical modes, alter the source, or claim continuum accuracy beyond the
original quadrature. The full complex evaluator remains frozen as a
reference, rather than being overwritten while its production run executes.

## Independent review and tests

Zeno the 2nd, 01a13e61-c5ac-7da1-8f9d-b62691b87824, independently reviewed
the kernel, complex plane and first runner. Its report is
holographic_bulk_collar_response_review_20261015.md. It found no algebraic
discrepancies and ran three then-current tests plus small reference-leg,
endpoint/batch and scalar-Green checks. It did not rerun production or
review the later real-plane implementation. Reviewer CLOSED.

Parent kernel tests also check exchange reciprocity and finite-difference
observation divergence. Additional tests compare real and complex planes.
These validate implementation consistency; source/momentum quadrature and
global error remain separate issues.

## Exterior coincidence route

holographic_bulk_exterior_geodesic.py prepares the missing exterior
integration using observer-centered H3 polar coordinates:

    denominator = cosh r - mu sinh r,
    s = z_obs / denominator,
    rho = z_obs sinh r sqrt(1-mu^2) / denominator,
    dvol = sinh(r)^2 dr dmu dphi,
    mu > max(-1, (cosh r-z_obs/R)/sinh r).

The radial partition includes r=log(z_obs/R), where the sphere starts
intersecting s=R. An exponential expression avoids cancellation in the
denominator. Gauss nodes avoid r=0; the radial volume factor makes the
complete G2~1/r coincidence integrable. This is a numerical route, not
yet a computed exterior response or a tail estimate. Tests check full
small-ball volume and radial invariant integral, clipped-ball volume and
s>R support. No isolated differentiated-kernel contacts are dropped.

## Production record

All84 slices completed:40 complex-plane slices and44 real-plane slices,
eight processes per runner with one BLAS thread each. Both production
reports exit1 and preserve their failed refinement gates. Do not describe
the response amplitude as converged or scientifically established.

Spatial Gauss-Legendre panels were x=(-2,-.5,0,.5,2) and
y=(-2,-GAP,-GAP/2,0,GAP/2,GAP,2). Radial panels=(0,.02,.08,.2,.4).
The entries below are maximum relative changes across the two observations:

| Comparison | Tensor norm | psi_extra | Outcome at1e-3 |
|---|---:|---:|---|
| spatial order4->6, radial3 | .648759 | .0470297 | both fail |
| radial order3->4, spatial4 | .00161944 | .00153498 | both fail |
| spatial order6->10, radial3 | .292754 | .00570057 | both fail |
| radial order3->5, spatial10 | .000845736 | .00167189 | tensor pass, trace fail |

Kernel trace residual1.95007e-14 passes its1e-9 diagnostic. It cannot rescue
failed integral convergence. No tolerance was loosened. Source16/cutoff384
are fixed across these integrations; neither source nor momentum accuracy
is certified throughout this spatial domain by these comparisons.

For location of the raw data only, the finest current partial collar
TENSOR DIAGONALS hTT/G are (-.00211958,-.000952561,.00307214) at(.8,.3,.4),
and (-.000883430,-.000855921,.00173935) at(1,0,0).
The corresponding partial psi_extra/G values are -.000332120 and
-.000220682. These are unconverged numerical estimates, not predictions
or fitted coefficients. Off-diagonal entries and all raw slices are in
the reports. Do not compare these partial amplitudes to the frozen entropy
target as though the missing metric/entropy ledger were complete.

The matched order6/radial3 complex and real production totals agree to
relative tensor1.28248e-15 and zero reported trace difference. This supports
the positive-momentum optimization, not continuum or physical convergence.

## Performance follow-up

The high-precision hyp2f1 fallback was costly. The separate elementary
implementation holographic_bulk_euclidean_closed_precision.py evaluates
the same closed g using60-digit arithmetic and differentiates that closed
form. Seven test arguments span1+1e-9 through1e6; coefficients agree with
the hypergeometric reference to the1e-12 norm criterion. A30-argument timing
comparison near x=100 reports1.29329s vs.0378029s (34.21x) and zero difference
after conversion to float. This is one local timing, not a universal speed
claim. The new fallback was NOT used in either production report.

An in-memory layout benchmark also found real views of complex arrays
slower than contiguous real arrays: .0286812s vs.00671961s for one synthetic
batched multiply (4.27x), max absolute output difference1.85e-13. This is
only diagnostic evidence, not a benchmark of the entire plane solver.
The active/frozen implementations were not changed mid-run. A subsequent
implementation should test contiguous real derivative arrays and the
elementary fallback before repeating expensive refinements.

## Provenance and reproduction

Seventeen focused tests passed: a16-test grouped run plus the new elementary
coefficient test. No entire historical-suite pass is asserted. The reviewer
did not review the later real-plane, elementary-fallback or geodesic modules;
those have parent tests only.

Reports under data/derived, with SHA256:

    holographic-bulk-collar-response-v1/report.json
    5a4bf76f038dcee54552310f5ccb50fe2428ef3377d3cdf287f91e42f1ca1f91
    holographic-bulk-collar-response-refine-v1/report.json
    b0c14b147c152dd65b2a0aaa5b273c569ce3535fb6c2118a9dd8a51011e2d66d
    holographic-bulk-collar-response-compare-v1/report.json
    8dbd42baba1c3d4be50dfc3733851f8bf102c8de161606677334199395ab4ce0

Input hashes13/7/7 verified against the current files, not a full replay.
Independent review SHA256:
54180dedc50b6a21ca14f08f8a13f328658cb4168aaf00a825cdee73604898c6.

Reproduce in a separate workspace with each output directory absent:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_collar_response_run.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_collar_response_refine.py
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_collar_response_compare.py

The first two commands should exit1 after saving reports; run the third
independently, not through shell success chaining. Comparison gates pass.

## Next decision

The new evidence changes the immediate priority: resolve spatial integration
before treating any response amplitude as meaningful. Use smaller composite
panels at the heat/source variation scale, record absolute contribution
scales as well as signed totals, and refine radial quadrature for the trace.
Retain the original failed broad-panel reports. If direct preparation
derivatives remain costly or cancellation-sensitive, test integration by
parts onto the smooth separated kernel, WITH all finite-box face terms;
do not silently use whole-space boundary cancellation on a truncated box.
Then enlarge the spatial domain with momentum-resolution checks at the new
coordinates and compute the exterior scalar TT contribution using the
tested observer-centered quadrature plus an explicit tail study.

No full metric, Einstein residual, modular surface, matter correction or
unfitted entropy sum has been completed here. No novelty, empirical discovery
or unification claim. Prior/current turns progress: the current turn produces
actual response contributions and a concrete failed convergence diagnosis.
All owned processes terminal; reviewer closed; full goal ACTIVE.
