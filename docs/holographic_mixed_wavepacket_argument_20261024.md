# Finite-source mixed entropy: conformal weights and Wick reduction

2026-10-24. New extension of the mixed-preparation work. The primary-limit
formula proposed last turn is ALREADY contained in the October1
[four-point entropy interface](holographic_fourpoint_entropy_argument_20261001.md).
Use that as a frozen benchmark; do not count its rediscovery as a new result.
The new task is the smooth finite-T wavepacket and control of its limit.
The last goal turn was progress: it fixed the ensemble and actual contour.

## State, approximation and coordinates

Keep Delta=3/2, a real generalized-free boundary scalar, AdS radius1,
interval |phi|<alpha=pi/4, and the exact affine vacuum/wavepacket mixture
with probability p. The requested observable here is ONLY its leading
G=0 quadratic relative-entropy coefficient:
`D(rho+p d||rho)=p^2 Q_T+o(p^2)`. Neither full finite-p entropy nor the
order-G correction is calculated by these formulas.

The ket insertion is the frozen mixed pilot's
`B_T=integral_0^2 dt j(t) integral dphi/(2pi) O_cyl(-T-t,phi)`,
`j(t)=exp(-t-1/t-1/(2-t))`. With zeta=exp(-T-t+i phi), define

```
Rint=tan(alpha/2), w=i(zeta-1)/(zeta+1),
eta=(Rint+w)/(Rint-w),
u=log|eta|, theta=-arg eta in(0,pi).
```

The upper reflected bra has thermal angle theta and the lower ket has
angle2pi-theta; both have coordinate u. Bra and ket source points are
integrated independently. The positive-gap argument applies uniformly to
all endpoints when T>2 atanh(Rint), not only individually reflected pairs.

Let q=log eta and z=log zeta be complex coordinates. Direct differentiation
gives the scalar-primary conformal factor

```
J=|dq/dz| = 2 sin(alpha)|zeta|/|1-2 cos(alpha)zeta+zeta^2|,
O_cyl=J^Delta O_thermal.
```

The thermal two-point function is
`G(du,dtheta)=[2(cosh(du)-cos(dtheta))]^(-Delta)`, with the analytic branch
fixed by positive Euclidean separations and continued in real modular time.
This is the known vacuum conformal map, not a fitted propagator.

Use the exact primary amplitude `b0=exp(-Delta T)I(Delta)`, where
`I(omega)=integral j(t)exp(-omega t)dt`, to condition the source measure:

```
dnu_T = [j(t) exp(-Delta t)/I(Delta)] dt dphi/(2pi)
        * (2 sin(alpha))^Delta / |1-2 cos(alpha)zeta+zeta^2|^Delta.
```

It is the original source weight J^Delta divided by b0. This is a known
normalization change, not optimization of any entropy coefficient. Its
two-point norm Zbar equals the earlier mode result Z/|b0|^2 and is >=1.

## Four independent legs reduce to two two-leg integrals

The verified mixed modular trace shifts one pair by half a thermal circle
and by real modular flow. At modular time s let sigma=2pi s. For source
points i,j define

```
Zbar = integral dnu_i dnu_j [2(cosh(u_i-u_j)-cos(theta_i+theta_j))]^(-Delta),
P_same(s) = integral dnu_i dnu_j
 [2(cosh(u_i-u_j)+cos(theta_i-theta_j+i sigma))]^(-Delta),
P_opposite(s) = integral dnu_i dnu_j
 [2(cosh(u_i-u_j)+cos(theta_i+theta_j+i sigma))]^(-Delta).
```

For the real reflected rank-one source, the two equal-side contractions
are conjugates, as are the two opposite-side contractions. Relabeling i,j
makes P_same real. The unflowed same-copy Wick contractions give Zbar^2.
Consequently the centered modular correlator and desired coefficient are

```
C_T(s)/Zbar^2 - 1 = (|P_same(s)|^2+|P_opposite(s)|^2)/Zbar^2,
Q_T = (1/2) integral_R ds [pi/(2 cosh^2(pi s))]
                         (|P_same|^2+|P_opposite|^2)/Zbar^2.
```

The -1 cancels only the within-copy vacuum contraction. Removing both
crossed Wick contractions would incorrectly erase the free entropy.
There are no extra Bose factors: all three Wick pairings have been
enumerated once. Complex conjugation is essential; squaring P_opposite
without it is a deliberate negative control.

