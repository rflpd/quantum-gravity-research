# Exterior Response Tail Feasibility

2026-10-15. Independent bounded mathematical review. Only this document was
written. No numerical integrals, production jobs, process controls, or changes
to pre-existing files were performed. A small in-memory symbolic rational
identity check ran with bytecode disabled and numerical threads limited to one.
The active collar run was left untouched.
No completed response integral or novelty claim is made.

## Conclusion and Scope

There is a computable, direction-uniform upper bound for the omitted exterior
response with the original source weights. A source-specific geodesic L2 tail
estimate is useful but is NOT necessary: a finite explicit global exterior
source L2 bound times a decaying kernel L2 tail already suffices. Below are
source constants and an explicit elementary formula for the kernel constant.
They have not been numerically evaluated or converted into an error certificate.

The obstruction to declaring a numerical tolerance met is certification of
those constants and of the finite-domain/source quadratures, not a demonstrated
divergence. Axis asymptotes and agreement of successive shells do not remove
that obstruction. Small regulator widths can make the conservative constants
large; usefulness at a practical cutoff must be assessed separately.

Inputs read: `scripts/holographic_bulk_continuum_exterior.py`,
`scripts/holographic_bulk_exterior_geodesic.py`,
`scripts/holographic_bulk_euclidean_kernel.py`, and
[finite-regulator TT domain review](holographic_bulk_finite_regulator_tt_domain_review_20261015.md).
Definitions were checked in the heat-realspace, heat-preparation,
collar-smear-transport, metric, inverse, and global scripts, and the complete
bitensor estimates in the inverse-projector review. The parent's new finite-ball
wrapper and its reported 12 passing tests are not independently reviewed here.
Its stated convention is consistent with the tensor/measure convention below;
test passage alone does not certify the tail.

## Quantity Being Bounded

Use curvature-radius-one H3 with metric

    g = s^-2 (ds^2 + dY_1^2 + dY_2^2),   dvol = s^-3 ds d^2Y.

Fix an observer X=(z0,X_parallel), z0>R, and let r=d(X,Y). Define

    E_D = {Y: s>R, r>D},
    Delta h_ab(X;D) = 16*pi*G_N integral_E_D G_ab;cd(X,Y) T^cd(Y) dvol.

The wrapper convention with no explicit G_N corresponds to G_N=1. Its
`s^4*T_cov` is precisely T^cd in these coordinates. The kernel function
`contract` itself supplies neither this raising factor nor volume nor 16*pi.
All bounds below use the Frobenius norm in orthonormal frames:

    T_hat = s^2 T_cov,   h_hat = z0^2 h_cov.

Thus a bound B for |Delta h_hat| also bounds each covariant component by
B/z0^2. This review bounds the exterior TT-kernel response to bulk stress.
Preparation stress is supported at s<=R. It does not bound an omitted collar
integral or the local conformal metric contribution. The full-source Hilbert
projection identity in the domain review permits using total stress, but does
not imply that the exterior restriction is conserved or separately TT. No
such assumption is used in the estimate.

## A Direction-Uniform Kernel Norm

Parallel-transport the source orthonormal frame to X. If n is the observation
radial unit vector, transport sends the source radial vector to -n. For a
symmetric source tensor B in this transported frame, the complete kernel is

    K_r(B) = (g1 tr B + g4 B_nn) I
           + (g2 B_nn + g4 tr B) n n^T + 2 g3 B
           - 2 g5 [n (Bn)^T + (Bn) n^T].

Here all g_i are evaluated at x=(1+cosh r)/2, and the implemented branch has

    g2 = 4g5-3g4,   3g1+2g3+g4 = 0,   g = 2(g4-g3).

The trace direction has eigenvalue zero. The remaining orthogonal sectors
have eigenvalues

    radial tracefree:       lambda0 = -g                 (multiplicity 1),
    radial/tangential:      lambda1 = 2(g3-g5)            (multiplicity 2),
    tangential tracefree:   lambda2 = 2g3                 (multiplicity 2).

