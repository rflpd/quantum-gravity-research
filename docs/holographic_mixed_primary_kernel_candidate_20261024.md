# Candidate primary-limit mixed Hessian: next independent challenge

2026-10-24. Exploratory parent derivation while the contour review runs.
This is NOT included in the completed pilot gates, not independently
reviewed yet, and not a computed order-G coefficient. It is a concrete
candidate to challenge in the next turn rather than an unexecuted generic
plan. Do not compare it to a different frozen source/replica coefficient.

## Proposed static primary specialization

For a cylinder interval |phi|<alpha, take the normalized GLOBAL primary
excitation at Euclidean past/future infinity. Under the Cayley/thermal
maps used in the support supplement, its insertions have spatial thermal
coordinate u=0 and angles

```
a=(pi-alpha)/(2pi), b=(pi+alpha)/(2pi).
```

The proposed leading generalized-free thermal two-point function is
`[2(cosh(delta u)-cos(delta theta))]^(-Delta)`. Fixed external conformal
weights cancel in the four-point/normalization ratio for these insertions;
that cancellation and the operator transport need an independent check.
The same-pair contraction cancels the exact normalized -1/2 subtraction
in Q. The remaining two Wick contractions would give

```
Q_primary(alpha,Delta)
 = (1/2) integral ds [pi/(2 cosh^2(pi s))] *
   { sin(alpha)^(4Delta)/cosh(pi s)^(4Delta)
     + [2 sin(alpha)^2/(cosh(2pi s)+cos(2alpha))]^(2Delta) }.
```

The first term pairs equal sides between the two mixed insertions; the
second pairs opposite sides. The expression is proposed for the static
affine PRIMARY/vacuum probability path at G=0, in the leading generalized-
free theory. Its derivation must not be presented as the finite-T
wavepacket calculation or full interacting CFT result. This coordinate
representation has positive interpair gaps for alpha<pi/2; approaching
the endpoint needs separate domain analysis.

With t=pi s and y=tanh(t), the same candidate becomes

```
Q=(1/4) integral_-1^1 dy *
 { sin(alpha)^(4Delta) (1-y^2)^(2Delta)
   + [sin(alpha)^2 (1-y^2)/(cos(alpha)^2+sin(alpha)^2 y^2)]^(2Delta) }.
```

At alpha=pi/4, Delta=3/2, elementary integrals predict

```
Q_same=1/35,
Q_opposite=-1+3pi/8,
Q_total=-34/35+3pi/8=0.206668673667601035852062697301... .
```

A first SymPy exploration integrated the y-expression and returned these
values. That confirms algebra for the proposed integrand, not its physical
state dictionary. The source, exact expression, and evaluation method are
recorded here; no claimed prospective gate was chosen after that output.

For small alpha this candidate behaves as
`sqrt(pi) Gamma(2Delta+1)/(2 Gamma(2Delta+3/2)) * alpha^(4Delta)`;
at Delta1.5 the coefficient is16/35. This is a prediction for an
independent OPE/modular check, not yet evidence of agreement with one.

## Required next checks before promoting the candidate

1. Independently derive both operator locations, modular-time convention,
   external primary weights and both Wick pairings from the mixed density
   kernel, including the vacuum contraction and normalization subtraction.
2. Confirm the same static primary family and normalization against an
   independently obtained small-interval/OPE calculation, without reading
   a number and fitting a coefficient to it.
3. Evaluate the real-time and compact-y integrals independently with
   explicit integration/domain bounds; compare the special closed form.
4. Derive the finite-T source weights and wavepacket integral separately.
   Establish a uniform limit before treating its convergence as an entropy
   approximation to this primary expression. Trace-distance convergence
   alone is insufficient.

The result could provide a useful G=0 normalization/contour benchmark.
It would not complete the order-G ledger, reproduce the published pure
graviton contribution, demonstrate novelty, or bridge quantum gravity.
