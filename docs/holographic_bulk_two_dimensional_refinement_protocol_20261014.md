# Two-Dimensional Refinement Protocol

Baseline is stored source12,size257,length10,time16,epsilon=.005,2D probe.
Independently vary source order to16, time order to24, and domain length
to15 with size385 (approximately fixed spacing). Three process workers,
one BLAS/OMP thread each; bounded memory, no duplicated nested threading.

Compare heat, covariance, curvature-reference, identity W1 and alternative
curvature W1 separately. Require EACH relative change <1e-3, retaining
the earlier preliminary target but applying it also to individual terms.
Write all evidence before failing. No failure is repaired by weakening gates.
Store baseline and input hashes. Earlier production inputs remain frozen.

Passing compares these configurations only; it does not certify continuum,
infinite-volume, radial-limit or renormalized physical-state errors. The
mask still requires spatial convergence scrutiny. A full trace field,
Ward partners, physical reference and gravitational inverse remain missing.
