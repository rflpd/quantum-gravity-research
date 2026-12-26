# Every scaled spin interval must carry correction power

E94 · 26 December 2026 · [Project Einstein](project_einstein.md)

**Conditional on a full spectrum**, subtract the known modular
reference matching its vacuum and threshold. At high temperature,
square the remaining thermal signal separately at each nonzero spin.
After rescaling spin by inverse temperature these powers converge
as a distribution. The limit has a real analytic density away from
zero, positive except possibly at isolated points on either half-line.
No power escapes to zero or infinity. In particular **every fixed
interval of positive length** carries nonvanishing power. The
[E71 result](einstein_cusp_20261226.md) guaranteed some such band.

These are signed differences before squaring. They measure the
correction to a continuum reference, not numbers of black holes.
No spectrum satisfying the milestone has been produced. There is
no pointwise bound on one spin and no numerical onset in this result.

## Observable

Assume [milestone 1](project_einstein.md) and take the real even
part of the trace, as in [E75](einstein_window_20261226.md). Use
the same continued vacuum completion M and square lattice Θ. Put

    B = F_even − M − 6Θ,
    b_j(y) = ∫₀¹ B(x+iy) exp(−2πijx) dx,
    ν_y = Σ_{j≠0} |b_j(y)|² δ_{yj}.

Thus b_j includes √y and uses the average of signed counts at
±j before subtraction. As in E71 the threshold atoms and
direct vacuum cancel. At large height Y, uniformly in angle,

    B(X+iY) = −34π (ζ(2)−1)/[ζ(3)√Y] + O(Y^(−3/2)).

In particular B is nonconstant, bounded and vanishes at the cusp.
The leading term follows from the nonzero continuum slope in
[E91](einstein_scalar_reference_20261226.md). The nonvacuum
contributions here have t≥|J| including equality. Their absolute
thermal masses after removing the common vacuum and zero atoms
are finite at each positive height by the completion estimates in
E69–75. The scalar part of the absolute reference at height Y
is O(1/Y) before multiplying by √Y, by its density near zero.
All other sectors are gapped and decay exponentially.

## From a hot trace to a probability space

Write G=PSL(2,ℝ), Γ=PSL(2,ℤ), n(x) for translation, a(y) for the
diagonal with entries √y,1/√y. Use probability Haar measure m
on Γ∖G. Set v(g)=B(gi), w=v−∫v dm, R(h)v(g)=v(gh).
Let E be the spectral projections of R(n(s)) with character
exp(2πisξ). The limit is

    ν(S)=‖E(S)w‖²,     ν(ℝ)=Var_m(v)>0.

Indeed g=n(x)a(y) satisfies gn(s)=n(x+ys)a(y). By Parseval
the Fourier transform with positive sign of ν_y is

    ∫₀¹ v(gn(s)) conjugate(v(g)) dx − |b_0(y)|².

