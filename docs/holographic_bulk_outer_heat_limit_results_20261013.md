# Wall-first heat outer remainder and a surviving joint-path contact

## Numerical evidence

Frozen report: data/derived/holographic-bulk-outer-heat-limit-v1/report.json
SHA256: 45d7044b34042adfc9b7e864d5e01cfa4943d3549d9473be592faf196f928d0f.
All five predeclared gates pass. Fresh full replay and five input hashes
match. Three focused tests pass. No full-project suite claim and no
failure in this batch. Production/test/replay sessions all terminated.

Independent elliptic and polar loop routes differ by at most2.300e-12
relative to the predicted finite coefficients. Angular64/96 refinement
is at most1.358e-15 on that scale. At ell=.003 the worst finite-limit
relative errors are5.567e-4 for sigma remainder and3.763e-3 for Delta.
These finite-regulator discrepancies exceed numerical quadrature errors.

For wall=.5*ell^2 and p=1, subtracting only the heat divergence leaves
the predicted additional sigma limit pi/(2sqrt2)=1.11072073454.
At ell=.003 the observed wall-first difference is1.11109416928,
a relative error3.363e-4 against that nonzero shift. This is the
predeclared regulator-order control, not a fitted subtraction.

## Independent finite-heat reduction

Use G=1 and unit Fourier source amplitude. Set a=(p ell)^2/4, s=sqrt(a),
Mn=integral_0^(2pi) cos^(2n)(nu) exp[-a cos^2(nu)]dnu.
The earlier loop measure is d^2u/(2pi)^2 and prefactor C0=16pi^2/sqrt2.
Elliptic coordinates u_L=(p/2)cosh(mu)cos(nu),
u_T=(p/2)sinh(mu)sin(nu) give Q=p cosh(mu). With t=sinh(mu),
the heat factor is exp[-a(1+t^2+cos^2(nu))]. Define

    I0=integral_0^infinity exp(-a t^2)dt=sqrtpi/(2s)
    I1=integral_0^infinity exp(-a t^2)/(1+t^2)dt
      =pi*exp(a)*erfc(s)/2
    I2=integral_0^infinity exp(-a t^2)/(1+t^2)^2 dt
      =(1/2-a)*I1+sqrtpi*s/2.

The wall=0 sigma integral is
-p*exp(-a)/(2sqrt2)*(M1 I0-M2 I1). The anisotropic constant
Delta=C0_LL-C0_TT is p*exp(-a)/sqrt2 times
(M0-2M1)I0+M2(2I1-I2). This gives the frozen closed formulas.

Numerical subtraction is performed before evaluation:
exp(-a)M1-pi=integral cos^2(nu) expm1[-a(1+cos^2(nu))]dnu.
Also M0-2M1=2pi exp(-a/2) I_1(a/2), where this I_1 is the
modified Bessel function, not the radial integral above. The script
uses scipy.special.ive to evaluate this positive expression stably.
Thus neither formula subtracts nearly equal divergent output numbers.

As ell->0 after wall->0,

    sigma-sigma_div -> 3pi^2*p/(16sqrt2)
    Delta -> 9pi^2*p/(16sqrt2)
    sigma_div=-pi sqrtpi/(2sqrt2 ell)
    epsilon_L=Delta/(2ip) -> -9i*pi^2/(32sqrt2).

These equal the independently derived boundary coefficients
sigma_b=C*pi^2*p/16 and epsilon_b,L=-3i*C*pi^2/32, C=3/sqrt2.
No coefficients are fitted. Exact angular formulas apply only at
wall=0; positive-wall controls use the existing exact polar expression.

## Exact-source bounds and regulator-order qualification

Internal read-only analytic reviewer Rawls,
01a13567-5339-7623-8e28-f64d26621558, independently derived both exact
formulas and the following bounds. Review completed and agent closed.
No reviewer numerical run or external review is claimed.
Let k_sigma=3pi^2/(16sqrt2), k_Delta=9pi^2/(16sqrt2).
There are constants independent of p>=0 and ell>0 such that

    |sigma_0-sigma_div-k_sigma*p| <= K_sigma*ell*p^2
    |Delta_0-k_Delta*p| <= K_Delta*ell*p^2.

