# Parent challenge of the fixed-background sewing insertion

2026-10-28. Reviewed the complete agent argument at SHA256
`ec6103ae92b3355c0f9d185c8f3449a50f748292e01042ad2fdd0c9617962873`,
plus IR2--5 of the compact-fold domain review, CS1--2, NQ1--4/12--13,
and the endpoint source/placement results. This is an internal challenge,
not external peer review or a physical replica-construction theorem.

Accept S1--5 in the stated FIXED optical-background and original
positive-sheet coordinate scope. The covariance follows from its
periodicity and unit derivative jump. Its n derivative differentiates
the normalized Bose factor, so it includes the thermal partition
subtraction. At small omega the resulting multiplier is O(omega^-2),
which is not a bounded global L2 multiplier. The explicit Dirichlet
spectral kernel supplies O(omega^2) locally, so the claimed original
source form is nevertheless finite. This distinction is essential.

IR5's original observation compact was interior, but its proof uses the
smooth explicit cosh-distance formula and Legendre function on a compact
interval containing1. That proof also applies to the CLOSED rectangle
used here: odd reflection extends smoothly across v=0. There is no
distance-function singularity at coincidence and no new zero mode.
Schur's bound on the finite-area rectangle controls the low-frequency
bilinear operator. Its omitted band is O(mu). At high frequency the
source angle gap gives exponential multiplier decay, uniformly for n
near1. Angular Cauchy--Schwarz then gives S4 from the established I0.
This does not assert that the resulting field lies globally in L2.

Accept S6--9 as differentiated insertions on the inherited common smooth
regulator, with fixed ell, ell_A, K_phi,A, source/window and background.
S8 differentiates BOTH propagators in the bulk row. In the same-center
case the polarized minimal stress yields the factor2 in S9, while
the full attachment still has its original1/2. The endpoint insertion
is dot P, not a second copy of P. No physical change to C0 is allowed.
The separate source, operator, measure, cut and determinant derivatives
in section4 prevent identification of this component with full entropy.

The exact checks in
`data/derived/holographic-scalar-replica-sewing-20261028/checks-v1.json`
independently exercise the ODE, periodic values, jump, derivative,
infrared coefficients and ultraviolet seam. In particular the negative
frequency multiplier does not imply a negative two-angle quadratic form:
the explicit even/odd control has opposite signs. It gives no claim
about the sign of the actual source integral.

Still unproved here: the full dot P pairing in N_EP on the original
noncompact coordinate source; the bulk dot K metric pairing; physical
replica geometry/constraint/interface transport; and equivalence to
the original selected E/L plus surface term. Do not infer any of these
from S3's local scalar form bound or the passing algebra checks.

A concrete next route for dot P is to exploit the smoothing derivative
and odd optical boundary condition. If the differentiated optical leg
is uniformly smooth and odd on the closed rectangle, write it as
sinh(v) A(v,u,theta). Then the physical leg obeys

```text
dot L=(sinh v)^(3/2) A,
dot psi=dot L/sqrt(z_E)
        =z_E (2a)^(3/2) P_geom^(-3/4) A.
```

On the original cap |y|>=g, P_geom>=4a^2 g^2. Proving the needed
uniform derivatives of A and polynomial bounds for the coordinate
pullback would recover Gaussian bounds for dot P through its explicit
f factors, allowing the existing endpoint theorem to apply. This is
a proposed proof route, not a completed new domain result. The
analogous bulk row has additional time and interaction integrations.
