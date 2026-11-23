# Independent Exterior Source Bound Review

2026-10-15. Narrow algebra review of
`holographic_bulk_exterior_tail_feasibility_20261015.md` and the proposed
uniform capped-Gaussian Sobolev bounds. Only this new document was written.
No production calculation was run and no pre-existing file was changed.
An in-memory SymPy check used exact arithmetic, disabled bytecode, and
single-thread environment settings. The parent's parallel formula module and
tests are outside this review.

## Finding

All proposed inequalities and polynomial coefficients are valid. They supply
explicit uniform H^0 through H^3 upper bounds and close the previously
unevaluated capped-Gaussian derivative step in the analytic exterior source
bound. No sampled center supremum or numerical Fourier integral is needed.
The bounds hold for every center in R^2, hence for the required compact center
support and both reflected caps.

This is analytic closure, not a numerical tolerance certificate. Preserve the
original source mass W, the radial mass squared in stress, and the distinction
between continuous Gaussian smoothing and its finite quadrature. In particular,
the continuous density returned by `CollarWeight.base` is not proved to have
unit continuous mass merely because the constructor normalizes its quadrature.

Inputs checked directly: `holographic_bulk_heat_preparation.py` (`GAP`,
`cap_filter`), `holographic_bulk_heat_realspace.py` (`unsmoothed_jet`,
`stress_from_jet`), `holographic_bulk_metric.py` (`_source_grid`),
`holographic_bulk_collar_smear_transport.py` (`CollarWeight`), and
`holographic_bulk_continuum_exterior.py` (`legs`, weights, cap quadrature).
Script names in this document are relative to `scripts/`.

## Cap Derivatives

Write L(q)=expit(q), chi(t)=L(q(t)), and q(t)=1/(1-t)-1/t for 0<t<1.
Extend chi by zero for t<=0 and by one for t>=1, as in `cap_filter`.
Since q(1-t)=-q(t), chi(1-t)=1-chi(t), so absolute derivatives of every
positive order are symmetric about 1/2. It suffices to consider t<=1/2.
With u=1/t>=2,

    q <= 2-u,
    chi(1-chi) = exp(q)/(1+exp(q))^2 <= exp(q) <= exp(2-u).

The exact derivatives and proposed bounds are

    q'   = (1-t)^-2 + t^-2       <= 4+u^2,
    q''  = 2(1-t)^-3 - 2t^-3,    |q''| <= 16+2u^3,
    q''' = 6(1-t)^-4 + 6t^-4     <= 96+6u^4.

These use 1/(1-t)<=2. The second bound deliberately discards cancellation.
For c=L(q) in [0,1],

    L'   = c(1-c),
    L''  = c(1-c)(1-2c),
    L''' = c(1-c)(1-6c+6c^2).

