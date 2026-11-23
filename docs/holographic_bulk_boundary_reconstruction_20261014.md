# Boundary Tensor Reconstruction: Data Requirements

## Derived reduction

At flat Euclidean boundary let delta W=int B_ij h_ij (no additional 1/2),
t=tr B, f_j=partial_i B_ij. For real Fourier q!=0, k=|q|,
n=q/k, m=(-n_y,n_x), every symmetric metric perturbation decomposes as

    h = 2 sigma I + i(q v^T+v q^T)
    hLL = n.h.n
    sigma = (tr h-hLL)/2
    v = [h.n-n(hLL/2+sigma)]/(i k).

The full response is uniquely reconstructed from the FULL functions t,f:

    B = (t-fL/(i k)) mm + fL/(i k) nn
        + fT/(i k) (nm+mn),
    fL=n.f, fT=m.f.

Thus a separate nonzero-momentum transverse-traceless boundary tensor
component is absent in two Euclidean dimensions. This is not a statement
about the bulk TT inverse. Weyl response is 2 int sigma t, while the
diffeomorphism response is -2 int v.f. Fourier pairings use opposite
momenta; off-diagonal tensor contractions include both ij entries.

For a diffeomorphism-covariant W with fixed scalar external J,chi in its
metric derivative, joint Lie variation gives

    f_j = (W_J partial_j J + W_chi partial_j chi)/2
          + other regulator/embedding source terms.

The products are convolutions in Fourier space. Embeddings require their
actual transformation laws, not a presumed scalar law. A fixed density
source is different. Reference subtraction must supply its own consistent
metric AND source derivatives. The candidate linear curvature reference
in the prior report does not by itself establish such a functional.

At q=0, trace does not determine the two constant traceless components;
integrated Ward balance requires f(0)=0 absent boundary flux. Near q=0
division by k must meet decay and regularity conditions. Affine coordinate
transformations need not be admissible. Pointwise algebra is not a proof
of global reconstruction or of a regular Euclidean bulk solution.

## Actual-source information audit

`holographic_bulk_nonuniform_source_contraction.setup` explicitly discards
the x-center returned by source_grid. This is valid for its y-only probe,
not a full boundary calculation. One Gaussian sigma(y) gives just
2 int dy sigma(y) int dx t(x,y). Even all y-only probes would determine
only q_x=0, not the full trace. Do not call the current value a trace field.

Added `source_transform` in `scripts/holographic_bulk_boundary_reconstruction.py`:

    Jhat(Qx,Qy) = 2 sum_b w_b exp(-i Qx x_b) cos(Qy |y_b|).

This is the actual reflected two-cap source quadrature, not a fitted source.
For source order48 the real values are:

| Q | Jhat |
| --- | --- |
| (0,0) | .06356570836879079 |
| (.5,0) | .06055914999916629 |
| (1,.7) | .012599605002612157 |
| (2,1) | -.009054671486066038 |
| (4,2) | .009438967443418435 |
| (4,0) | -.010815506916302989 |

For (4,0), order32 gives -.010819344308687313: the 3.8374e-6 absolute
difference is retained, not presented as a certified error. Source Fourier
values need not be positive, even though the source itself is positive.
The imaginary roundoff is <=1.3e-17 in these rows. Translation invariance
of background kernels does not imply translation invariance of this source.

For chi=1 the preparation operator H J H has Fourier kernel
exp[-a(|p|^2+|k|^2)] Jhat(p-k), with standard Fourier normalization.
The actual chi(y) multiplies on both outer legs and convolves y momenta;
it does not remove the x-transfer dependence. Retain this information in
the forthcoming two-dimensional Weyl response, rather than substituting
the x-marginal used by the previous probe.

## Tests and review

Four tests passed: 100 seeded complex symmetric metric/tensor recoveries,
Fourier reality and zero-mode rejection, explicit trace-only ambiguity,
and actual-source conjugation/mass bound/refinement/nontrivial x phase.
These validate algebra and source quadrature checks, NOT a physical Ward
identity for the uncompleted renormalized preparation. No failures occurred.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m pytest -q tests/test_holographic_bulk_boundary_reconstruction.py

Internal agent reviewer Einstein independently confirmed factors, signs,
zero-mode caveats and the insufficiency of the y-only measurement. They
specifically warned against promoting the linear reference alternative to
a covariant functional or setting the fixed-source diffeomorphism response
to zero. This is internal review, not external physics validation.

## Next computation

Compute the full two-dimensional Weyl trace kernel using retained x-transfer
and the existing finite-smear covariance transport. Derive W_J,W_chi and
embedding/reference partners under the SAME prescription. Reconstruct
nonzero-mode B only when both datasets exist; separately fix zero-mode
and infrared admissibility before the accepted bulk trace+TT solve.
Do not substitute a one-dimensional marginal or a guessed Ward force.
The full entropy/state/modular/matter objective remains active.
Previous and current goal turns: progress. No live owned jobs remain.