For example, the first sector is spanned by nn^T-I/3. Consequently the exact
pointwise operator norm on symmetric tensors is

    k(r) = max(|g|, 2|g3-g5|, 2|g3|),
    |K_r(B)| <= k(r)|B|.

This is independent of direction because parallel transport is an isometry,
not because a coordinate-axis test happened to converge. The Hilbert-Schmidt
norm squared is g^2+8(g3-g5)^2+8g3^2, an alternative conservative choice.
These identities apply to the reconstructed complete kernel, not the rejected
literal trace-violating g2 branch or separately integrated projector pieces.

The exact geometric angular aperture of s>R on a shell is

    a = z0/R > 1,   r_c = log a,
    Omega_R(r) = 4*pi                         for r<=r_c,
               = 2*pi*[1-(cosh r-a)/sinh r]  for r>r_c.

This follows directly from `exterior_nodes`: s=z0/(cosh r-mu sinh r).
For r>=r_c,

    Omega_R(r) sinh^2 r = 2*pi*sinh r*(a-exp(-r)) <= pi*a*exp(r).

Thus the following one-dimensional expression bounds the kernel L2 tail:

    K_R(D)^2 = integral_D^infinity Omega_R(r) sinh^2 r k(r)^2 dr.

It is an operator-norm majorant under the integral, not the Hilbert-space
operator norm of the full resolvent. The TT spectral gap alone does not give
a fixed-observer pointwise bound.

### A Computable Constant, Not an Unspecified Big-O

Here is a finite rational-arithmetic construction of C for any chosen D0>0:

    k(r) <= C(D0)*(1+r)*exp(-2r),  r>=D0.

Put t=exp(-r), t0=exp(-D0), and x=(1+t)^2/(4t). The exact scalar formula
read from `closed_functions` becomes

    g = t^2/pi * [
          3(1-4t+t^2)/((1+t)^4(1-t^2))
        - 3(1+10t^2+t^4)/(1-t^2)^4
        + 36*r*t^2*(1+t^2)/(1-t^2)^5 ].

Generate g_x and g_xx algebraically using

    d/dx = -4t^2/(1-t^2) d/dt,   dr/dt = -1/t,
    d/dt [A(t)+r B(t)] = A'(t)-B(t)/t+r B'(t).

Then use the explicit script identities

    d = x(x-1),
    g3 = -(2*d^2*g_xx/3 + 8*d*(2*x-1)*g_x/3 + (8*d+1)*g)/2,
    g5 = -(x-1)*(x^2*(x-1)*g_xx/3
                 + x*(8*x-5)*g_x/3 + (4*x-1)*g).

For each lambda_j above, collect the rational and r coefficients of
pi*lambda_j/t^2. Reduce the rational functions exactly. They can be written

    pi*lambda_j/t^2 = A_j(t)+r B_j(t),
    A_j = P_j(t)/[(1-t)^m_j(1+t)^n_j],
    B_j = Q_j(t)/[(1-t)^u_j(1+t)^v_j],

with nonnegative integer denominator powers and rational polynomial
numerators. The in-memory symbolic check gave the following exact pairs,
which in particular verify cancellation of all apparent negative powers of t:

    A_0 = 6t*(t^4-3t^3+13t^2-3t+4)/[(1-t)^4(1+t)^5],
    B_0 = -36t^2*(1+t^2)/[(1-t)^5(1+t)^5],
    A_1 = t*(t^5+t^4-26t^3+22t^2-47t+1)/[(1-t)^4(1+t)^5],
    B_1 = 6t*(t^4+6t^2+1)/[(1-t)^5(1+t)^5],
    A_2 = (t^7+t^6-5t^5-5t^4+37t^3-11t^2+3t+3)
            /[2(1-t)^4(1+t)^5],
    B_2 = -6t^2*(1+t^2)/[(1-t)^5(1+t)^5].

No sampled fit or limiting coefficient is required for this step.

For P(t)=sum p_l t^l define

    H(P,m;t0) = sum_l |p_l| t0^l / (1-t0)^m,
    C(D0) = (1/pi) max_j {H(P_j,m_j;t0)+H(Q_j,u_j;t0)}.

