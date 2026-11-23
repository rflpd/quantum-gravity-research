# Separated Stress Susceptibility: Derivation

This is a finite-mass, fixed-state plane-wave control, not a black-hole
prediction or a novelty claim. Units hbar=c=1. Contract and configuration
were frozen before arithmetic. Equations below are our derivation from known
scalar propagation and Gaussian Wick contractions, not attributed to a
paper that did not compute this particular observable.

## Geometry and State

Use ds^2=2du dv-H_i x_i^2 du^2+dx_i^2, H=(h,-h), h>=0. For U=u-u'>0 set

    a_i = sin(sqrt(H_i) U)/sqrt(H_i), b_i=cos(sqrt(H_i) U)
    d_i=U/a_i, D_i=U b_i/a_i, Delta=d_1 d_2, R=sqrt(Delta).

Negative H uses sinh/cosh; H=0 uses a=U,b=1. Restrict sqrt(h)|U|<pi,
without crossing the first conjugate point. With constant H,

    z=2 sigma=2U(v-v') + sum_i[D_i(x_i^2+x_i'^2)-2d_i x_i x_i'].

These follow by solving a''=-H a, a(0)=0,a'(0)=1. See Harte equations
23-24 with v_source=-v,H_source=-H, and the normal-neighborhood restriction
in Section II: https://arxiv.org/pdf/1309.5020v2 .

Choose the quasifree light-front state with positive p conjugate to v. A
mode exp(i p v) psi_p obeys

    i d_u psi_p = [-laplacian_x/(2p)+p H_i x_i^2/2+m^2/(2p)] psi_p.

The transverse oscillator/inverted-oscillator Hamiltonian is self-adjoint;
use its unitary evolution and a complete transverse basis. This specifies
the mode sum, without asserting a global ground state of an inverted
oscillator or a unique vacuum in arbitrary curved spacetime. At h=0,
t=(u-v)/sqrt(2) and positive p modes have positive Minkowski energy.
Massless p=0 is not an additional normalizable sector in this chosen
continuum state; no universal claim about all possible zero-mode states.

The transverse evolution kernel for U>0 before caustics is

    K_p = p/(2 pi i sqrt(a_1 a_2))
          * exp[i p (z-2U(v-v'))/(2U)].

The Klein-Gordon normalized mode sum is

    W = integral_0^infty dp/(4 pi p) exp[i p(v-v')-i m^2 U/(2p)] K_p
      = [1/(8 pi^2 i sqrt(a_1 a_2))]
          integral_0^infty dp exp[i p z/(2U)-i m^2 U/(2p)]
      = R F(z),   F(z)=m K_1(m sqrt(z))/(4 pi^2 sqrt(z)).

The integral is an oscillatory boundary value, not an absolutely convergent
ordinary integral on the real line. Regulate both endpoints then continue
the Bessel identity; future timelike z has the upper-side boundary value,
past timelike z its conjugate. For spacelike z it is real. F=1/(4pi^2 z)
when m=0. The standard massless coefficient is 1/(8pi^2 sigma), not the
full symmetric Hadamard function (which has twice the real part).
Khusnutdinov Section 3.1 gives an independent mode/prescription starting
point, mainly evaluated there in the massless case:
https://arxiv.org/pdf/2508.11558v2 . We do not substitute a Feynman
propagator for a retarded stress commutator.

Useful identities, verified numerically independently of the final tail:

    F'=-m^2 K_2(m sqrt(z))/(8pi^2 z)
    F''=m^3 K_3(m sqrt(z))/(16pi^2 z^(3/2))
    4z F''+8F'-m^2 F=0.

Together with Box R=0 and the van Vleck transport identity this solves
(Box-m^2)W=0 away from the light cone. The scalar commutator on the
central timelike geodesic is -R m J_1(m tau)/(4pi tau), agreeing with
Harte equation 36 divided by 4pi. That tail is established prior work.

## Stress Observable

At x=x'=0 let u=tau/sqrt(2),v=-tau/sqrt(2). The transverse frame is
orthonormal and parallel transported on this geodesic. Use O_cross=T_xy,
O_plus=(T_xx-T_yy)/2; these equal P:T/2 with P:P=2. They are local shear
operators, NOT the full external graviton mode of the previous batch.

    W_(i j')=-2 R d_i delta_ij F'.
    <O_cross O_cross'>_connected = 4 Delta^2 (F')^2.
    <O_plus O_plus'>_connected = 2 Delta(d_1^2+d_2^2)(F')^2.

The cross/plus mixed entry vanishes in these aligned axes. Gaussian Wick
contractions are done on W itself. Do not replace W by a locally subtracted
Hadamard remainder before forming the separated product.

Using C_R=i theta<[O,O']>=-2 theta Im<O O'> and the upper-side timelike
Bessel identity gives the independent real-function implementation

    C_flat = -m^4 J_2(m tau)Y_2(m tau)/(16pi^2 tau^4)
    C_cross = Delta^2 C_flat
    C_plus = Delta(d_1^2+d_2^2) C_flat/2.

For m=0 the strictly timelike tail vanishes. This does not remove
light-cone distributions or symmetric stress fluctuations. For past times
the retarded susceptibility vanishes. Spacelike W and its derivatives
are real so the commutator vanishes.

The two curvature factors are not the earlier local phase ratio11.
The operators and projections differ. Oscillations at isolated points are
not a measurement of the decoupling of massive fields at low bandwidth.

## Separated Conservation

Retain the observer's full minimal stress tensor and contract the source
with its traceless transverse P/2. Write Q_ac=partial_a partial_c' W and
B_c=partial_c' W, with c,d transverse:

    N_ab,P = sum_cd P_cd Q_ac Q_bd
       - (g_ab/2) sum_cd P_cd [g^ef Q_ec Q_fd + m^2 B_c B_d].

This is <T_ab O_P'>_connected. Divergence at separated points vanishes by
the Klein-Gordon equation. On the central geodesic all Christoffel symbols
vanish and divergence is d_v N_ub+d_u N_vb+d_x N_xb+d_y N_yb. Derivatives
must be taken BEFORE restricting to that geodesic. The implementation uses
the full off-axis z and Q before differentiation. At source transverse
origin,

    z_c'=-2d_c x_c,  z_u=2v+sum D_i' x_i^2,
    z_v=2U, z_i=2D_i x_i, z_uc'=-2d_c' x_c,
    z_vc'=0, z_ic'=-2d_c delta_ic,
    d_i'=d_i(1/U-b_i/a_i), D_i'=b_i/a_i-U/a_i^2,
    Q_ac=R_a F' z_c'+R(F'' z_a z_c'+F' z_ac').

Omitting the trace term is an intentional negative control. A zero wrong
residual at a symmetry-protected setting is not a successful detection;
require a nonzero wrong residual somewhere in the frozen controls.
No derivative of theta or light-cone/coincidence distribution is tested
by these strictly separated identities.

## Smearing and Limits

Use normalized smooth bumps with center separation T=3/4 and individual
half-width w=1/10. Their compact supports are disjoint. Differences are
tau=T+w(s-t) in [.55,.95]; integrate over s,t in [-1,1] with normalized
exp[-1/(1-s^2)] weights. No power of w is missing: it cancels the two
normalized temporal-smearing measures. Compare fixed orders24,48,96.

Local counterterm/contact distributions do not intersect these two
supports. This removes them from this observable, not from a full
gravitational response problem. The state, global boundary conditions,
coincident distributional extension, spatial integration against a genuine
graviton mode, and any black-hole QNM shift remain uncomputed here.
