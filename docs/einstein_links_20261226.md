# E66–67 · A modular comparison independent of the low spectrum

26 December 2026. **The E65 prescription cannot be completed.**
The [earlier checks](einstein_dense_20261226.md) on its individual
spins, limits and total budgets still hold. Combining several modular
images contradicts that high spectrum even with arbitrary convergent
real low spectra, independent perturbations of two copies per node
per sign and a six-parameter family of changes to the image weights.
This does not exclude other high spectra.

## A finite identity valid on the full domain

Use p=2π, a=21/4, t=Δ−a. The parity average of the reduced primary
partition function, including the four signed vacuum terms, is

    F(x,y)=√y Σ N exp(−pyt) cos(pJx).

At physical τ=x+iy this is a weight-zero modular invariant. Taking
the even part is justified by conjugating modular maps under
x→−x. There is no assumption that multiplicities at opposite
spins coincide. At the positive heights below both sides converge
absolutely by the milestone hypothesis.

Use y_i=(230+8i+δ)/1000, 0≤i≤12. First take δ=0, then δ=1.
At each i>k take (c,d) in (1,0),(2,1),(3,1),(3,2) in that order.
With A the least inverse of d modulo c (zero for c=1), set

    r=√(1/(y_i y_k)−c²),    x=(r y_i−d)/c,    z=(A−r y_k)/c.

The matrix with rows (A,(Ad−1)/c) and (c,d) has determinant one
and sends x+i y_i to z+i y_k by direct substitution. Each of the
312 source-minus-image differences is zero.

For each height introduce 23 independent real unknowns absorbing
the whole Fourier coefficient at |J|=0,…,22 including √y. This
even allows inconsistent choices at different heights. All four
signed vacuum terms have spins in {−1,0,1}. For edge e=(i,k,c,d)
the low coefficient row has cos(pjx) at (i,j), −cos(pjz) at
(k,j) and zeros elsewhere. Drop column (0,0) since all constant
columns sum to zero. Order edges lexicographically with index
starting at zero. The first 298 rows form a square matrix B.

The [lead checker](../scripts/einstein_links.py) solves in Arb
at 240 decimal digits. Fix arbitrary coefficients for the last
14 rows and solve B transposed against minus their weighted sum.
Successful validated square solution certifies an exact null
vector. Every omitted constant response follows from the exact
linear dependency. Numerical overlap checks are regressions only.
No small number is multiplied by an uncontrolled low multiplicity.

For E66 fix coefficient +1 at index 298 and the rest of the last
14 zero. Let H_ij denote the combined signed cosine coefficient for
spin magnitude j at height i, and define the one-copy response

    K(j,t) = Σ_i H_ij √y_i exp(−py_i t).

The required high sum is zero. For the two signs together an
unrounded per-sign count D contributes 2DK. A count change
bounded by two in either sign costs at most 4|K|. Combine across
all heights **before** taking absolute values. Allowing a different
rounding at each height hid much of the sensitivity. On grid zero
the latter allowance was about 6.87 × 10⁻¹³, versus 1.73 × 10⁻¹⁸
after combining. The first exploratory solve charged errors at
each edge separately and was inconclusive.

## The six-parameter comparison

Use exactly E65's shifted, smoothed high prescription for j≥23
with nodes on s intervals [m,m+1], t=j+2s². For q=3,…,8 replace
each delay weight P_q(j,m) by

    P_q(j,m)+λ_q (1−P_q(j,m)),    0≤λ_q≤1.

Each λ_q is shared across spins and cells. We allow all six to
vary independently. This includes restoring all denominators
through any fixed Q≤8. At a fixed node the signed sum remains
real by pairing opposite residues. The [summation script](../scripts/einstein_links_sum.py)
accumulates the original value and six increments separately.
The uncertainty is always two per sign per node about the changed
real value. We do not assume that every such perturbation is
itself a valid integer spectrum.

The E66 response changes sign as Q increases. The table shows
the central value divided by the maximum rounding allowance for
each prefix on the first grid, rounded.

| Through Q | Ratio |
| ---: | ---: |
| 2 (original E65) | 1.889 × 10¹⁰ |
| 3 | 2.495 × 10⁷ |
| 4 | 578898 |
| 5 | −49199 |
| 6 | −3911 |
| 7 | −430 |
| 8 | 95.86 |

A sign change defeats this single direction for mixtures. For E67
a floating linear program combined the 14 directions to increase
the minimum signed response over the box relative to the sum of
their rounding bounds. The certificate uses only five integer
coefficients per grid, stored as SEPARATORS. It reconstructs the
whole direction in ball arithmetic, without trusting the optimizer.
For base value b and increments d_q a lower bound before rounding
is b+Σ min(0,d_q). Both grids give a strict contradiction.

| Grid | E66 central residual | E66 rounding bound | E67 minimum before rounding | E67 rounding bound |
| --- | ---: | ---: | ---: | ---: |
| 0 | +3.26429860238 × 10⁻⁸ | <1.729 × 10⁻¹⁸ | >1.931 | <0.06511 |
| 1 | +1.72887576018 × 10⁻⁸ | <9.432 × 10⁻¹⁹ | >2.320 | <0.08189 |

Each row uses its own normalization. The E67 floor exceeds 28
times its allowance. The second grid was reserved before checking
E66 and prefix changes. E67 coefficients were tuned separately
on each grid. That comparison is a second certificate, not a blind
prediction of the optimized direction. No claim covers arbitrary
spin-dependent changes, new nodes or other high contributions.

## Tail and rounding control

Take 23≤j<440 and 0≤m<20 explicitly. At y≥0.23, each block
per sign including count perturbations costs at most

    64(j+1)(m+1)² exp(α(√(j+(m+1)²)+m+1)−p·0.23(j+2m²))

where α=p√10.5. Indeed X=√(j+s²)≥√23 and the largest denominator
is bounded by max(8,√X)≤2X. The absolute image sum costs at most
32 times the exponential before rounding since weights sum to one.
The number of nodes is at most 4(j+m²). For m≥20 use
√(j+(m+1)²)≤√j+m+1 and the E60 tangent leaving 0.01 of spin
damping. For j≥440, m<20 use the tangent to the square root at
440. The two geometric bounds together cost below 2.1 × 10⁻⁵⁵
per sign and height. Multiply by four times the sum of absolute
edge coefficients for the whole comparison.

Inside this rectangle a block smaller than 10⁻⁴⁸ may instead be
charged to the error. Likewise the sum of missing coefficients
can be bounded by 96 exp(α(X+s)/3) before thermal damping, since
there are six denominators with q≥3. Such omissions are charged
to the base error uniformly over all six parameters. The common
node rounding allowance uses a polynomial in exp(−p·0.008t).
Small blocks there also have a direct absolute upper bound.
All omitted contributions vanish with increasing cutoffs for
each fixed direction. No limiting grid argument is used.

## Reproduction and review

Follow AGENTS.md from the bootstrap environment.

    export OPENBLAS_NUM_THREADS=1
    python scripts/einstein_links.py --workers 10
    python -m unittest tests/test_einstein_{links,coupled,delay,packet,strip}.py

The isolated [first verdict](../scripts/einstein_links_referee/FIRST_VERDICT.md)
and [proof](../scripts/einstein_links_referee/proof.md) cover E66 on
grid zero. That calculation used different summation, precision,
tail cutoffs and probability evaluation. The reviewer received the
prescribed geometry and normalization without the result. The
six-parameter test and displaced grid are lead calculations.
