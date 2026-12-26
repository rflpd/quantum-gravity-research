# Integer high spins can imitate cusp modes but cannot complete them

E98–99 · 26 December 2026 · [Project Einstein](project_einstein.md)

**Construction and exclusion.** Take any fixed finite real combination
T of even modular Maass cusp eigenfunctions. Above a fixed spin,
one can realize its thermal correction to M+6Θ with positive integer
weights, with total squared error tending to zero in the hot limit.
Yet no low-spin repair of that construction can give the required
spectrum. There is a quantitative obstruction that also applies to
more general continuous modular targets of zero angular mean.

For any actual milestone solution the limiting root sum of squared
differences between its even correction and such a target exceeds
**24 million** in the dimensionless normalization of the reduced
trace. This is neither a count of states nor a relative error. The
large scale comes from the scalar part of the vacuum completion.
The estimate strengthens the qualitative demand for a nonzero
contribution outside the cusp space. It does not prohibit other
modular completions.

## E98 · Integer imitation of a prescribed oscillation

Adopt [E95](einstein_joint_20261226.md) conventions including
p=2π, t=Δ−21/4, j=|J| and the common unit vacuum. A cusp component
with Laplacian eigenvalue 1/4+r² has coefficient

    √y a_j K_{ir}(pyj)

at either sign. Use the actual Fourier coefficients for that form,
with the exponential normalization of [E73](einstein_radius_20261226.md).
The component is bounded by compactness away from the cusp and
cusp decay. Fix z>0 with K_{ir}(z) nonzero. Evaluating at y=z/(pj)
gives |a_j|≤C√j. The argument is linear before rounding. Constants
and the starting spin may depend on the chosen finite combination.

Use the real integral of K against cos(r u) du at t=j cosh u.
In the [E69](einstein_cusp_20261226.md) variable t=j+2s² the
unscaled measure per sign is

    h_j(s) ds = 2a_j cos(2r asinh(s/√j)) ds / √(j+s²).

Its absolute density is at most 2C. Interpolate linearly in
x=t−j=2s² between consecutive E69 nodes and clamp to the first
node to its left. Transport h_j with these nonnegative partition
weights onto the nodes. Each weight is supported on an s span
of at most four since every unit panel is populated, so each
node changes by at most 8C per mode. By E69 the unrounded
weights are at least exp(αX)/(4096 X¹³), X=√(j+s²), α=p√10.5.
Hence for sufficiently large j every adjusted weight is ≥4.
The number of nodes per panel remains polynomial in j and the
panel index. All the added absolute masses converge thermally.
The lattice 6Θ is retained exactly above the cutoff.

For λ=py the error in testing exp(−λx) before the first node
is O(λ). On each bracket [L,R] containing 2s² the pointwise
linear interpolation error is bounded by

    λ² (R−L)² exp(−λL)/8,
    R−L≤8(s+1),   L≥2 max(s−2,0)².

Integrating against the absolute density gives O(√λ) for
0<λ≤2π by Gaussian scaling. The same exponential majorant
justifies summing the transported signed measure before testing.
See the [partial transport review](einstein_transport_partial_20261226.txt).
The reviewer was stopped before finishing its written rounding
check. A separate review covers that step.

Apply E95 prefix rounding to the **combined** positive weights.
The resulting unscaled thermal error relative to the unrounded
E69 rule plus the chosen oscillations is O(√y exp(−pyj)) per
sign. Multiplying by √y and summing squares over j costs O(y).
The E69 quadrature difference from M has normalized ℓ¹ norm
O(√y), so it too costs O(y) in squared norm. Collisions with
lattice levels add integer multiplicities. All populated levels
in this high sector satisfy t≥j≥11/4. No assertion of an
integer algorithm for deciding floors of transcendental numbers
is needed. This is an existence argument on exact real weights.
There is no assertion of a full low sector.

Thus the high-spin correction can match all the limiting joint
covariances of T at fixed temperature ratios, by Cauchy–Schwarz
and boundedness of T. This does not evade [E97](einstein_variation_20261226.md).
The modifications here have no finite per-spin total variation
guarantee. A selected cusp profile is a control, not an inferred
choice of the physical modular coefficients.

## E99 · Distance to the full cuspidal class

