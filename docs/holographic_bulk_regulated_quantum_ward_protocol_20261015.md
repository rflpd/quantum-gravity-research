# Actual-Source Radial Quantum Ward Projection

Use the same compact radial normal operator and geodesic extension,
epsilon=.04,R=.4,ell=.16, minimal mass squared=-.75. Both reflected caps
are included in the actual positive source spectral measure. This is a
spatially integrated radial equation, NOT pointwise/full tensor conservation.

Dirichlet flat-psi Green function G_k(z,s)=(exp(-k|z-s|)-exp(-k(z+s)))/(2k)
gives P(z,k)=<psi O_w>=-sqrt(2pi) integral w'(s)G_k(z,s)ds. Split radial
quadrature at s=z and the cutoff join. Evaluate Pz by differentiating G;
do not impose the inhomogeneous equation as the measured Pzz.

The scalar field leg is Lphi=sqrt(z)P f_b. The connected minimal-stress
coefficient is -sqrt(2)sum_b w_b T[Lphi_b] (lambda stripped). Compute
integrated covariant Tzz and Txx+Tyy from P,Pz. Its radial contravariant
divergence is z^4 partial_z Tzz+z^3(Txx+Tyy); use central finite differences
at steps1e-5/5e-6 for the measured stress derivative.

Independently Wick-contract Ar=2sqrt(2pi)w' sum_b w_b f_b(psi_z+psi/(2z)).
The previously tested geodesic vertex gives preparation divergence
sqrt(2) z^5 Ar/2, including its sign. Compare the sum at z=.03,.08,.16,.28,
relative target1e-3 at each point. Do not define scalar divergence from the
desired cancellation. Test the propagator PDE and recovery of the earlier
compact normal covariance independently.

Use radial orders24/36 and source16/grid769/transverse64 initially, retain
all failures. Source/spatial/transverse/domain refinement remains separate
from this conservation identity. A passing projection does not qualify
the complete stress/domain for the gravitational inverse or full entropy.
