# Finite-wall uniqueness modulo controlled infinitesimal gauges

Domain M=[zeta,infinity)xR2, zeta>0, g=z^-2 delta. Let two smooth tensor-H1_g
solutions have the same linearized interior Einstein forcing and induced
wall metric. Their difference h has E(h)=0 and h_ij at the wall zero.
The claim below is uniqueness modulo vector H1_0 generators whose Lie
derivative is tensor H1. It is not an automatic identification of that
quotient with the physical renormalized gauge/charge prescription.

This proof uses the finite-wall radial equations, not the earlier TT
uniqueness theorem on complete H3. Write H_ab=z^2 h_ab and let tangential
indices refer to the flat coordinate plane.

## Formal radial reduction with controlled plane distributions

Construct a contravariant vector with zero wall trace:

    xi^z(z)=-z/2 integral_zeta^z H_zz(t)/t dt,
    xi^i(z)=-integral_zeta^z [H_zi(t)+partial_i xi^z(t)]dt.

The background Lie formulas are

    z^2(Lie_xi g)_zz=2partial_z xi^z-2xi^z/z,
    z^2(Lie_xi g)_zi=partial_z xi^i+partial_i xi^z,
    z^2(Lie_xi g)_ij=partial_i xi^j+partial_j xi^i-2delta_ij xi^z/z.

Hence h+Lie_xi g is in radial gauge. This step alone does not prove that
xi has a finite global norm; that is established below.

On any bounded radial slab, tensor H1 controls the ordinary H1 norm of H
because the metric weights are bounded. In particular H is continuous in
z with values in plane L2, and its first tangential derivatives are
square integrable over the slab. The first integral makes xi^z continuous
in plane H1; the second makes xi^i continuous in plane L2. The radial
tangential tensor q=z^2(h+Lie_xi g)_ij therefore belongs continuously to
plane H^-1. This
allows distributional tangential derivatives without assuming unproved
higher-derivative boundary traces.

The homogeneous tangential equation is q''-q'/z=0. Thus
q=z^2*A+B with A,B in plane H^-1. The induced wall trace and xi=0 there
give q(zeta)=0, hence q=(z^2-zeta^2)A. Set
D(A)=partial_i partial_j A_ij-Delta tr A. The remaining equations give

    E_zz=-tr A-(z^2-zeta^2)D(A)/2=0,
    E_zi=z*(partial_j A_ij-partial_i tr A)=0.

Comparing radial polynomial coefficients on the OPEN interval gives
tr A=D(A)=0; the mixed constraint then gives div A=0. No normal derivative
of h is evaluated at the wall.

For a two-dimensional symmetric tensor, the Fourier system for its trace
and divergence, ordered as trace then the two divergences, has determinant
P_x^2+P_y^2. It follows that Ahat has
support only at P=0. A point-supported Fourier distribution corresponds
to a polynomial in the plane, and cannot belong to plane H^-1 unless
zero. Equivalently an H^-1 Fourier distribution has weighted-L2 density,
which cannot be nonzero on a measure-zero point. Thus A=0 and

    h=-Lie_xi g.

Local homogeneous tensors such as (z^2-zeta^2)*diag(1,-1) are not forgotten:
they solve the local equations but violate the global plane and radial
norm assumptions. A separate negative control checks their radial norm.

## The vector really has a finite global norm

Put u=(xi^1,xi^2), sigma=xi^z/z. From h=-Lie_xi g,

    H_ij=-(partial_i u_j+partial_j u_i)+2sigma delta_ij.

The two-dimensional conformal-Korn identity, proved directly in Fourier
space for complex amplitudes, is

    ||symgrad u-I div u||_2^2=2||grad u||_2^2.

The tracefree part of H is minus the expression on the left. Consequently
||grad_x u||_2 <= C||H_tangent||_2, and the trace relation
sigma=(tr H_tangent+2 div u)/4 implies

    ||sigma||_2 <= C||H_tangent||_2,
    ||grad_x sigma||_2 <= C||grad_x H_tangent||_2.

The latter follows by the same Fourier multipliers and tangential
differentiation. No smoothness of a direction-dependent multiplier at
P=0 is required for these L2 bounds.

For a Hilbert-valued F and U(z)=integral_zeta^z F(t)dt, integration by
parts on a FINITE interval gives

    I_R=integral_zeta^R ||U||^2/z^5 dz
       =-||U(R)||^2/(4R^4)+(1/2)integral_zeta^R <U,F>/z^4 dz
       <= (1/2)*sqrt(I_R)*sqrt(integral_zeta^R ||F||^2/z^3 dz).

Thus integral ||U||^2/z^5 <= (1/4)integral ||F||^2/z^3 by monotone
convergence. Dropping the nonpositive finite-R endpoint avoids assuming
a boundary term vanishes at infinity before proving the norm bound.

