# E50 · What can a finite set of scalar tests decide?

**26 December 2026.** A correction can pass all three previous scalar
tests while keeping the density positive on the whole correction interval.
Two explicit corrections fail stronger comparisons even allowing all the
other initial spins to change. A general interpolation argument explains
why repeating this exercise with more temperatures cannot settle the
unrestricted signed problem.

Use the continuation, parity and inverse hypotheses of
[E28](einstein_repair_20261223.md), the protected schedule of
[E33–37](einstein_wide_20261223.md) and the units of
[E38–40](einstein_anchor_20261223.md). Write t=Δ−21/4, p=2π,
X(t)=exp(−p(t−3)). Fix the scalar cell (3,V] with 3072≤V≤3073.
[Chang, Liu and Ma, v2, Appendix C.2](https://arxiv.org/pdf/2609.39930v2#page=65)
allow signed starting data. A negative density before the replacement
alone cannot decide this question. We test whether a nonnegative
replacement is possible with the specified exterior budget. The
asymptotic construction and other schedules remain outside this test.

## Finite interpolation for signed corrections

Fix any finite V>9 and nonempty open interval I inside (6,9).
Add a real smooth compactly supported scalar seed f(u) du/u on I and
its E28 clearing response. For any finite set of distinct positive y,
the changes of the cell integrals of X(t)^y can be assigned arbitrary
real values simultaneously, subject to zero change in all of

* the threshold coefficient,
* any finite list of scalar cell moments polynomial in √t,
* any finite list of bounded linear observations on the continuous
  scattered scalar density on [3,V], excluding the direct seed.

Here the last observations can include edge values. The result holds for
a fixed cell. It gives neither a bound on the seed nor positive density,
control at infinitely many heights or adherence to an endpoint selection
rule. A finite set of target values from a proposed replacement is allowed.

**Proof.** Put z=√u on the positive branch. The band input
g(z)=R_band,0(·,z²) is entire of exponential type in the E28 weighted
supremum norm. Indeed the scalar rank term is linear in z and the
remaining mixed and scalar series are dominated by
C Σ (C' |z|)^(2n)/(2n)! after division by the row weight. This
converges uniformly on compact sets. The same estimate holds on the
fixed exterior scalar interval with constants depending on V.
The bounded inverse P⁻¹ of E28 preserves this growth for L=P⁻¹g.
The functional c is bounded on that weighted space since the scalar
weight vanishes as √t at zero. No such assertion about raw L² is needed.
Thus ζ=−1−c(L) and the scattered part
S(·,z)=R₀₀(·,z²)−R₀,band L(z) have exponential type, the latter in
C([3,V]) since the output kernel integrates the band weights uniformly.

The response for one temperature is therefore

    F_y(z) = exp(−p y (z²−3)) + E_y(z)

with E_y of exponential type. Every auxiliary row has exponential type
as well, including the direct polynomial in z for a moment. If a real
linear combination of temperature rows equals a combination of auxiliary
rows on all test seeds, testing against all f gives pointwise equality
on √I. Entire continuation gives equality everywhere. At z=i r the
largest y with nonzero coefficient grows as exp(p y r²) times a constant,
dominating all smaller y and every exponential-type remainder. This is
impossible. Finally let A record the auxiliary rows and B the targets.
If B(ker A) were proper, a nonzero linear combination of targets would
annihilate ker A and factor through the finite-dimensional image of A.
That would give exactly the impossible relation. This proves the claim.

The enlarged-band numerical inverse diagnostic gave a threshold radius
above 10^121, so it established no sign. The proof instead uses the
original bounded band inverse. It does not incorporate an extra condition
such as positivity throughout [6,9].

## Two fixed examples

Use the raw response, h=166·10^18 scalar copies at g=11/4 and
a total piecewise constant scalar seed on equal bins of [6,9] with
measure du/u. Each term includes its inverse response. The threshold
is fixed by t₀+hζ(g)+⟨ζ,f⟩=6. This replaces the normalized anchor,
so the difference from it has zero threshold. These piecewise examples
use the same linear map as the smooth theorem.

* **16 bins.** Use the rounded proposal in seed() in units of 10^22
  except for the first bin. Solve that bin exactly from the threshold
  row. Its height is about 8.7632961972·10^24. The three right limits
  at 3 for spins 0,1,2 are positive. E38 W₁,W₃,W₅ give approximately
  8.67·10^19, 7.32·10^18 and 5.24·10^17. The scalar density on all of
  [6,9] exceeds 2·10^30, covering the three proposed point checks.
  At t=3.2 each of the three densities is below −2·10^24.
* **17 bins.** Target the threshold above, 10^24 for all three edge
  values and 10^24/(y+1) for y=12,…,24. The unique bin values
  alternate in sign with maximum absolute value below 5·10^50.
  For interval matrix A, right side b and approximate inverse C, use
  q=‖I−CA‖∞<5·10^−25 and radius ‖C(b−Aw₀)‖∞/(1−q)<2·10^25
  around the numerical center w₀. For reserved rows d+Gw use
  d+Db+(G−DA)w with D=mid(G) mid(A)⁻¹ to retain cancellations.
  Heights 11 and 10 give about 8.33371714·10^22 and 9.10840020·10^22.
  The 6×6 Hankel determinant of moments 10 through 20 divided individually
  by 10^24 is about −1.65239·10^−29. This motivated a new comparison.
  No whole-interval positivity assertion for this seed.

### A positive replacement fails for each example

Use the following polynomials respectively, with coefficients c_y
before the final adjustment.

    W16 = X^12(1−X)^7
    W17 = X^10(1−X) Q(X)^2
    Q = (14304−568739X+2018845X²−2461638X³+1000000X⁴)/10^6

Q was selected using the exposed holdouts. For v=exp(−6π) take
g_y=c_y v^(19−y) √(19/y) through y=19, g₂₀=−Σ g_y and add
η X^20 with η=g₂₀ v √(20/19)>0. Both adjusted tests are nonnegative
throughout 0≤X≤1. Integrals against the respective starting cells
are approximately −3.398289006·10^15 and −1.282405095·10^16.
A nonnegative replacement thus increases each by over 3·10^15.

Allow any modular change with this scalar replacement, arbitrary
changes below T=6148 for 1≤|j|≤15, no other change below T and an
E33 density envelope with coefficient ε≤1/8 above T. Use the E36
real angular equations with d=g, yᵢ=20−i/3, qℓ=20+(27ℓ+5)/1031
for i,ℓ from 0 to 31. Solving the two 511-dimensional systems in
intervals gives Σ|w|<2.1·10^73 each. The code also checks the
original rows including the redundant image constant. Scaling by
exp(6π·19)/√19 gives exactly the adjusted scalar change. Protected
nonzero spins and the entire protected image cancel. The exterior
contributes at most

    10 ε Σ|w| exp(6π·19) tail(1/(20+842/1031),6148) < 3.5·10^−25

even at ε=1 using the computed sums. This contradicts modularity
for each example. No family-wide exclusion follows.

## Numerical enclosures

Use E28 with N=225 and recompute the kernel tail
1000 Z^225 / (450! (1−Z/(451·452))) with Z=16π² times the
energy product. Products ≤9, ≤27 and ≤81 give errors below
10^−287, 10^−180 and 10^−73 respectively. The first two cover
band interactions and source-to-band terms. The propagated band
solution error is bounded by

    2·10^45 (10^−180 + 8·10^−287·10^72) < 10^−133.

This costs below 10^−100 at the threshold and edges. For a thermal
row put λ=2πy and H=16π²·9. Integrating the omitted powers from
zero to infinity gives the majorant

    1000 exp(3λ) Γ(225) (H/λ)^225 / (450! (1−H/(900λ))).

It is below 10^−150 at y=10,12. For larger y use monotonicity of
the original absolute integral starting at 3. Include the omitted
direct seed term ≤exp(−3λ), E38 extension beyond V below 10^−100
per column and the truncated band observation sum <10^21
(check at 10 by positivity of the integrated basis). Including
the band weight integral <8 gives errors below 10^−70 for y≥10
and 10^−85 for y≥12. Use the larger E38 radii for the 16-bin fit.

For local densities use the finite identity l=M−Rl and L=R_source−RL
to recover polynomial coefficients from the band solution before
rounding. The local observation sum is <10^40 for the specified
points and scalar interval by endpoint bounds. The per-unit error
is at most 10^−73 + 8·10^72·10^−180 + 8·10^40·10^−133.
Including the fixed copies and 16-bin heights costs less than one
unit each for the reference and pivot derivative. Shift √t to
√6+(3−√6)s with 0≤s≤1. Bound the constant plus all negative
nonconstant coefficients from below. Subtract the pivot uncertainty
times the absolute derivative coefficient sum, the maximum direct
bin height and two units for errors. This yields the interval claim.

## Replay and review

Use the guard and watcher in AGENTS.md and the E38 environment. The
upstream files are niebur-94.json and anchor-12-24.json. Use a fresh path.

```sh
work=$(mktemp -d)
python scripts/einstein_seed_data.py data/derived/einstein/niebur-94.json "$work/seed.json"
cmp "$work/seed.json" data/derived/einstein/seed.json
python scripts/einstein_seed.py --angular
python -m unittest tests/test_einstein_{seed,anchor,wide,repair}.py
```

Coefficient regeneration matched byte for byte. Additional observation
bounds were then checked separately and added to the generator. The
clean export passed both angular solves and 22 tests on the host.
One isolated internal review passed the interpolation argument subject
to boundedness of c, handled above. Another confirmed the 16-bin signs,
including the interval by subdivision, and 17-bin invertibility conditional
on supplied errors. That review did not independently regenerate upstream
data or check the held-out transfer and angular solves. No external
replication, novelty claim, full spectrum, CFT, dual or observation.
