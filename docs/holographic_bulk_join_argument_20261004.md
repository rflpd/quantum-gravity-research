# Actual Isolated Cap Join: Argument and Scope

October 4, 2026. This advances the unchanged
[bulk-reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md).
The [protocol](holographic_bulk_join_protocol_20261004.md) preserves all
prospective numerical choices and failures. The
[independent analytic review](holographic_bulk_join_review_20261004.md)
supplies the complete discontinuity and its distributional/domain proof.
The [implementation](../scripts/holographic_bulk_join.py) evaluates it
for the actual compact source, not a scalar oscillator surrogate.

## Which Join Is Calculated

Use the complete trace-reconstructed fastest Landau TT inverse G2 from
the preceding audits, without the canonical32piG multiplier. In
Lorentzian Rindler coordinates, N=r^2-1 and
g=diag(-N,1/N,r^2). With observation-first ordering,

```text
J_eta,mn = i integral r dr dY
  [U_mn^{tb}(T-i eta) partial_b F(+i eta)
   -U_mn^{tb}(T+i eta) partial_b F(-i eta)].
```

Both source time derivatives and spatial derivatives are retained at
finite eta. The reflected source has Ft(0)=0, not Ft(i eta)=0. Replacing
both source gradients by their initial values defines a distinct
finite-regulator proxy, also calculated and kept in the report.

The common removed limit is the specified covariance's isolated join

```text
J_mn = integral r dr dY C2_mn^{tb}(T;0,r,Y) partial_b F(0,r,Y),
C2=i(U_upper-U_lower).
```

It enters `h_cap=3G(H_L[F]+J)` when the cap's spatial limits are controlled.
That statement is not an identification with a complete interacting
Lorentzian state response, nor permission to replace this covariance by
a homogeneous Einstein mode sum. Its gauge and tensor coordinates are
fixed. Individual J components are not observable entropy coefficients.

## Actual Source and Independent Coordinates

The compact cylinder source j(s)=exp(-s-1/s-1/(2-s)),0<s<2, is uniform
in angle, at Euclidean times plus/minus(s+.5), with the frozen conformal
weights. Its angular integral can be done exactly. Set a=tan(pi/8),

```text
U=((1+a^2)r coshY+(1-a^2)sqrt(N)cosht)/(2a),
V0=sqrt(N)sinht, V2=U^2+V0^2-1,
A_plusminus=Ucosh(s+.5) +/- i V0sinh(s+.5).
```

Then F is the integral over j(s) of the sum of
`(2A^2+V2)/(16(A^2-V2)^(5/2))`. Differentiation gives the initial and
complex-time gradients and Hessians. The two terms must be kept
separately at complex time; twice a real part is not an analytic
continuation. The global result is independently checked against the
previous plane-source quadrature, and gradients against high-precision
differentiation. The Hessian is checked by differentiating the gradient
and by its scalar equation. Production uses64 source nodes; a retained
32-node coarse control misses the1e-7 gradient target, whereas64-to96
passes. No source normalization or profile is changed.

## Compact Causal Domain

At an observation(T,rx,Yx) with0<T<arccoth(rx), put
K=sqrt(1-(rx^2-1)sinh(T)^2). An initial-slice H2 isometry makes the
invariant Z=Kcosh(chi). The complete causal support is the ball
chi<=acosh(1/K), strictly inside the wedge. It encounters neither the
conformal boundary nor the antipodal cut Z=-1. Its exact coordinate
bounds are

```text
coth(arccoth(rx)+T) <= r <= coth(arccoth(rx)-T),
|Y-Yx| <= asinh(sqrt(rx^2-1)sinh(T)/rx).
```

At(.2,2.4,.35), chi_c=.4713176023, and the center is1.6387756455 from
the wedge boundary. The rectangle[1.2,6]x[-2,2] contains the entire
support. The two smooth polar windows used for the numerical limit are
one through chi=.55 or.65 and zero by.8 or.95, respectively. Both equal
one on a neighborhood of the causal support. The exact polar Jacobian
`r dr dY=X2 sinh(chi) dchi dtheta` is independently differentiated.

The review proves an integrable exterior O(eta) bound using the complete
kernel falloff and the source gap, including the integrable square-root
Rindler-coordinate behavior at r=1. On a compact null collar the kernel
is a finite-order distribution with a regular transverse coordinate.
Convergence of the source endpoint jets in smooth-test seminorms then
proves that the exact endpoint and initial-data proxies have the same
limit, with no added endpoint contact. Each chosen window and the full
slice also have that same limit. These arguments are for the isolated
pre-boundary join, not uniform at T=arccoth(rx), infinite boost, or under
a later product of causal distributions.

## Regulator-Free Evaluation