In particular, writing u=t0, an explicit choice is C=max(C0,C1,C2)/pi, where

    C0 = 6u*(u^4+3u^3+13u^2+3u+4)/(1-u)^4
         +36u^2*(1+u^2)/(1-u)^5,
    C1 = u*(u^5+u^4+26u^3+22u^2+47u+1)/(1-u)^4
         +6u*(u^4+6u^2+1)/(1-u)^5,
    C2 = (u^7+u^6+5u^5+5u^4+37u^3+11u^2+3u+3)/(2*(1-u)^4)
         +6u^2*(1+u^2)/(1-u)^5.

Since 1+t>=1 and 1-t>=1-t0, this bounds k(r)/[(1+r)t^2]. Directed upper
rounding of u and of the final expression gives a numerical certificate
(with a lower enclosure for pi). An interval bound on the exact eigenvalues over a
finite interval can tighten this recipe, but floating-point samples cannot
replace it. Large-r cancellation in ordinary precision is already recognized
by the kernel's high-precision fallback; higher precision alone is not interval
certification.

For D>=max(D0,r_c), the resulting elementary tail bound is

    K_R(D)^2 <= pi*a*C(D0)^2 * exp(-3D)
               * [(1+D)^2/3 + 2(1+D)/9 + 2/27].                 (1)

For D<r_c, integrate the finite interval up to r_c with Omega=4*pi and
use (1) thereafter. A simpler bound valid for D>=D0 discards the aperture:

    K_R(D)^2 <= pi*C(D0)^2 * exp(-2D)
               * [(1+D)^2/2 + (1+D)/2 + 1/4].                 (2)

The improvement in (1) comes from the exterior restriction, not an assumed
source falloff in every direction. Both are independent of angular sampling.

## Explicit Source Constants With Original Weights

The exact continuous leg underlying the exterior script is

    f_b(U) = exp(-|U-b|^2/(2 ell^2))/(2*pi*ell^2) * cap_sigma(U_2),
    0<=cap_sigma<=1,   ell=.16,
    P_h(U) = h/[2*pi*(h^2+|U|^2)^(3/2)],
    q_b(s,Y) = N integral_0^R w(r)/2
                  * [(P_(s-r)*f_b)(Y)+(P_(s+r)*f_b)(Y)] dr,
    L_b = sqrt(s)*q_b,   N=sqrt(2*pi),   R=.4.

Here w>=0 has integral one, epsilon=.04, and the compact C2 collar cutoff
is the one in `CollarWeight`. The normalization N follows directly from
`unsmoothed_jet`. There is no periodic image. The Gaussian and cap integrals
in this definition are untruncated. Finite Gauss/Hermite approximations and
the script's standardized y cutoff at 10 are approximations to this source.

Let dnu(b,sigma) denote the original source measure, including both reflected
caps, or let nu be the discrete measure with the original source-grid weights.
Let W=integral |dnu|. These weights enter AFTER forming each leg's stress:

    T_hat = integral dnu * {-[2 A_b A_b^T
                     - I*(|A_b|^2-3 L_b^2/4)]/sqrt(2)},
    A_b = s grad_Euclidean L_b.

Do not replace this by stress formed from a sum of legs, normalize W to one,
or replace the weights by the axis mass coefficient. Positive source-grid
weights allow W=sum weights (including the reflected copy). Absolute weights
also make all the following bounds valid for a signed measure.

For completeness, the underlying continuous source-grid measure is

    dnu_onecap = omega(v,phi)^3 j(v) dv dphi/(2*pi),
    0<v<2, 0<phi<2*pi,
    zeta=exp(-v-.5+i phi), omega=2|zeta|/|1+zeta|^2,
    j(v)=exp(-v-1/v-1/(2-v)).

Reflection doubles its mass. For a crude fully explicit continuous bound,
put rho0=exp(-.5). Then

    W <= 4*[2*rho0/(1-rho0)^2]^3,                            (3)

using j<=1. This bound retains the original normalization; a certified
integration of the positive density gives a much sharper W. A finite-grid
sum certifies only the discrete source unless its quadrature error is bounded.

