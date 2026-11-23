# Local Quantum Ward Protocol

Use the existing actual source at source order8, both caps, compact normal
weight epsilon.04,R.4, minimal mass squared-.75, heat width.16. Evaluate
three-dimensional covariant scalar stress at z=.03,.16,.28 on odd periodic
spatial grids129/257, length10. Source order8 is for conservation identity
testing, NOT a converged physical amplitude claim. Retain coarse failures.

For each source, psi=IFFT(P FFT(chi H delta_b)), phi=sqrt(z)psi.
Compute every stress component from first field derivatives with coefficient
-sqrt(2) times source weight. Independently contract preparation densities
A=2sqrt(2pi)w' sum_b weight_b f_b (psi_z+psi/(2z),psi_x,psi_y).
The previously derived vertex predicts div Tprep=+sqrt(2)z^5 A/2.
Compute bulk divergence from finite differences of the actual stress in z
(steps1e-5/5e-6), spectral derivatives in x,y and AdS connection terms:

    div T^z=z^4(partial_z Tzz+partial_i Tiz)+z^3(Txx+Tyy)
    div T^i=z^4(partial_z Tzi+partial_j Tji)-z^3 Tzi.

For each component, normalize the maximum absolute residual over the grid
by the larger maximum of the bulk/preparation terms; do not divide locally
by symmetry zeros. Require fine-grid residual<1e-3 in each component at
each sampled depth and step. This is a torus calculation with product
aliasing possible; convergence is necessary and not an infinite-domain
proof. Radial tail integration of the actual K, state matching, gravity,
renormalization and entropy are still separate required tasks.
