# E68 · Recovering the full trace from high spins

26 December 2026. A conditional uniqueness statement for the
[modular milestone](project_einstein.md), with an exact limiting
formula. No existence or priority conclusion.

Use the complex reduced invariant F(x,y) with phases exp(2πiJx),
including the factor √y and the known vacuum W(x,y) in the same
normalization. Assume integer spins, positive convergent primary
trace, t=Δ−21/4≥g=11/4 and full torus invariance. Fix K≥1 and
let H be the projection to |J|>K, including √y. Keep both signs
separately. With parity-averaged data the same argument recovers
only the parity average.

## Formula

At a target X+iY take the orbit points

    x_n+i y_n = −1/(X+n+iY).

By exact modular symmetry F(x_n,y_n)=F(X,Y) for integer n,
and y_n tends to zero. Write M=2K+1, t_b=b/M for b=0,…,M−1.
Reduce t_b=d_b/q_b. A modular matrix with bottom row (q_b,−d_b)
sends t_b+i y_n to z_b+i h_b, where h_b=1/(q_b² y_n)
and z_b is its top-left entry divided by q_b. All choices agree
modulo translation. Define

    L_b(x)=Σ_{j=−K}^K exp(2πij(x−t_b))/M.

Since F−H has only frequencies −K,…,K, discrete Fourier
interpolation at the t_b is exact. Consequently

    F(X,Y) = lim_{n→∞} [ H(x_n,y_n)
             +Σ_b L_b(x_n)(W(z_b,h_b)−H(t_b,y_n)) ].

For h_b≥1 the absolute error at finite n is bounded by

    P(1,1) Σ_b |L_b(x_n)| √h_b exp(−2πg(h_b−1)),

using the unnormalized primary trace P at the self-dual point.
This vanishes since M is fixed. The interpolation factors are
bounded by one. The known vacuum is essential. It includes all
four null-subtracted terms with their angular phases. The
transformed primary bound follows by absolute values first, so
no summation on a real boundary is required.

## Rigidity and a limitation

Two completions agreeing above any fixed spin cutoff have identical
traces. Projecting to each signed spin and using uniqueness of the
Laplace transform gives identical measures. For a direct proof,
damp each difference by exp(−2πt), push it to [0,1] by t↦exp(−2πt)
and use equality of all polynomial moments of the resulting finite
measures. This recovers multiplicities at collisions as sums.

In fact, if two candidate high parts differ uniformly in x by o(1)
as y↓0, full completions with the same vacuum must coincide. A
sufficient condition is total variation of high count differences
through t≤T of order o(√T). Integrate by parts in the absolute
Laplace bound and multiply by √y. The bounded initial interval
then contributes O(√y), and the remaining contribution is at most
an arbitrarily small multiple of √y · y ∫√t exp(−2πyt)dt.
This also excludes two distinct full solutions differing only by
a finite repair together with arbitrary bounded-spin changes.
Changing the vacuum or dropping the large-height decay invalidates
the proof, as seen by adding a constant modular invariant.

This is an exact uniqueness result. Computing the limit is
ill-conditioned because individual vacuum terms can grow as
exp(const/y_n). High-spin comparisons such as [E66](einstein_links_20261226.md)
can instead be made at fixed heights and already suffice to
exclude particular candidates.

## Control

In the bootstrap environment, following AGENTS.md, run

    python scripts/einstein_reconstruct.py
    python -m unittest tests/test_einstein_links.py

The control uses the square lattice invariant

    √y Σ_{m,n∈ℤ} exp(−πy(m²+n²)+2πixmn).

Translation is immediate. Two-dimensional Gaussian Poisson
summation inverts the matrix with diagonal y and off-diagonal
−ix, giving the S identity and the required √y factor. Here the
known large-height contribution is √y. This is a control for
the transformation and interpolation, outside the milestone
spectrum. Omitting |mn|≤2, using X=1/7, Y=5/4, n=18 in the
orbit formula gives 1.207231022589081 against a direct value
1.207231022589087 within 4.2 × 10⁻¹⁴. The two-dimensional
tail uses a union bound and a geometric Gaussian tail on each
axis. The tests also check every signed interpolation mode to 22
and reject the missing √y normalization. Lead calculation only.