On K<=Z<=1 the hypergeometric part of the complete g is real analytic.
Reconstruction of ALL corrected tensor coefficients gives an algebraic
discontinuity, with smooth tensor coefficients multiplying

```text
w0=(1-Z)_+^(-1/2),
w1=2 partial_Z w0,
w2=(4/3) partial_Z^2 w0.
```

The exact five coefficients and tensor structures are displayed in the
review, equation(6), and implemented without geodesic-vector poles in
the smooth coefficient functions. This is the discontinuity of the
complete kernel in this domain, not replacement of the Euclidean inverse
by an isolated scalar/projector branch. Integrating its pointwise
timelike values alone would diverge and omit the fixed null-shell terms.

After angular integration with the actual initial gradients, let h_j(Z)
be the three smooth coefficient functions. Their integrals against w_j
are canonical Hadamard finite parts. For example,

```text
FP integral_K^1 h(Z) w2 dZ
 = integral_K^1 [h(Z)-h(1)-(Z-1)h'(1)]/(1-Z)^(5/2) dZ
   -2h(1)/(3(1-K)^(3/2))+2h'(1)/sqrt(1-K).
```

Rather than numerically subtract nearly equal endpoint values, expand
h_j in Chebyshev polynomials of v=(1-Z)/(1-K). For each polynomial
`T_n(2v-1)=sum_k p_k v^k`, its EXACT finite-part moment is

```text
(1-K)^(1/2-j) sum_k p_k/(k+1/2-j).
```

Integer polynomial coefficients and Fraction arithmetic avoid loss from
cancellation of large floating coefficients. Constant, linear and
quadratic moments are separately tested. Degrees12,20,32 and independent
angular refinement test the approximation of the smooth functions, not
the singular distributions. The half-integer extension is fixed by the
analytic covariance; no adjustable contact, coefficient or fitted eta
extrapolation enters this route.

The finite-part result is compared with the independent small-imaginary
regulator integrals and both windows. Those converge toward it with the
expected O(eta) behavior. Spectral refinement gives numerical stability,
not an interval-certified rounding error for the final digits. The
analytic O(eta) constant is finite but unevaluated.

## Nonzero Join and Small-Time Check

At(T,rx,Yx)=(.2,2.4,.35), the computed components, ordered as
(tt,tr,tY,rr,rY,YY), are approximately

```text
(-1.53766709e-5, -8.36382579e-6, -7.18310016e-6,
 -4.38125354e-6, -3.42918414e-6, 1.01516393e-4).
```

The unfitted spectral calculation, independent regulator comparison and
trace control establish an evaluated isolated join in the specified
model/prescription. It is not legitimate to set this join to zero.

There is a separate analytic nontriviality argument. The full TT
short-distance symbol and source transversality give, for reflection-even
data and spatial indices,

```text
J_ij(T,x)=-N T^2/2 [D_iD_jF0-gamma_ij D^2F0/2]+O(T^4).
```

The actual radial, decaying, positive global source cannot have an
identically vanishing spatial traceless Hessian: a radial solution of
that condition on H2 is A coshR+B, and decay would force it to zero.
The parent independently tested the small-time coefficient using the
full finite-part kernel atT=.1,.05,.025. Relative errors decrease by
approximately four with each halving, as the displayed remainder
predicts. This is not a proof of a nonzero component at every spacetime
point or a nonzero net contribution after the selected causal fold.

## Direct Cap Ward Check

On the frozen finite cap, independently integrate U:H[F] with the actual
source Hessian and all six faces. In Lorentzian components the paired
index Wick factors cancel in the scalar volume contraction; the temporal
flux has the additional i. The time faces use F at the actual complex
endpoints. The54-point volume/face relative discrepancy is3.44347e-7,
passing1e-5 after a preserved36-point failure. Replacing those endpoint
gradients by F(0) gives a4.23687% error in the time flux at eta=.12.
This validates the finite cap identity and sign, not its full removed
contour limit or a later singular product.

## Remaining Goal Work

The original selected placement still contains
`-9G/(32pi) integral(H[F]+J):H[c_f]`, with unit composites dividing by
two and the source-variation minus sign separate. The next calculation
must retain this nonzero J and the vertex-region label in the SHARED
regulated contour. The pre-boundary formula does not cover the entire
modular integration range: at K=0 causal support reaches the boundary.
Either extend that response with boundary/constraint terms controlled,
or evaluate the jointly regulated cap-and-causal fold before separating
limits. An artificial early-time truncation would change the goal.

Only after that qualification may the fixed bare current/charge inputs
be assembled into the selected diagram with its surface term. Full
interacting ledger, state matching, independent feasibility and unfitted
bulk-sum comparison remain required. The goal stays ACTIVE. No full
order-G entropy, empirical evidence, new physics or unification is claimed.