Here subscript0 denotes WALL zero, not momentum zero. For the first
bound, subtract the exact formula to get p/(2sqrt2) times

    (sqrtpi/(2s))*(pi-exp(-s^2)M1)
       +(pi/2)*(M2 erfc(s)-3pi/4).

Use |pi-exp(-s^2)M1|<=7pi*s^2/4 and
|M2 erfc(s)-3pi/4|<=(3pi/4)(1+2/sqrtpi)*s.
For Delta also use |M0-2M1|<=pi*s^2, M2<=3pi/4,
s^2 erfc(s)<=s, and exp(-s^2)<=1. Every bracket error is O(s)
uniformly. The p=0 scalar remainder is zero by continuity.

For vector momentum P, epsilon_i=(P_i/p)*Delta/(2ip), so the
component error is <=K*ell*p. Define exact-source moments
M_(k,r)=(2pi)^-2 integral (1+p)^k p^r |Jhat(P)|d^2P.
For J in C_c^infinity(R^2), inverse transformation gives global
tangential Ck error <=K_sigma*ell*M_(k,2) for sigma remainder and
<=K*ell*M_(k,1) for epsilon. The bounded directional multiplier at
P=0 is integrable. These are exact smooth-source results, not statements
about a quadrature of delta-function sources or a periodic zero mode.

The positive-wall sigma difference is

    sigma_zeta-sigma_0=N*zeta*integral E*W d^2u,
    N=2sqrt2, W=1/2-2u_L^2/Q^2.

At p=0, W*=sin^2(theta)/2. Since4u^2<=Q^2<=4u^2+p^2,
0<=W-W*<=min(1,p^2/(4u^2))/2. For zeta=c ell^2, fixed c>=0,
rho=ell*p, Gaussian integration yields

    |sigma_zeta-sigma_0-c*pi/sqrt2|
       <=Kc*rho^2(1+log(1/rho)) for0<rho<=1,
       <=Kc forrho>=1,
       <=Kc*ell*p globally.

Thus the added local sigma field is c*pi*J/sqrt2. Epsilon needs a
SEPARATE estimate, not division of the sigma bound. With
Aloop=-2(u_L^2-u_T^2)+p^2/2, the exact primitive identity is

    Delta_zeta-Delta_0=2N*zeta*integral E*Aloop/Q^2 d^2u
                       -zeta^2*p^2*sigma_zeta.

Subtract the angular-zero-mean -cos(2theta)/2 from Aloop/Q^2.
The remainder is bounded by min(1,p^2/(4u^2)). Also
|sigma_zeta|<=K exp(-rho^2/4)*(ell^-1+zeta*ell^-2).
After division by2p, these bounds imply

    sup_p>0 |epsilon_zeta,L-epsilon_0,L|
         <=K(c*ell+c^2*ell^2+c^3*ell^3) ->0.

Multiplication by exact Jhat gives the same conclusion in every
tangential Ck. For this path the extra boundary Lie tensor therefore
has leading compact metric -2c*pi*J*I/sqrt2, with its associated
PBH quadratic Hessian term. It changes source-supported boundary data;
it is not a fixed-boundary proper gauge transformation. No conclusion
for arbitrary joint paths or a uniform horizon limit is claimed.

## Scope and next requirement

This matches the outer remainder, not its full physical action. A local
sigma term left by another regulator path changes boundary data unless
the associated reference/contact prescription is changed consistently.
It cannot be discarded merely because it is momentum independent.

Keep the exact finite-regulator remainder in the patched metric. The
divergent vector in a shrinking collar remains present at every finite
regulator. Its source/reference and QES pairings must still be evaluated;
pointwise interior disappearance does not show that its charge vanishes.
Global admissibility, physical mixed inverse, complete modular surface
term and full order-G entropy remain open. No novelty claim is made.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_outer_heat_limit.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_outer_heat_limit.py -v
```