Apply [closed horocycle equidistribution, Dani's theorem](https://arxiv.org/pdf/1711.03593#page=10)
on the full unit tangent bundle, identifying the opposite quotient
convention by inversion. The functions v and its translated product
are continuous and vanish at infinity, so uniform approximation by
compact smooth tests suffices. The limit is the matrix coefficient
of w. At s=0 this proves mass convergence. Strong continuity and
the continuity theorem for characteristic functions after normalization
give weak convergence against bounded continuous tests, with tightness.
Removing j=0 alone would not rule out an atom at the origin.

For clarity, vectors fixed by all n(s) are constant. Let l(u) be
lower unit triangular with lower entry u. For r>0 the product

    n((r−1)/u) l(u) n((1/r−1)/u)

has diagonal r,1/r, upper entry zero and lower entry u. Its
displacement of a fixed vector has norm equal to the displacement
by l(u), which tends to zero. Hence diagonal invariance follows.
Diagonal conjugation contracts the lower subgroup, proving its
invariance too. These subgroups generate G, so only constants
remain. This proves E({0})w=0. Reality splits the variance equally
between the two half-lines.

## Why the distribution cannot have an empty interval

Let A_s=R(a(exp s)). The map s↦A_s v is real analytic in L².
Here is the needed uniform argument. Represent g by n(X)a(Y)k
with X+iY in the fundamental domain and k fixing i. For complex
s near zero the two coordinates of g a(exp s)i and its continued
conjugate are

    X + Y k(i exp s),    X + Y k(−i exp s).

Their imaginary parts have opposite signs and magnitudes at
least Y/2 on one small disk independent of k, by compactness of
the rotations. The continued height, their difference divided
by 2i, has positive real part and modulus O(Y). After the exact
vacuum and threshold subtraction, every primary exponential is
bounded by the one at Y/2 by t±J≥0. The absolute bounds above
give a uniform majorant including the square root factor, even
as Y→∞. The same holds for the reflected trace. Cauchy estimates
therefore give a convergent L² Taylor series on a smaller disk.
Real translation by the unitary group covers all real s.

Conjugation gives A_s E(S) A_{−s}=E(exp(−s) S). In particular

    ν([exp(s),∞)) = ‖E([1,∞)) A_s w‖².

This is real analytic in s. It is a tail function decreasing
from half the variance to zero. Its negative derivative is a
nonnegative real analytic density in log frequency, with only
isolated zeros since it is not identically zero. Divide by the
frequency to return to positive linear coordinates and reflect.
This argument proves the density claim without assuming a
pointwise spectral decomposition. Thus ν_y(I)→ν(I)>0 for every
fixed nondegenerate interval I, endpoints included or excluded.
It does not imply convergence on sets with large boundaries.

## Uniformity and a finite energy consequence

For each fixed interval the positive lower bound and a sufficiently
small y can be chosen uniformly over full solutions, if any exist.
This is nonconstructive. Indeed take any sequence of solutions.
The [E47](einstein_rank_20261226.md) thermal envelope U(b)
bounds the number of primary copies through t=T by exp(2πbT)U(b)
for every b>0. Order copies by t, retaining signs of J, and
extract a diagonal subsequence on the one-point compactification
of the closed support. On compact sets spins are bounded integers
and only finitely many copies can remain. Collisions add integer
counts, and the gap and twist endpoints are allowed. The omitted
t>T thermal mass on y≥b is at most exp(−πbT)U(b/2), so both
the trace and its modular images converge locally uniformly.
The limit is another full solution. On the fundamental domain
the high cusp is uniform too, using the gap and U(1) for the
unknown primaries. Thus B converges in supremum norm globally
by modularity. The same argument gives compactness if the
solution set is nonempty.

By Parseval and Cauchy–Schwarz, changing B by sup error ε changes
ν_y in total variation by at most ε times the sum of the two
sup norms, uniformly in y. A sequence violating a uniform
interval floor would therefore violate the limit result for
its subsequential solution. Also sup_{j≠0}|b_j(y)|→0 uniformly.
Otherwise tightness and a subsequence of atom locations would
give the limit a nonzero atom, including possibly at zero.

Consequently no bounded number of moving spins can carry the
required power, even approximately in squared norm. There is
also an energy cutoff for that conclusion. Truncate **both** the
actual primary data and the reference data at t=K/y² with fixed
K>4a=21. The omitted ℓ¹ sum of the absolute Fourier coefficients
is bounded by

    √y exp(−πK/y) [U(y/2) + absolute reference mass at y/2].

Here the reference excludes the vacuum and the cancelled origin.
For small b its absolute thermal mass before multiplying by √b
is O(b^(−3) exp(2πa/b)). Indeed E75 bounds the continuous
density per dt/√(t²−j²) by 9002√t exp(4π√(at)). For b<1/2
retain b² of the temperature parameter for integration and use

    4π√(at) − 2π(b−b²)t ≤ 2πa/(b−b²) = 2πa/b + O(1).

Since √t/√(t²−j²)≤1/√(t−|j|), integration costs
exp(−2πb²|j|)/(√2 b) per spin. Summing over j costs another
O(b^(−2)). The square lattice costs O(1/b) by Gaussian comparison.
The E47 envelope is O(exp(2πa/b)/b). Thus the truncation error is
O(y^(−5/2) exp(−π(K−4a)/y)), tending uniformly to zero. The same conclusion holds for the ℓ² error.
Even below this cutoff a fixed number of moving spins plus an
ℓ²-small residual cannot work in any fixed scaled interval.
This is about the difference in thermal sums. Discreteness of
a primary measure by itself does not imply sparseness of those
differences.

## Finite controls and review scope

A cosine cos(2π floor(1/y)x) has bounded power in one broad band
for all small y but limiting atoms at ±1. It fails the new test.
It is a control on an implication, not a modular trace. A genuine
modular control is the difference Θ₂−Θ₁ of the two circle lattices
in E90. Their origins cancel, the nonzero data have a gap,
t≥|J| and the difference is nonconstant. The two signs of a
positive product contribute twice. For y=1/n² the
[checker](../scripts/einstein_horocycle.py) sums the positive-spin
power in four intervals open on the left and closed on the right.

| n | (0,1/16] | (1/16,1/4] | (1/4,1/2] | (1/2,1] |
|---|---:|---:|---:|---:|
| 16 | .01833350 | .02478441 | .00431051 | .00017866 |
| 32 | .01878240 | .02499172 | .00363726 | .00019914 |
| 64 | .01894550 | .02452230 | .00393825 | .00020310 |
| 128 | .01873335 | .02481540 | .00386033 | .00020051 |

For radius R truncate the two positive indices at 6nR and 6n/R.
The decreasing Gaussian integral bounds each omitted axis with
scale a by a exp(−36π)/(12π), while the other axis at scale b
costs at most b/2. Since ab=n², the two radii and two signs give
an ℓ¹ error ≤2n exp(−36π)/(6π). Both finite and infinite
coefficient lists have ℓ¹ norm ≤n. Multiplication by 2n bounds
power error before rounding. These numbers check a control at
finite heights. They neither estimate a universal constant nor
prove the convergence theorem.

The [isolated reviewer](einstein_horocycle_referee_20261226.txt)
proved equivalence to Lebesgue measure by a different projection
argument, given equidistribution and analytic-vector regularity.
The analytic-vector verification for this reference, analytic
density, uniformity and energy cutoff are lead extensions.
