# Complete Metric Boundary Distribution Domain

October 4, 2026. Close the distributional hypotheses of the full tensor
boundary calculation, including every subleading radial structure. This
supplements, rather than alters, the frozen
[metric boundary protocol](holographic_bulk_metric_boundary_protocol_20261004.md).

## Uniform Analytic Expansion and All Moments

The complete scalar generating function has an explicit uniformly
convergent large-circle expansion. On |Z|=R>=2, with upper/lower values
at the negative axis, put w=1/Z. Then

```text
sqrt(Z-1)sqrt(Z+1)=Z sqrt(1-w^2),
acosh Z=log(2Z)+log((1+sqrt(1-w^2))/2).
```

The second logarithm and every other rational/algebraic factor in g have
convergent Taylor series for |w|<1. The first logarithm is bounded by
log(2R)+pi on this circle. Differentiating a fixed number of times
preserves uniform polynomial-log remainder bounds. This proves the
complex-circle control required by the contour moment argument; it is
not merely a positive-real-axis asymptotic assertion.

Independently regenerate g's series from these EXACT factors, reconstruct
all ten radial coefficient combinations, and compare their leading terms
with the frozen boundary report. The earlier-observation reflected tail
of each combination is minus the corresponding polynomial combination
from the frozen full causal tensor, divided by (Z^2-1)^(9/2).
Generate the combined polynomials exactly BEFORE evaluating at large Z.
This prevents cancellation from obscuring the actual tail powers.

For a family with Euclidean leading decay log(Z)/Z^p or faster, every
moment of degree 0,...,p-2 is zero: the large-circle integral is
O(R^(n+1-p) log R) and tends to zero. The canonical analytic boundary
values include all endpoint terms. Finite-radius contour integrals plus
the exact tail provide independent numerical controls; they do not define
the moments by fitting the desired zero. For the two leading families,
the extra surviving moments are already frozen in the boundary report.

Check every subleading lower moment at radius3 to 1e-30 absolute at
60-digit precision. Require all exact tail decay powers >=p, and >=p+1
for the two leading nonlogarithmic families. The endpoints are finite-order
analytic distributions. Their action on a compact Taylor remainder is
bounded by finitely many test derivatives, so no untested absolute-value
integral through a singular endpoint is used.

## Dilation Remainder and Derivatives

The leading families have moments through p-1 and tails O(|Z|^(-p-1));
the other families have zero moments through p-2 and tails at least
O(|Z|^-p). Split the Taylor remainder at |Z|=1/epsilon. For the leading
families, scaled by epsilon^(-p), the error is
O(epsilon(1+|log epsilon|)) in a fixed finite test seminorm. The
subleading families multiplied by epsilon^-q have p-q>=2 and are
O(epsilon^(p-q)(1+|log epsilon|)) before division by the leading epsilon.
A conservative squared-log bound is also sufficient and does not change
the limit. No pointwise null-front estimate is substituted for this step.

Euler differentiation changes a coefficient distribution C(Z) to
-q C-Z C', whose nth moment is (n+1-q)M_n. Integration by parts bounds
the derivative remainder with one extra finite test derivative. The
smooth displacement Z=c/epsilon+b epsilon and all tensor prefactors have
uniform derivatives on compact interior observation sets. Thus the
radial-scale derivative and the first observation derivative needed for
metric Cauchy data obey the same vanishing remainder. Higher fixed
observation derivatives require correspondingly higher seminorms.

The order is analytic causal boundary value first, then radial exhaustion
in distribution test norms. No arbitrary simultaneous imaginary-time and
radial cutoff limit is asserted.

## Uniform Actual Source Expansion

For the actual smooth compact j, set b_source=x+epsilon*u in the exact
future-root integral. With r=sqrt(1+u^2),

```text
epsilon*q_A=-pi/8 integral_R du
 [epsilon^2 j_ss/r^3 -3epsilon j_s/r^4 +3j/r^5],
j and its derivatives evaluated at (t+epsilon*r,x+epsilon*u).
```

The leading integral int du/r^5=4/3 gives A=-pi*j(t,x)/2.
The temporal first-order Taylor term in 3j/r^5 cancels the leading
-3epsilon*j_s/r^4 term exactly. The spatial first-order term is odd.
Second-order Taylor remainders are bounded using the integrable weights
r^-3 and u^2*r^-5. This proves q_A-A/epsilon=O(epsilon) uniformly in
every fixed tangential C^M norm. The same argument applies after any fixed
number of source derivatives because j is smooth with compact support.

The exact radial equation
(epsilon partial_epsilon-1)(epsilon partial_epsilon+1)q_A
=epsilon^2 H_zz[q_A], together with H_zz=O(epsilon log epsilon),
then gives q_A=A/epsilon+B epsilon+O(epsilon^3 log epsilon) with the
corresponding differentiated remainder. The scalar wave equation fixes
B=Box_boundary A/4. This supplies the source seminorm and scale-derivative
estimates used in the radial flux, not only its pointwise boundary value.

## Metric Data and Claim Ceiling

These estimates give the actual causal radial flux -H[q_A]. Combined
with the zero initial value and zero temporal-source first jet of the
specified causal inverse, the fixed-fold response has the same value and
first Cauchy jet as -alpha H[q_A]. The canonical action coefficient
-16piG then gives the particular metric (3G/sqrt(2))H[q_A] as its local
Cauchy data. The independent review must check the finite Stokes signs,
contact domain, and this conclusion before closeout.

This is not an off-slice equality, a homogeneous-graviton completeness
identity, or an identification of the physical dressed metric operator.
Noncompact prepared pairing, surface/gauge terms, modular endpoints,
state mapping and the complete entropy sum remain required.