The reflection and source reality make the integrand even in s. Set
`y=tanh(pi s)` on the positive half-line. Then

```
Q_T=(1/2) integral_0^1 dy (|P_same(y)|^2+|P_opposite(y)|^2)/Zbar^2,
G_cross(y;du,v)=[(1-y^2)/2]^Delta
 * [(1-y^2)cosh(du)+(1+y^2)cos(v)-2 i y sin(v)]^(-Delta).
```

For same-side v=theta_i-theta_j, the real part of the denominator is
positive. For opposite-side v=theta_i+theta_j in(pi,2pi), its imaginary
part has a fixed nonzero sign for y>0; at y0 the denominator is positive.
Thus the principal complex power is the continuation of the Euclidean
branch without crossing its cut. The sign of s reverses by conjugation.

## Uniform free-field control of the primary limit

Fix T0=1, greater than Tcrit. For every T>=T0, set r0=exp(-T0),
m0=tanh(T0/2) and

```
delta0=atan[m0(m0^2-Rint^2)/(2Rint)] >0,
theta_i >= pi/2+delta0,
M0=(2 sin(alpha))^Delta/(1-r0)^(2Delta),
integral dnu_T <= M0.
```

These follow from the source-support proof and factoring the conformal
denominator into (1-exp(i alpha)zeta)(1-exp(-i alpha)zeta). At s0, the
equal-side propagator is <=2^(-Delta) and the opposite-side propagator is
<=[4 sin^2(delta0)]^(-Delta). Since Zbar>=1, a uniform majorant is

```
B0=M0^4 * [2^(-2Delta)+(4 sin^2(delta0))^(-2Delta)],
0 <= C_T(0)/Zbar^2-1 <= B0.
```

In the positive generalized-free representation, the reflected Euclidean
preparation and strictly separated four-point functions define the relevant
modular L2 vector. Its norm squared is C_T(0). Cauchy-Schwarz for real
modular evolution gives |C_T(s)|<=C_T(0). Here the explicit Wick reduction
also gives C_T(s)/Zbar^2>=1, so the centered integrand is bounded by B0.
Equivalently, first use this at a faithful positive regulator and pass to
the usual generalized-free Euclidean/modular representation with the
finite separated correlator norm. This relies on that established
representation; it is not a theorem about an arbitrary interacting CFT
or gravitationally dressed local algebra.

The real-modular tail therefore obeys the analytic bound

```
0 <= Q_T(|s|>L) <= (B0/2)[1-tanh(pi L)] <= B0 exp(-2pi L),
```

uniformly for T>=1. B0 is deliberately conservative, not a fitted error
estimate. The y quadrature covers the entire real-s domain; its numerical
error still needs convergence checks, not this tail bound alone.

As T->infinity, u->0 and theta->pi-alpha uniformly on the compact source
support, while dnu_T converges uniformly relative to the normalized
time/angle measure to (2 sin(alpha))^Delta. Thus Zbar->1 and at each fixed
real s the two crossed integrals approach the primary pair contractions.
The integrable majorant B0 times the modular weight allows dominated
convergence: Q_T tends to the known Q_primary. This establishes the
quadratic-coefficient limit under the stated free-field/modular assumptions,
which trace-distance convergence alone did not provide. It supplies no
useful quantitative rate in T, no nonlinear entropy remainder, and no
uniform exchange with a G expansion.

## Existing primary benchmark, not a new discovery

The October1 formula is `Q=(1/2)integral_0^1[F(z,z)-1]dy`,
`z=sin(alpha)^2(1-y^2)`. Substitution of
`F0-1=z^(2Delta)+(z/(1-z))^(2Delta)` gives the candidate from the previous
turn identically. At alpha=pi/4, Delta1.5 it is
`3pi/8-34/35=0.206668673667601035852...`. Its small-alpha leading term is
`16 alpha^6/35`, the same as the saved `theta_interval^6/140` with interval
width theta_interval=2alpha. Use the existing source audit and independent
bulk spectral comparison as prior evidence, not as a new independent run.

## What remains after a successful pilot

A passed finite-source calculation would establish a leading mixed-state
normalization/contour benchmark. The original goal still needs the actual
published pure-source volume/surface reproduction and the complete
interacting metric, shape, matter, normalization, counterterm and gauge
ledger. Do not append those pieces to a complete four-point result and
double count them. The order-G prescription must explicitly retain fixed
bare mass, or label a change to fixed physical dimension and include the
conversion; the older primary interface chose fixed physical dimension.