### The Finite Slab R<s<Z

Choose Z>=2R. Use Fourier convention fhat(k)=integral exp(-ik.U)f(U)d^2U.
The positive radial multiplier m_s(k) satisfies, for p=|k|,

    m_s = integral_0^R w(r)[exp(-p(s-r))+exp(-p(s+r))]/2 dr,
    0<=m_s<=1,   partial_s m_s=-p*m_s.

Define uniform constants over the compact center support and both caps,
for m=0,1:

    U_m = sup_b N/(2*pi)^2 integral p^m |fhat_b(k)| d^2k,
    V_m = sup_b N/(2*pi) [integral p^(2m)|fhat_b(k)|^2 d^2k]^(1/2).

These are finite and computable. One need not numerically integrate absolute
Fourier transforms: with the Parseval-normalized H^j norm,

    U_m <= N/(2*sqrt(pi)) sup_b ||f_b||_(H^(m+2)),
    V_m <= N sup_b ||f_b||_(H^m).

The first inequality is weighted Cauchy-Schwarz using
integral_R2 (1+p^2)^-2 d^2k=pi. Derivatives of the explicit capped Gaussian
through order three suffice. The cap transition has flat endpoints; its
derivative norms can be bounded by one-dimensional interval integration and
Gaussian tails, uniformly in b. A numerical supremum over sampled centers
is insufficient. These derivative-norm enclosures are an unevaluated step in
the proposed certificate, not an assumption of Gaussian decay of q_b.

For the full three-dimensional ordinary gradient of q,

    ||q||_infinity<=U_0,      ||q||_(L2_Y)<=V_0,
    ||grad q||_infinity<=sqrt(2) U_1,
    ||grad q||_(L2_Y)<=sqrt(2) V_1.

Set

    F_inf=sqrt(Z)*U_0,             F_2=sqrt(Z)*V_0,
    A_inf=sqrt(Z)*(U_0/2+Z*sqrt(2)*U_1),
    A_2  =sqrt(Z)*(V_0/2+Z*sqrt(2)*V_1),
    M = [(2+sqrt(3))*A_inf*A_2 + (3*sqrt(3)/4)*F_inf*F_2]/sqrt(2).

The Frobenius triangle inequality and ||v^2||_2<=||v||_infinity||v||_2
give ||T_hat(s,.)||_(L2_Y)<=W*M on this slab. Thus

    integral_R^Z s^-3 ||T_hat(s,.)||_2^2 ds
      <= W^2*M^2*(R^-2-Z^-2)/2.                              (4)

This avoids the spurious divergence from bounding unsmoothed images
separately as s approaches R. The Gaussian smoothing must be retained there.

### The Entire Deep Exterior s>=Z

Here m_s<=exp[-p(s-R)] and |fhat_b|<=||f_b||_1<=1. Put a_s=s-R>=s/2.
Elementary radial Fourier integrals give

    ||q||_infinity <= N/(2*pi*a_s^2),
    ||q||_(L2_Y)  <= N/(sqrt(8*pi)*a_s),
    ||grad q||_infinity <= sqrt(2)*N/(pi*a_s^3),
    ||grad q||_(L2_Y) <= N*sqrt(3/(8*pi))/a_s^2.

All of these estimates integrate or bound the whole plane; none is an axis
asymptote. Define concrete constants

    c0=2*N/pi,                 d0=2*N/sqrt(8*pi),
    c1=8*sqrt(2)*N/pi,         d1=4*N*sqrt(3/(8*pi)),
    H=[(2+sqrt(3))*(c0/2+c1)*(d0/2+d1)
                         +(3*sqrt(3)/4)*c0*d0]/sqrt(2).

Then

    ||T_hat(s,.)||_(L2_Y) <= W*H*s^-2,
    integral_Z^infinity s^-3 ||T_hat(s,.)||_2^2 ds
       <= W^2*H^2/(6*Z^6).                                  (5)