Apply this with F=-(H_zi+partial_i xi^z). Since xi^z=z*sigma, its
tangential derivative satisfies

    integral z^-3 ||grad_x xi^z||^2
      <= C integral z^-1 ||grad_x H_tangent||^2 < infinity.

The right side is controlled by tensor H1_g: covariant frame derivatives
are z*partial H plus algebraic connection terms in H. Hardy now bounds
integral z^-5 ||u||^2. The sigma bound similarly controls
integral z^-5 ||xi^z||^2. These are the vector L2_g terms.

The normal Lie equations give
partial_z xi^z=xi^z/z-H_zz/2 and
partial_z xi^i=-H_zi-partial_i xi^z. Together with the tangential Korn
bounds they control integral z^-3 ||partial xi||^2. Vector connection
terms are proportional to xi/z and are covered by the vector L2 bound.
Therefore xi belongs to vector H1_g, with norm bounded by a constant
times the tensor H1_g norm of h.

The vector has zero wall trace. Smooth exhaustion cutoffs at the remaining
ends have bounded hyperbolic derivatives; the H1 tail norm tends to zero.
Together with zero-trace approximation at the wall this places xi in
H1_0, the closure of compactly supported interior vector fields. Moreover
Lie_xi g=-h is already tensor H1. This does not assert convergence of Lie
derivatives in tensor H1 merely from vector H1 approximation.

## Stronger control and the canonical bulk source

There is additional regularity here, not available for an arbitrary H1
vector. For w=xi_flat and K=Lie_xi g, the constant-curvature identity is

    nabla_a nabla_b w_c
      =(nabla_a K_bc+nabla_b K_ac-nabla_c K_ab)/2
        +g_ab*w_c-g_ac*w_b.

An independent connection calculation checks all27 components for a
general radial vector amplitude and arbitrary two-dimensional momentum.
Because K=-h is tensor H1 and xi is vector L2, this identity bounds
||nabla^2 xi||_2 by C(||nabla h||_2+||xi||_2). Thus xi is vector H2.

One may now apply infinity cutoffs with bounded derivatives through
second order, WITHOUT cutting off a collar of the wall. The resulting
H2 vectors have compact support in the CLOSED domain and vanish on the
wall. If smoothness is only given in the interior, obtain smooth
closed-domain approximants by boundary-preserving smoothing: in local
coordinates odd-reflect zero-trace components across the flat wall and
use symmetric mollification, with a partition of unity. This converges
in H2 and preserves the zero wall value without setting its normal
derivative to zero. Their Lie derivatives converge in tensor H1. This is not
H2_0 closure of vectors supported strictly inside: that stronger closure
would incorrectly require the normal derivative to vanish on the wall.

For the regulated canonical stress, the earlier source estimates also
give T in tensor L2_g. Conservation and vector H1_0 density then imply

    integral sqrt(g) T^ab (Lie_xi g)_ab = 0.

First establish this for compactly supported interior vectors by
integration by parts; the pairing is continuous in vector H1 because
T is L2. This removes possible canonical bulk-source coupling to these
homogeneous gauge differences. It does not identify every source-local
or normal-contact boundary variation with this bulk pairing, or show
that a separately prescribed renormalized surface charge vanishes.

## Consequence and physical limits

Combining this homogeneous argument with the previously constructed
finite-regulator tensor-H1 solution yields existence and uniqueness of
the smooth interior linearized Dirichlet response in the specified gauge
quotient. The result applies only when the complete smooth interior
forcing and wall data agree. It cannot compare differently regulated
sources or discard a source-supported boundary distribution.

The mathematical quotient is explicitly defined here. Whether every such
direction is physically uncharged for the complete source/reference
boundary functional, and how it acts on the actual QES surface, still
require the appropriate boundary/corner and entropy accounting. No finite
gauge transformation is exponentiated. No uniform estimate as zeta or ell
vanish follows, and no conformal-boundary charges are set to zero by fiat.
The common weak regulator limit and the full original state/modular/QES/
entropy ledger remain unfinished.

## Review and verification record

Internal reviewer Lovelace independently checked the finite-slab argument,
noncircular conformal-Korn estimate, finite-interval Hardy constant, H2
Killing-transport upgrade, infinity cutoffs and canonical stress pairing.
The review requested the explicit definition of q and boundary-preserving
smoothing when the initial fields are only interior smooth; both are
included above. It did not recheck the separate existence/source-bound
proof or run numerical tests. This is internal AI analytic review, not
external expert validation or a claim of novel physics.

Before production, a focused test caught a determinant sign error for the
chosen row ordering. The determinant is positive P_x^2+P_y^2; the
invertibility conclusion was unaffected. The implementation and argument
were corrected before freezing the report. Nine exact algebraic identities
support this proof but do not substitute for its norm and domain reasoning.