Here |1-2c|<=1 and 1-6c+6c^2=6(c-1/2)^2-1/2 lies in [-1/2,1].
Thus all three absolute q-derivatives are bounded by c(1-c).
The chain rule gives

    |chi'|   <= exp(2-u) A,
    |chi''|  <= exp(2-u) (A^2+B),
    |chi'''| <= exp(2-u) (A^3+3AB+C),
    A=4+u^2, B=16+2u^3, C=96+6u^4.

Exact expansion verifies all proposed polynomials:

    P1 = 4+u^2,
    P2 = 32+8u^2+2u^3+u^4,
    P3 = 352+96u^2+24u^3+18u^4+6u^5+u^6.

For every integer k>=0, differentiation of u^k exp(-u) shows

    sup_(u>=2) u^k exp(-u) = m_k^k exp(-m_k), m_k=max(k,2).

For k=0 this is exp(-2), with 2^0=1; there is no 0^0 convention needed.
All coefficients of Pj are nonnegative, so summing the separate monomial
maxima bounds the maximum of the sum. It need not equal that maximum.
If p_jk is the coefficient of u^k, define

    Cj = sum_k p_jk m_k^k exp(2-m_k).

This yields the following exact, conservative constants:

    C1 = 8,
    C2 = 64 + 54/e + 256/e^2,
    C3 = 736 + 648/e + 4608/e^2 + 18750/e^3 + 46656/e^4.

The exponential bounds tend to zero at the endpoints despite all polynomial
factors. Thus extension by constants introduces no derivative jump or weak
derivative delta term through order three. The usual flatness argument also
establishes smoothness to all orders, although that is not needed here.

The implemented cap uses t=(sigma*y-GAP/2)/(GAP/2), sigma in {-1,+1}.
Consequently, with delta=GAP/2>0,

    M0=1,    Mj=Cj/delta^j (j=1,2,3),
    ||d_y^j cap_sigma||_infinity <= Mj.

The sign disappears in absolute value. There is no extra factor of two from
reflection in Mj or in the single-leg Sobolev bounds. Reflection is accounted
for in the source measure W below.

## Gaussian and Sobolev Constants

Use H_ell(U)=exp(-|U|^2/(2 ell^2))/(2*pi*ell^2), ell>0, and Fourier convention
fhat(k)=integral exp(-ik.U)f(U)d^2U. Then Hhat_ell=exp(-ell^2|k|^2/2).
Plancherel and two one-dimensional Gaussian moment integrals give exactly

    G_ab^2 := ||d_x^a d_y^b H_ell||_2^2
      = Gamma(a+1/2) Gamma(b+1/2)
          / [4*pi^2*ell^(2(a+b)+2)]
      = (2a)! (2b)! / [4^(a+b+1)*pi*a!*b!*ell^(2(a+b)+2)].

In particular G_00^2=1/(4*pi*ell^2). Translation of the Gaussian does not
change these norms. For f_(b,sigma)(U)=H_ell(U-b) cap_sigma(U_2), Leibniz and
the L2 triangle inequality imply

    ||d_x^a d_y^b f||_2 <= D_ab,
    D_ab = sum_(j=0)^b binom(b,j) Mj G_(a,b-j),   a+b<=3.

This uses the L-infinity cap derivative times the full-plane Gaussian L2
norm for each summand. No independence of the Gaussian and cap is assumed.
There are no cap derivatives in x. The uniform estimate remains valid even
when the Gaussian center is in the cap transition.

Define the Parseval-normalized inhomogeneous norm by

    ||f||_(H^n)^2 = (2*pi)^-2 integral (1+|k|^2)^n |fhat(k)|^2 d^2k.

Expansion of (1+k_x^2+k_y^2)^n gives the exact derivative norm identity;
substitution of D_ab then proves

    ||f||_(H^n)^2 <= S_n^2,
    S_n^2 = sum_(a+b<=n) n!/[a! b! (n-a-b)!] D_ab^2,  0<=n<=3.

For clarity, the four explicit constants are

    S_0^2 = D00^2,
    S_1^2 = D00^2 + D10^2 + D01^2,
    S_2^2 = D00^2 + 2(D10^2+D01^2) + D20^2+2D11^2+D02^2,
    S_3^2 = D00^2 + 3(D10^2+D01^2)
            + 3(D20^2+2D11^2+D02^2)
            + D30^2+3D21^2+3D12^2+D03^2.

Here D00 denotes D_(0,0), and similarly for the other entries. S_n is the
requested H_n upper bound, not an assertion that the bound is sharp. The
multinomial weights matter: an unweighted sum of derivative squares would
not equal this Fourier-defined norm.

## Substitution into the Exterior Bound

With N=sqrt(2*pi), the feasibility note's U_m and V_m satisfy

    U_0 <= N*S_2/(2*sqrt(pi)), U_1 <= N*S_3/(2*sqrt(pi)),
    V_0 <= N*S_0,             V_1 <= N*S_1.

Indeed weighted Cauchy-Schwarz uses
integral_R2 (1+p^2)^-2 d^2k=pi and
p^(2m)(1+p^2)^2 <= (1+p^2)^(m+2). Plancherel supplies the remaining
factor 2*pi. For V_m use p^(2m)<=(1+p^2)^m. Thus the proposed S_n have
exactly the norm convention and orders required in the note.

The scalar normalization also checks: the script's unsmoothed leg is
sqrt(s)*h/[sqrt(2*pi)*(h^2+|U|^2)^(3/2)], which equals sqrt(s)*N*P_h(U).
The two radial images have weights 1/2 each. Their total mass is the radial
mass, not twice that mass.

For nonnegative unit radial mass supported in [0,R], the multiplier bounds
m_s<=1, m_s<=exp[-p(s-R)], and d_s m_s=-p*m_s are valid. The three-component
gradient has squared Fourier multiplier 2p^2*m_s^2, explaining sqrt(2) in
the slab bounds. The deep-exterior estimates also check directly:

    ||q||_infinity <= N/(2*pi*a_s^2),
    ||q||_2 <= N/(sqrt(8*pi)*a_s),
    ||grad q||_infinity <= sqrt(2)*N/(pi*a_s^3),
    ||grad q||_2 <= N*sqrt(3/(8*pi))/a_s^2,  a_s=s-R.

They use |fhat|<=||f||_1<=1, which follows from the normalized Gaussian and
0<=cap<=1. For example the squared gradient L2 estimate uses
integral_0^infinity p^3 exp(-2*a_s*p) dp=3/(8*a_s^4).
For s>=Z>=2R, a_s>=s/2 gives precisely c0,d0,c1,d1 in the note.

The stress inequality follows from |AA^T|_F=|A|^2 and |I|_F=sqrt(3):

    |T_hat|_F <= [(2+sqrt(3))*|A|^2+(3*sqrt(3)/4)*L^2]/sqrt(2).

Using ||v^2||_2<=||v||_infinity||v||_2 gives the stated slab constant M
and deep constant H. Integration against s^-3 ds gives
(R^-2-Z^-2)/2 in the slab and 1/(6*Z^6) in the deep region. Consequently,
with M computed from the S_n substitutions above and H as in the note,

    B_T <= W * mu^2
           * sqrt(M^2*(R^-2-Z^-2)/2 + H^2/(6*Z^6)),

where mu is the radial mass (or a valid upper bound). This notation keeps
M and H at unit radial mass. Equivalently scale every scalar q bound by mu
before constructing M and H, and omit the external mu^2. Do not do both.

## Original Mass and Radial Normalization

The original source measure multiplies each leg's stress after squaring that
leg. Minkowski therefore gives W=integral |dnu| multiplying B_T once; its
square occurs only in B_T^2. For a discrete grid use sum_i |w_i| including
both reflected copies. For the positive weights in `ContinuumExterior`,
this is twice the one-cap grid sum. It is neither one nor the axis coefficient
sum_i w_i*(cap_mass_i)^2/(2*pi). Do not square a summed scalar leg.

For the continuous measure in the note, rho=exp(-v-1/2)<=rho0=exp(-1/2),
|1+zeta|>=1-rho, and rho/(1-rho)^2 is increasing for 0<rho<1. Hence

    omega <= 2*rho0/(1-rho0)^2,
    W <= 4*[2*rho0/(1-rho0)^2]^3.

The factor four is the v interval length two times the two caps; the phi
integral uses dphi/(2*pi). The estimate j<=1 is valid. This is a valid
continuous mass bound with the original normalization. A discrete sum by
itself does not enclose continuous quadrature error.

There are three relevant radial conventions:

1. For the exact raw collar density divided by its exact continuous integral,
   mu=1. Positivity follows from the exponential and the cutoff
   (1-t)^3*(1+3t+6t^2) on its transition.
2. For a finite positive radial measure, mu is the sum of its weights. The
   `CollarWeight` quadrature weights divided by their own quadrature sum have
   mu=1 in exact arithmetic. For the actual stored floating values, certify
   their mass or use an enclosed upper bound; floating summation is not proof
   of exact equality. The multiplier proof also applies to this discrete
   radial measure, with exact continuous Gaussian smoothing retained.
3. For the continuous function `raw(r)/normalization` returned by `base`,
   where `normalization` is the constructor's quadrature value Q, the mass is
   mu=(integral_0^R raw(r)dr)/Q. It must be enclosed separately. Calling the
   density normalized does not establish mu=1 for the continuous integral.

The exact raw continuous integral is elementary (piecewise exponential times
polynomial), so this qualification is computable and not an existence gap.
Nonnegative support in [0,R] suffices throughout; for a signed radial measure
one can use total variation instead of mass and absolute multiplier bounds.

## Scope of Closure and Verification

The formula closes the source part of the analytic tail estimate for the
exact capped Gaussian, with either original discrete source-center weights
or the original continuous source-center measure, and either a normalized
continuous collar or a positive discrete collar with the stated mass factor.
Combined with the feasibility note's kernel bound it gives

    |Delta h_hat| <= 16*pi*|G_N|*K_R(D)*B_T,
    |Delta h_cov,ab| <= 16*pi*|G_N|*K_R(D)*B_T/z0^2.

The kernel algebra itself was not re-audited in this narrow source review.
Neither this result nor the exact symbolic check certifies the actual finite
Gaussian x quadrature, cap-split y quadrature, or standardized y cutoff used
by `ContinuumExterior.legs`. A finite atomic Gaussian approximation does not
inherit the capped Gaussian's H^n norm by substitution. Those errors require
their own propagated bounds, as do source-center/collar quadrature errors
when comparing a discrete calculation with the continuous target.

For a numerical certificate, enclose all constants outward, including a
positive lower bound on delta and ell for reciprocal powers, the intended
GAP convention (exact tanh(1/4) versus the stored binary value), W, mu, and
the kernel constant. Enclose final positive arithmetic and distinguish the
analytic tail from finite-domain integration and source approximation error.
No numerical certificate or practical cutoff size is asserted here.

The exact in-memory check verified q', q'', q''', all three logistic
derivative factors, all Pj expansions, all displayed Cj expressions, and
the Gaussian gamma/factorial prefactor identity for every a+b<=3. The
inequalities, endpoint extension, Fourier estimates, and normalization
conditions were checked by the derivations above, not floating samples.
