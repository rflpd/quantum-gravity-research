# Finite-cutoff nonuniform join-metric variation

Use the actual cap source projected by cell integrals onto a Dirichlet
scalar box. Grid(nz,nx,ny)=(3,5,79), z in(0,2), x in(-3,3), y in(-4,4).
The join is y=0 and dy=.1, so its cell is entirely in the source-free gap.
Use source order24 and cap-transition quadrature24 for source projection.
This coarse finite-cutoff diagnostic is NOT a continuum physical response.

Vary qxx=v(z,y)=z^2 exp(-z^2)*bump(y/.6), qyy=0 in radial gauge.
Derive the scalar operator from its action, including the minimal-scalar
potential term after phi=sqrt(z)psi. Keep coordinate L2 cell variables
fixed; geometry dependence belongs in the quadratic action. Physical
boundary metric and radial unit normal remain fixed, hence the specified
source matrix is fixed for this probe.

Compute the response by conditional covariance, harmonic extension and
join Schur complement separately. Compare with full inverse differentiation
and centered inverse differences at step1e-4. Require relative errors<1e-6
and sewing identity error<1e-10. Record the error from dropping the
conditional scalar; do not assume it vanishes or impose its size as a gate.
No physical coefficient, entropy, continuum convergence or full gravity
state claim can be inferred from these finite-cutoff tests.
