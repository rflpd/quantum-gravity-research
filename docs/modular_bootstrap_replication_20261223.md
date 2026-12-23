# Modular bootstrap replication and decision, 23 December 2026

**Question.** How far above the vacuum can the lightest non-vacuum
primary sit in a two-dimensional theory satisfying modular crossing?
A smaller upper bound excludes more proposed spectra. A gravitational
interpretation requires additional assumptions about a holographic dual.
This project has no observation of black holes or evidence for a unique
theory of gravity from this calculation.

## Main result from the boundary problem

We recover the November preprint's leading large-c constant
**Λ = 9.126634025564685...** by solving for a boundary location.
The input is the one-parameter Dirichlet problem (6.14) in
[sections 6.5–6.6](https://hexagonmath.org/pdf/2611.00174v1#page=31).
The output agrees with [Theorem 1](https://hexagonmath.org/pdf/2611.00174v1#page=5).
This is a reproduction of the constant and its tangency mechanism.
The proof of its optimality for the functional class requires more.

### Derivation for arbitrary slit length

Write b = x+iy, |y| < 1/2. Cut the real line at |x| ≥ s > 0. Let U
be harmonic, continuous at finite boundary points including the tips,
even under b → −b and complex conjugation, with at most linear growth
at the ends. The outer edges have value zero and the slit lips have
value −2π|x|/3. Define a = πs locally in this section.

The strip maps by sinh(πb) to the plane cut along the imaginary rays
starting at ±i. Evenness identifies opposite points, so squaring gives
a plane cut on (−∞,−1] and [sinh² a,∞). The even harmonic expansion at
the origin descends through the branch point. The map

    w = sinh²(πb),     q = sqrt((sinh² a − w)/(1+w))

then gives the right half-plane. On the boundary q = iv the data are

    f(v) = −(2/3) acosh(cosh(a)/sqrt(1−v²))   for |v| < 1,
           0                                 for |v| > 1.

The singularities at ±1 are integrable logarithms. Linear growth in the
strip permits at most logarithmic growth there, excluding extra point
sources. Regularity at the tips excludes singular terms at q = 0. For
real q > 0, subtract f(0) inside the Poisson integral. Since f(v)−f(0)
is O(v²) near zero, dominated convergence gives the inward derivative

    (2/π) ∫₀^∞ [f(v)−f(0)]/v² dv = 4/(3π) [a−I(a)].

Here I is the integral from 0 to 1 of
[acosh(cosh(a)/sqrt(1−v²))−a]/v². Substitute v = tanh t, integrate by
parts with primitive 1−coth t (endpoint terms vanish), then set y = exp(−2t).

    I(a) = ∫₀^∞ cosh(a) exp(−t)/sqrt(cosh²(a) cosh²(t)−1) dt
         = ∫₀¹ dy / sqrt((1+y)² − 4y/cosh²(a)).

For x approaching s from below, q is asymptotic to
sqrt(2π tanh a) sqrt(s−x). The smooth Cardy line contributes no
square-root term. Thus the coefficient of sqrt(s−x) in U(x)+2πx/3 is

    γ(s) = 4/(3π) sqrt(2π tanh a) [a−I(a)].

I decreases strictly with a. The program encloses the sign change by
110 bisections from [1/8,1] using validated complex quadrature, with
branch checks, at 60 and 100 decimal digits. It obtains
s = 0.28054992616959006357... and converts using the paper's scaling
t = (c−1)s²/3, hence Λ = 1/(1/12+s²/3). The solver has no target
constant or published slit length in its search. Those values were
known to the author.

As a separate algebraic check, put d = 1−2/cosh² a. An antiderivative
is log(y+d+sqrt(y²+2dy+1)). Evaluation gives I = log(1+coth a),
so a−I = log(sinh a). An internal reviewer derived the same coefficient
from the boundary data before seeing the code, using the suggested
squared-sinh mapping. These arguments share the boundary model.
We found the numerical tip examples in section 6.6. We make no priority
claim for the general formula.

| s | Published rounded coefficient | Calculated |
| ---: | ---: | ---: |
| 0.24 | −0.16 | −0.160857 |
| 0.275 | −0.02 | −0.022058 |
| 0.285 | 0.02 | 0.017687 |
| 0.32 | 0.16 | 0.156573 |

Direct real quadrature of the Poisson integral at b = 0 gives
−0.3887478720..., consistent with Figure 6. This final cross-check is
numerical. The paper treats the choice of slit in section 6.6 as
motivation. A zero of γ alone cannot prove the global bound.

## Independent finite certificate

[McMorrow, Result 1 and Table 1](https://zenodo.org/records/24628268)
report Δ₁ < 8.087718997 for c = 64 and P = 200 on 28 November 2026.
We fetched the [original PDF](https://zenodo.org/api/records/24628268/files/McMorrow_C3_modular_bootstrap_v1.pdf/content)
and checked the repository checksum. SHA256 of the downloaded PDF was
`c45d33d48c7ce22fa43e4f0c95467a10a9b0bfe481f0d12e92039aa2611430fc`.
Our P = 200 spectral inputs were committed in 7ebf51c before finding
this comparison, with matching hash in strict-p200.json. We checked
the statement against the PDF rather than relying on the rounded abstract.

Both use equal chiral central charges, a unique vacuum, no additional
currents, reduced thermal S-crossing, positive weights and no spin or
integrality constraints. Equations (1)–(7) in McMorrow agree after factoring
out the positive vacuum exponential. The 200 odd indices end at 399.
We used our own nodes and solution of the interpolation equations,
not the deposited coefficients. The [construction](modular_bootstrap_december_20261223.md#thermal-calculation)
shifts the first node by 1e−12 and proves a strict exclusion.

At 1400 digits the simple coefficient check failed. At 2000 digits
eight shifted quotient coefficients were strictly negative. This is a
failure of a sufficient criterion. For x measured from the shifted
first root, let Q(x) denote the quotient of degree 200. Every coefficient
of both (1+u)^200 Q(2/(1+u)) and Q(2+u) is strictly positive with interval
arithmetic. For u ≥ 0 these cover (0,2] and [2,∞). The leading transformed
coefficient gives Q(0)>0. The vacuum is strictly positive too. Therefore

    Δ₁ < 8.0877188851640 < 8.087718997.

The tiny difference is slack in two finite certificates. Neither is a
claim of exact finite optimality or an improvement on the infinite-order
estimate. The finite proof is independent of convergence of the numerical
seeds and assumes the correctness of the arithmetic implementation.

## Audit of what follows

* In the [November paper](https://hexagonmath.org/pdf/2611.00174v1#page=5),
  Theorem 2 concerns certification for the closure of the functional
  class at c ≥ 40. Theorems 3 and 4 give the obstruction below the edge.
  Theorem 5 and Corollary 6 supply the other direction through an explicit
  functional. The large-c threshold constants are not evaluated.
  We checked the dependence of the constant on the boundary data and
  a finite functional. We did not re-prove the mass estimates, analytic
  continuation for the full closure, or the attainment construction.
* [Appendix H](https://hexagonmath.org/pdf/2611.00174v1#page=121)
  separates interval evidence for attainment from empirical numerical
  extrapolations. Our November sampling of one inequality cannot verify
  that interval table. We have not replayed it or the later
  [companion proof files](https://github.com/cmbant/airy-edge-companion).
* In November equality between the best bound in the closed class and
  the infinite derivative limit was conjectural. The [December preprint](https://hexagonmath.org/2612.00849v1)
  claims equality and a sharper large-c correction. Its spin results
  have their own hypotheses, including additional computational checks
  for integer spin. We do not assume those results to obtain our finite
  bound. Neither the asymptotic slope nor a crossing solution by itself
  supplies a consistent interacting field theory.

## Extension assessment — resolving spin

The [P = 40 calculation](modular_bootstrap_december_20261223.md#follow-up-at-orders-40-and-200)
allows all real |J| ≤ Δ and fractional weights, with no stronger twist
restriction. It uses 40 thermal tests through degree 79 and 19 angular
tests through degree 39. The exact rational checks in
modular_bootstrap_controls.py expand each angular test in products of
the two chiral Laguerre bases. The full spin bootstrap includes further
equations. The certificate applies to spectra satisfying at least these
tests, with the stated vacuum. Adding levels cannot evade the witness.

### Why failure on fixed levels can sometimes imply a general bound

Here is a sufficient argument, conditional on specific regularity. Let
the thermal problem have an exact positive quadrature (t_i,w_i), and
a polynomial p vanishing there, positive elsewhere above the first
node, with positive leading coefficient. Assume the map taking a
thermal polynomial to its node values is onto. For the extra tests let
v be the vector of vacuum values and F(t,J) the vector of non-vacuum
values. Suppose the allowed spin sets are nonempty and compact at each
level with closed graph and locally bounded spins. Take continuous
tests with growth uniformly of lower degree than p at infinity.

All possible added moment sums on the fixed nodes form the compact
convex set v + Σ w_i conv{F(t_i,J)}. If it contains zero, this quadrature
with split positive weights attains the same gap for these finite tests.
If it misses zero, strict separation gives a combination B with

    M = V(B) + Σ w_i min_J B(t_i,J) > 0.

Choose a thermal polynomial r with values
−min_J B(t_i,J) + M/(2 n w_i). Then B+r is strictly positive on each
node for all spins and has vacuum M/2 by the thermal equations. The
closed graph and local boundedness give positivity in neighborhoods.
Assume r has degree at most deg p. For sufficiently small ε > 0,
p+ε(B+r) stays positive on the rest of the half-line by compactness
away from the nodes and leading-term dominance at infinity. At the
first node continuity extends positivity a little below the gap.
The vacuum is positive, proving a strict improvement at fixed order.
The implementation verifies the signs directly for a specified ε.

This argument uses exact thermal equations, unconstrained positive
splitting and the stated hypotheses. A numerical list of rounded nodes
alone cannot support it. It does not give a uniform improvement with
increasing order. The finite comparison is useful as a diagnostic even
if the amount gained vanishes.

### Prior work and decision

[Collier, Lin and Yin, §2.4](https://arxiv.org/pdf/1608.06241#page=12)
already compare spin-sensitive derivative functionals with thermal ones.
Their order N is a derivative cutoff, while our P counts odd thermal
basis elements. Their extrapolated figure uses N = 31 through 55.
[El-Showk and Paulos](https://arxiv.org/abs/1605.08087) give a broader
precedent for perturbing extremal bootstrap solutions. The December
[large-c analysis](https://hexagonmath.org/pdf/2612.00849v1#page=21)
addresses asymptotics including a more restrictive cone. This targeted
review did not locate a directly comparable c = 64 certificate for our
exact angular subset or establish priority for our argument. No claim
to the best spinning bound follows.

**Stop tuning this extension.** It is feasible to obtain a strict
same-order gain. Our improvement of 1.25e−16 leaves the upper limit above
8.2672, while thermal tests alone already give less than 8.08772. Even
if the precise number were unpublished, the broad phenomenon is known.
Reopen for a quantitative advantage over stronger comparable results
or a new uniform bound supported by a separate literature check.
