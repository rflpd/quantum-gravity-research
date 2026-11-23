# Interior metric bridge with a retained boundary obstruction

Use C=3G/sqrt(2), F=integral J z^3/(z^2+|x-b|^2)^3, both reflected
source supports, fixed minimal scalar mass. The canonical particular
metric is h_part=-C(Hess-g)F; h_conf=C*F*g obeys the same interior
Einstein equation, and h_conf=h_part+Lie_((C/2)grad F)g.

## Derive the radial gauge vector

Set A=int_z^infinity F(t,x)/t dt and
B=int_z^infinity (t^2-z^2)F(t,x)/t dt. Then A'=-F/z, B'=-2zA. Define

    eta^z=C*z*A/2, eta^i=C*partial_i B/4.

Direct Lie differentiation cancels both normal components of h_conf.
Its compact tangential tensor and derivative are

    q=C*(F-A)*I+(C/2)*Hess_x B,
    q'=C*(F_z+F/z)*I-C*z*Hess_x A.

Using Box F=3F gives

    q''-q'/z=C*[(F_zz-2F/z^2)*I+Hess_x F]=S_0.

Gauge covariance supplies the normal equations with the same canonical
source. Both q and the direct stress tail R0 decay as compact tensors
at infinity. Their radial homogeneous difference a(x)+z^2 b(x) therefore
vanishes. Thus q=R0 and the full interior map from h_part is

    R0/z^2 = h_part + Lie_(eta+(C/2)grad F) g.

Here R0/z^2 denotes the radial-gauge tensor with zero normal components.
This argument does not invoke finite-wall uniqueness across a changed
boundary problem. The explicit integration constants are fixed at infinity.

## Compact-interior regulator limit

On compact observations with z>=d>0 and wall zeta<d/2, every point t in
the tail integral has t-zeta>=t/2. Gaussian approximate-identity convergence
of the Poisson legs and all fixed-order derivatives controls bounded
radial intervals. Uniform deep bounds at these fixed observations are

    ||partial_t^a partial_x^alpha k||_4 <= C t^(-1-a-|alpha|),
    ||partial_t^a partial_x^alpha S||_2 <= C' t^(-4-a-|alpha|).

Gaussian convolution contracts Lp norms; products, source convolution and
Sobolev embedding give integrable domination of the metric/derivative
tails. Split at a large fixed t, then remove the regulators on the bounded
part. This proves R_ell,zeta -> R0 in C^k_loc for each fixed finite k,
including joint convergence and either iterated order. Higher radial
derivatives can also be recovered from the radial equation. None of
these bounds are uniform through the moving wall or QES boundary endpoints.

Production compares stress-derived R,R' using t=z/v with independently
integrated F,A,B derivatives using t=z+u/(1-u). Separate source, radial
and heat refinements and a direct finite-difference R' check are retained.

## The gauge is not boundary-preserving

For a point source, rho=|x-b|>0,

    A0=pi/(16rho^3), B0=3pi/(16rho),
    eta^z/z -> C*pi/(32rho^3),
    eta^i -> -3C*pi*(x-b)_i/(64rho^3),
    q0_ij=C*pi/32*[9r_i*r_j/rho^5-5delta_ij/rho^3].

Its trace is -C*pi/(32rho^3), nonzero. Integrate these formulas against J
only on source-separated patches. For our nonnegative nonzero source the
trace remains strictly negative there. They are not ordinary integrals
across source support. The particular metric instead has vanishing leading
compact metric off source, and the extra gradient vector contributes no
leading boundary transformation there. Therefore the interior identity
does NOT identify fixed-boundary physical responses.

Independent source-stress boundary moments provide additional checks:

    R0(0,x)=1/2 int_0^infinity t*S0(t,x)dt,
    lim_z->0 R0'(z,x)/z=-int_0^infinity S0(t,x)/t dt
                       =-C*Hess_x A0.

The supplemental test evaluates both directly at three source-separated
points and compares to the explicit boundary kernels. This is separate
from the production finite-z boundary sequence. Keep the cutoff patch,
its full normal transition components, and boundary action/current and
QES displacement terms. The obstruction is recorded, not fitted away.

## Candidate boundary completion to test next

An analytic continuation of the boundary kernels through source support
requires finite parts. The source expansion suggests

    F=a*J/z+b*z*Delta J+O(z^3 log z), a=pi/2,b=pi/8,
    A=a*J/z+A_FP-b*z*Delta J+O(z^3 log z),
    B=B0-2a*J*z-A_FP*z^2+(2b/3)z^3*Delta J+O(z^5 log z).

A candidate compensating PBH vector has sigma_b=-C*A_FP/2 and
epsilon_b=-C*grad B0/4. The formal sum eta+(C/2)grad F+xi_b cancels
the displayed leading boundary terms: its normal component starts at
O(z^4 log z) and tangential component at O(z^3). A symbolic supplemental
test checks the displayed cancellation, not the Sobolev remainders or
complete boundary functional. The global finite-part prescription,
relation to the regulated family and its surface charges require the
next independent calculation. Do not declare them solved by this series.

Reviewer Banach independently confirmed the interior equations, decay
identification, boundary coefficients and compact-interior convergence.
This was analytic AI review, not a numerical rerun or external validation.
The candidate boundary completion remains a separately tracked follow-up.

The follow-up analytic review also confirmed the finite-part Fourier
coefficients and source-supported cancellation described in
`holographic_bulk_boundary_completion_next_20261013.md`. That establishes
local normalizability of the gauge difference in the declared finite part,
not convergence of the full weak boundary functional. The finite-regulator
collar must retain the exact remainder vector; replacing it by its limit
before forming boundary-sensitive pairings is not justified.