Let B=F_even−M−6Θ for a hypothetical solution. Let T be any real
continuous modular invariant vanishing at the cusp, with zero
angular average on the height windows used below. Write D=B−T.
For any fixed J₀≥0, [E94](einstein_horocycle_20261226.md) yields

    lim_{y↓0} Σ_{|j|>J₀} |b_j(y)−T_j(y)|² = Var_Haar(D).

Indeed Parseval and equidistribution give the second moment
and the limiting angular mean. Even without assuming analytic
continuation of T the centered limiting measure has no atom
at zero by horocycle ergodicity, so deleting finitely many
additional modes costs o(1). If this distance vanishes then
D is a constant by continuity and hence zero by cusp decay.
This is stronger than exact high-spin equality in the sense
that the hypothesis can be an asymptotic mean square match.
It determines only the even trace in these conventions.

Use Y≥1, where a full period lies in the fundamental domain.
Write the exact angular mean of B as L(Y)−R(Y), where

    L(Y)=√Y Σ_{J=0} N exp(−pYt),
    R(Y)=√Y [Σ_{n≥1} C_n Y^(−n)+24 Σ_{k≥1} exp(−πYk²)].

The primary sum excludes the vacuum. The positive coefficients
C_n and dominating D_n are from [E91](einstein_scalar_reference_20261226.md).
The threshold mass is canceled. Take h=0.08 and
q(Y)=√(1+h/Y) exp(−p h·11/4). The gap implies L(Y+h)≤q(Y)L(Y).
On I=[1.36,1.44], the [interval checker](../scripts/einstein_scalar_distance.py)
certifies

    q(Y)<0.3,      R(Y+h)−q(Y)R(Y)>2×10⁸,
    R(4)<4000.

Both R and q are decreasing in this range and above, term by
term. Divide I into 800 equal panels. On [u,v] use
R(v+h)−q(u)R(u). Retain 128 terms and bound the rest by
D₁₂₉ Y⁻¹²⁹/(1−10.5π/(129Y)) before the square root.
The axes cost at most 24 exp(−πY)/(1−exp(−πY)) there. The
lowest computed panel margin exceeds 222 million. A single
panel failed to separate the sign. An earlier regression test
required containment of a 128-term enclosure in a 64-term
enclosure at Y=4. Equal rounded radii with a center shift
of about 2.2×10⁻³² defeated that stronger check. The enclosures
overlapped. A 40-term control gives a resolvable tail and
retains strict nesting. The certificate uses the 128-term bound.

### Removing the unknown constant

The [independent reviewer](einstein_scalar_distance_referee_20261226.txt)
improved the original split at −10⁸. For any constant c put
b(Y)=B₀(Y)−c. Assume T₀=0 on I, I+h and Y≥4. Use angular
Jensen on these strips, with probability weight 3 dY/(πY²).

* If c<−5×10⁷ then b(Y)≥5×10⁷−4000 for Y≥4 by positivity.
  This alone gives RMS at least (5×10⁷−4000)√(3/(4π)).
* Otherwise q(Y)b(Y)−b(Y+h)≥1.5×10⁸ throughout I. Thus
  b(Y)²+b(Y+h)²≥(1.5×10⁸)²/1.09. The intervals meet in
  just one endpoint. Their contribution gives RMS at least
  1.5×10⁸ √(3h/(π·1.52²·1.09)).

Both exceed 24 million. Take c equal to the Haar mean of D.
The independent check assumed the interval inequalities. The
updated replay verifies its split as well as those inequalities.
The consequence concerns each fixed target. A sequence of
targets changing with the hot cutoff is not treated.

### Application

The chosen T in E98 has zero angular mean everywhere. If one
could complete its high sector by any modifications on finitely
many spins, the limiting squared distance to T above that cutoff
would be zero. This contradicts the lower bound. Even changing
infinitely many spins with a vanishing root sum of squared
thermal errors cannot help. The argument also rules out any
bounded continuous modular correction vanishing at the cusp
and obeying the stated zero-mean conditions as a high-spin
target in this metric. It does not forbid a model with a suitable
nonzero angular mean, or give an existence argument for one.

Replay using the bootstrap environment under AGENTS.md.

    python scripts/einstein_scalar_distance.py
    python -m unittest tests/test_einstein_{scalar_distance,two_heights,scalar_reference}.py