Combining (4)-(5) gives the explicit global exterior source bound

    ||1_(s>R) T||_(L2(H3)) <= B_T,
    B_T = W*sqrt[M^2*(R^-2-Z^-2)/2 + H^2/(6*Z^6)].           (6)

Only W and the capped-Gaussian derivative norms need source-specific
enclosures. If using a non-unit radial mass, multiply all q bounds by its
certified mass and hence stress bounds by its square. Continuous and
quadrature-normalized collars must not be silently identified.

## Tail Bound and What It Does Not Say

Cauchy-Schwarz on E_D now gives

    |Delta h_hat(X;D)| <= 16*pi*|G_N|*K_R(D)*B_T(D)
                       <= 16*pi*|G_N|*K_R(D)*B_T,            (7)
    B_T(D)^2 = integral_E_D |T_hat|^2 dvol.

Equations (1), (3)-(6), and the algebraic construction of C give a fully
computable conservative right-hand side. They do not report its numerical
size. Kernel L2 integrability is only the K factor; it is not a bound on the
source norm. Similarly the domain review's qualitative L2 membership does
not supply a numerical B_T(D). The global constant (6) closes this logical
gap without requiring a direction-uniform pointwise source estimate.

The script's `axis_asymptote` is the coefficient of the large-s covariant
stress s^-5 at fixed planar coordinates. With cap masses m_b=integral f_b,
it is

    -sqrt(2)*[integral dnu*m_b^2/(2*pi)]*diag(3/2,-3/4,-3/4).

It is not a bound on geodesic shells, where s and lateral displacement vary
together. Nor does (5) bound B_T(D) by simply setting Z=z0 exp(D): outside
the ball includes arbitrarily distant planar points with s near R. Gaussian
boundary data produce Poisson tails after extension, not Gaussian tails of
the bulk stress.

For a sharper source tail, one possible subsequent construction chooses
Z>R and L>0 such that

    max_{s in {R,Z}} (s^2+z0^2+L^2)/(2*s*z0) <= cosh D.

Convexity in s implies the cylinder R<=s<=Z, |Y-X_parallel|<=L lies inside
the ball. Its complement bounds E_D. Equation (5) handles s>Z; the slab's
lateral complement requires a proved Poisson-convolution spatial majorant
(split the Gaussian into a nearby part and an explicitly bounded far tail).
That further spatial derivation has not been supplied here and is unnecessary
for (7) with B_T. There is no justification for importing the axis coefficient
as that missing majorant.

## Minimal Next Numerical Protocol

1. Do not alter or compete with the active collar run. After it finishes,
   use a small single-process diagnostic with numerical libraries restricted
   to one thread. Keep the fixed widths, cap, collar and original weights.
2. Before requesting any large exterior integral, generate the three rational
   eigenvalue pairs above and verify their trace and polynomial cancellation
   identities exactly. Obtain an outward-rounded C(D0), W, and capped-Gaussian
   H^0 through H^3 bounds. Evaluate (7) for the intended observer and several
   D values. This cheap stage decides whether the conservative bound is useful.
3. Only then compare a few finite-ball or disjoint-shell integrals, refining
   radial and angular orders separately. Check the crossing r_c explicitly.
   Record both signed shell increments and absolute norm estimates. These
   diagnose quadrature and cancellation; they do not bound uncomputed shells.
4. Keep source-center quadrature, collar quadrature/normalization, Gaussian
   x quadrature, cap-split y quadrature, and the |u_y|>10 omission as distinct
   errors. For the last, boundary mass is at most erfc(10/sqrt(2)); derivative
   and stress errors still require propagation through the smoothed leg.
   A small omitted Gaussian mass alone is not a metric error certificate.
5. Report a numerical tail certificate only after enclosing the constants
   and numerical errors. State separately finite-ball quadrature error,
   source approximation error, and the analytic remainder (7). If (7) is too
   loose, tighten the scalar kernel enclosure or derive the slab spatial
   majorant; do not replace the bound with empirical shell agreement.

This protocol controls only the stated exterior kernel contribution. The
collar, conformal response, and any eventual physical observable retain their
own error and domain requirements.
