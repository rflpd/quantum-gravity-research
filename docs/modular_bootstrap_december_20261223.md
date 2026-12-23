# What overlaps with the literature, 23 December 2026

## Chronology and decision

* 7 November — [Anthropic preprint](https://hexagonmath.org/2611.00174v1),
  [Table 2](https://hexagonmath.org/pdf/2611.00174v1#page=25). At central
  charge c = 64 it gives an infinite-order gap estimate of 8.086588 using
  data through P = 1024. This number is extrapolated.
* 23 November — our [low-order baseline](https://github.com/rflpd/quantum-gravity-research/commit/a14f6e9)
  and [P = 12 audit](https://github.com/rflpd/quantum-gravity-research/commit/3a1703c)
  independently implemented finite versions of this calculation. Our c = 64
  estimate then was about 9.049114. A partial P = 20 run covered c = 4,12.
* 8 December — [preprint contributed by Antony Lewis](https://hexagonmath.org/2612.00849v1).
  [Section 6.3](https://hexagonmath.org/pdf/2612.00849v1#page=27)
  identifies the earlier Table 2 as the data source for the comparison.
  The paper claims that including spin preserves the leading and Airy
  terms of the optimal large-c gap under stated hypotheses. The integer-spin
  result uses computational enclosures above an unspecified threshold.
  See [companion verification materials](https://github.com/cmbant/airy-edge-companion).
  We have not replayed these proofs. These are preprints with substantial AI
  involvement. The comparison gives no evidence of reuse of our private work.
  This targeted search cannot establish priority or exclude other matches.
* 23 December — we completed P = 20, extended c = 64 to P = 100 and tested
  whether these particular finite lists of levels and weights admit spins.
  This last diagnostic postdates both preprints. Novelty is unestablished.

**Decision.** Retain the replication goal. Focus the extension on finite c
and stability of the obstruction described below. Stop pursuing the general
large-c spin question as if it were unaddressed. No claim of new physics,
a realization by an actual conformal field theory, or a completed replication.

## Thermal calculation

Use the November paper's reduced S-crossing convention, a compact unitary
two-dimensional CFT with matching c > 1, no extra chiral currents and
positive non-vacuum spectral weights. Let a = (c−1)/12, t = Δ−a and
q = exp(−2π). The P odd Laguerre polynomials L_k(4πt) with k from 1
through 2P−1 span the tests p. In vacuum-normalized units the equation is

    V(p) + sum_i w_i p(t_i) = 0
    V(p) = p(−a) − 2q p(1−a) + q² p(2−a).

Weights already include the Boltzmann factor. A positive P/2-node numerical
solution proposes zeros for a dual polynomial. The midpoint Newton solver
uses previous orders as seeds and only proposes candidates. Its first c = 64
trial at 60 digits broke down at P = 18. We added 30 internal guard digits
and retained the residual and agreement tests. All 54 numerical dual checks
through P = 20 passed and all 27 higher-precision cases passed interval
upper-bound checks. For c = 64 the separate 160/240-digit chains share a
P = 10,12 seed. Comparisons at each even order from 14 through 100 require
relative agreement within 1e−30 on positive levels and weights and absolute
agreement within 1e−30 on the gap. Only every twentieth order is retained.

| P | Strict upper bound on the first non-vacuum primary dimension at c = 64 |
| --- | ---: |
| 20 | 8.6270181202771 |
| 40 | 8.2672249489250 |
| 60 | 8.1619884335690 |
| 80 | 8.1219582511787 |
| 100 | 8.1044993313141 |

The last bound is about 0.22% above the published extrapolation. This
difference is not an error bar. We have no matching lower certificate.

For the upper bound, treat saved decimal nodes as exact and move only the
first node upward by 1e−12. Fix the highest Laguerre coefficient to −1.
Use a validated Arb linear solve imposing a simple zero at the first node
and at least double zeros at all remaining nodes. The exact constraints
imply divisibility. Dividing by the prescribed monic factors in ball
arithmetic encloses the exact quotient. Merely seeing residual intervals
containing zero would be insufficient. Every coefficient of the quotient
in powers of t minus the shifted first node is positive, and V(p) > 0.
Thus all terms cannot sum to zero if the spectrum begins there or above.
Round the upper bound outwards. The proof depends on the stated crossing
assumptions, the implementation and Arb. It does not require a validated
primal solution. Replay at 800 digits confirmed all five upper numerators.

## Can these fixed nodes and weights carry spin?

Take J = h−hbar and Δ = h+hbar. A necessary family of spin-sensitive
S-crossing conditions uses

    H(t,J) = 2J²−t²
    F_m(t,J) = H(t,J) L_m^(4)(4πt),    m = 1,3,...,P−3.

Here L_m^(4) is a generalized Laguerre polynomial. To see why this is an
odd crossing test, use X = 2π(t+J), Y = 2π(t−J). The two chiral S transforms
give Laguerre products with parameter −1/2 and odd total degree, after
removing the common Gaussian. See the [two-temperature formulation](https://hexagonmath.org/pdf/2612.00849v1#page=21).
The polynomial X²−6XY+Y² equals (4π)² H and is annihilated by the
degree-lowering part of D = sum over z = X,Y of z ∂²_z + (1/2−z) ∂_z.
Multiplying by f(X+Y) gives the radial operator s f''+(5−s)f'−2f,
s = X+Y. Thus the test has eigenvalue −(m+2), and its product expansion
has odd total degree m+2. We use only a subset of the available tests.

For each m the required sum is

    F_m(−a,0) − 2q F_m(1−a,1) + q² F_m(2−a,0)
    + sum_i w_i (2 M_i − t_i²) L_m^(4)(4πt_i) = 0,

where M_i is mean squared spin at level i. An initial exploratory script
subtracted the negative vacuum term in the rearranged equation. We corrected
the sign, regenerated the report and checked the vacuum independently by
summing the four left/right terms directly in a separate implementation.

For n = P/2 solve n−1 equations for M_2 through M_n as affine functions
of M_1. Intersect their allowed intervals, taking 0 ≤ M_i ≤ Δ_i² or the
stronger cap t_i² when h and hbar are each at least (c−1)/24. For integer
spins floor the corresponding limit before squaring. Fractional positive
weights allow any value in this interval by mixing zero and maximal spin.

* P = 20 passes these moment constraints, including the stronger integer
  cap. The interval for M_1 is approximately [0.80069415, 0.80071612].
* P = 40,60,80,100 fail even with continuous spins and the weaker cap.
  At P = 100 one needs M_1 ≥ about 0.61677922 and ≤ about 0.61677292.
* An independent separation check uses direct polynomial coefficients.
  Normalize a combination of radial tests to 1 at node 14 and 0 on all
  other nodes except the last. The last value is determined by the solve.
  Minimize the full sum including the vacuum over allowed M at these two
  nodes. The result stays strictly positive at all four failing orders
  for both precision chains, including a minimum of about 9.26e−8 at
  P = 100. Magnitudes depend on normalization. The zero constraints
  follow from the validated linear solve.

The input decimals here are fixed, unshifted numerical candidates.
Even their thermal equations are approximate. These checks do not cover
a neighborhood, extra levels, or a different extremizer. They neither
prove a smaller optimal gap nor contradict the asymptotic paper.

**Next test.** Start at P = 40. Enclose a true thermal root near the
saved candidate using an interval Newton or Krawczyk test, then bound
the separating sum throughout that box. Independently test sensitivity
to adding another level. If the obstruction disappears under small
admissible changes, keep this as a diagnostic of the truncation.
A universal improvement requires a witness valid over every allowed
dimension and spin. Check the literature again before any novelty claim.

## Reproduction from the repository root

Use Python 3 with a clean environment and the committed November seeds.
Follow the project allowance instructions before running research.

```sh
python -m venv .venv-bootstrap
. .venv-bootstrap/bin/activate
python -m pip install -r requirements-bootstrap.txt
# Fast replay of the saved c = 64 series and spin checks
python scripts/modular_bootstrap_replay.py
python scripts/modular_bootstrap_spin.py
# To rebuild the series, run these and then repeat the replay above
python scripts/modular_bootstrap_fast.py
python scripts/modular_bootstrap_dual_audit.py --max-order 20
python scripts/modular_bootstrap_certificate.py
python scripts/modular_bootstrap_high.py 100
```

Reports live in data/derived/modular-bootstrap. The high-order midpoint
solver uses two worker processes. All interval checks use python-flint.

## Follow-up at orders 40 and 200

This supersedes the earlier fixed-node limitation for the P = 40 test.
Run the following with the same environment. The tail commands reuse
existing checkpoints. Start from the November and P = 100 seeds in a
clean temporary checkout without the two tail files to recompute.

```sh
python scripts/modular_bootstrap_mixed.py
python scripts/modular_bootstrap_tail.py 200 240
python scripts/modular_bootstrap_tail.py 200 320
python scripts/modular_bootstrap_tail_check.py
```

At P = 40, interval Newton encloses an exact root of the 40 thermal
equations. Four midpoint corrections give the center. A validated solve
over the relative 1e−220 box maps the Newton image strictly inside it.
All weights are positive, levels ordered. The interpolating thermal
polynomial has zero values at every node and zero derivatives except
at the first node, where its derivative is the reciprocal weight.
Factoring as above proves positivity above the first node except at the
other prescribed nodes. The primal equations force the thermal vacuum
value to vanish. The first node can be shifted up arbitrarily slightly
while preserving quotient positivity and the double zeros elsewhere.
The interpolation system stays nonsingular by continuity. The original
first-node value becomes negative, so the exact primal equations give a
positive vacuum. This sandwiches the finite thermal optimum.

The angular polynomial B from the separation check has positive margin
M after minimizing each node over spins. Add ε times the angular test
H B/M and a thermal correction with zero derivatives at the nodes and
values −min(H B)/M + 1/(2 n w_i), where n = 20. The combined vacuum
is ε/2. We rejected ε = 1e−12 after a negative endpoint evaluation.
For ε = 1e−14 the code verifies both endpoint polynomials for J² = 0
and J² = Δ² on the entire permitted half-line. Affinity in J² covers
all intermediate spins. On each interval [a,b] positive coefficients
after multiplying p(a+(b−a)/(1+u)) by (1+u)^79 suffice for u ≥ 0.
Subdivision and a final shifted positive tail cover all dimensions.
This mixed upper bound applies to arbitrary positive spectra satisfying
the stated equations, including additional levels. The gap improvement
is at least 1.25e−16 over the P = 40 thermal value, about 8.267225.
This is a finite comparison under shared assumptions. A much stronger
thermal upper bound is already available at P = 100. See mixed-p40.json.

Two continuations at 240 and 320 digits with 30 guard digits agreed
to within 1e−30 on 50 gaps through P = 200. They used the same seed
procedure and solver. The final gap estimate 8.08771888516 is about
0.014% above the November extrapolation. It remains a numerical estimate
without an interval certificate at this order. The paper's benchmark
was known before this work. The [decision record](RESEARCH_DECISIONS.md)
sets out what remains open.
