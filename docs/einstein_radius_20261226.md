# E72–73 · A necessary part of the modular spectrum

26 December 2026. Conditional on a [milestone](project_einstein.md)
solution, an infinite contribution from even Maass cusp forms is
required in a specific square-integrable remainder. It is possible
to need infinitely many modes and still have a convergent modular
trace. No claim of nonexistence, priority, a full CFT or gravity.

## E72 · An obstruction for all signed mixtures of circles

Use M, Θ_R and the conventions of [E69–71](einstein_cusp_20261226.md).
In signed spin j>0 write the M continuum as
M_j(t) dt/√(t²−j²) and set m_j(v)=M_j(j cosh v), an even
function. The measure on v>0 is m_j(v) dv. By the CLM kernel
and E69, for X=√((t+j)/2), s=√((t−j)/2), L(z)=cosh(αz)−cosh(βz),

    |M_j(t)−2L(X)L(s)| ≤ 8000√j + 8α² t exp(α(X+s)/2).         (4)

Here α=2π√10.5 and β=2π√6.5. The factor two is relative to dω,
not ds. The q≥2 estimate from E69 and the continued-term bound
work for all real t≥j≥1. Neither uses the j≥23 restriction for
quadrature. The density extends continuously to the edge.

Consider adding any common locally finite signed mixture of Θ_R.
Fold R and 1/R by exchanging axes and write ν for the mixing
measure in u=2 log R≥0. Require the pushforwards to be defined.
The following argument needs only compact radius ranges. In
particular, no choice of scalar threshold normalization helps.

* At spin one the two pairs (1,1) and (−1,−1) both have t=cosh u.
  Clearing 1<t<g fixes dν(u)=−m_1(u)du/2 on 0<u<arcosh g.
* At spin two the pairs ±(2,1) give t=2 cosh(u−h) and ±(1,2)
  give t=2 cosh(u+h), with h=log 2. Write t=2 cosh v.
  For 0<v<h only the first pair of signs contributes and its
  two inverse images are h±v, with unit absolute Jacobian.
  Both are in the fixed spin-one band since cosh(2h)=17/8<g.

Consequently in this interval the repaired density per dv is

    m_2(v)−m_1(h+v)−m_1(h−v).

It would have to vanish. On 0<v≤log(101/100) it is instead
**below −2.09 × 10¹²**. For the uniform bound both L factors
increase on the positive axis, as does the error envelope in
(4). Evaluate the first-spin leading term at cosh(h−log(1.01))
and subtract the envelope at cosh(h+log(1.01)). This gives
>1.06 × 10¹² on both branches. The second-spin upper bound
at 2 cosh(log(1.01)) is <2.53 × 10¹⁰. The direct interior and
edge point comparisons both give a deficit >2.4 × 10¹². These
are densities per v, not integer multiplicities.

The same contradiction applies to the absolutely continuous
part if arbitrary locally finite discrete adjustments are also
allowed. Such changes cannot remove an open continuous deficit.
This rules out the entire signed radius mixture as an exact repair.
The [independent internal verdict](einstein_radius_referee_20261226.txt)
used (4) as supplied and proved the edge contradiction by hand
for any common cutoff above two. The uniform enclosure and the
derivation of (4) are separate lead checks.

## E73 · Beyond radius mixtures

Let F be a hypothetical solution and take its even part, replacing
x by −x and averaging. This keeps discreteness without requiring
integer multiplicities in the average. Define

    B = F_even − M − 6Θ_1,
    C = (T₂ − U_h) B,       h=log 2,
    U_h = 2 cos(h √(Δ_H−1/4)),
    T₂ B(z) = [B(2z)+B(z/2)+B((z+1)/2)]/√2,

where Δ_H=−y²(∂_x²+∂_y²) is the positive hyperbolic Laplacian.
Use Fourier coefficients for exp(2πijx), not the coefficient of
the cosine. By E71, B is smooth and bounded, hence in L² on
the modular surface of finite area. Indeed all fixed orders of
hyperbolic derivatives are bounded. Differentiating finitely
many times costs polynomial factors on the exponentially
decaying terms. Each vertical derivative y∂_y on the scalar
integral costs a polynomial in yt against the same Laplace
kernel, preserving the O(y^(−1/2)) estimate at infinity.

[Lindenstrauss and Venkatesh, §2, Proposition 1 and Corollary 1](https://arxiv.org/pdf/math/0503724#page=4)
show that C is cuspidal. T₂ and U_h agree on the constant and
continuous spectrum. Both preserve each cuspidal eigenspace.
For the CFT context compare [Benjamin et al., §4.4 and Appendix A](https://arxiv.org/pdf/2107.10744).
We do not assume simplicity or nonzero coefficients for each
eigenfunction. We study a specific difference of two spinning
sectors, rather than reconstructing all coefficients from one.

**Necessary condition.** C has infinitely many distinct
Laplacian eigenvalues contributing to signed spin one. Moreover
there is no representation

    C_1(y)/√y = Σ_r b_r K_{ir}(2πy),        Σ_r |b_r| < ∞,       (5)

over cusp frequencies with eigenvalue 1/4+r². The coefficients
in (5) include the first Fourier coefficient of the eigenform.
This is not a claim about absolute summability of the bare
orthonormal overlaps or pointwise convergence with the K factors.
It also requires infinitely many even cusp frequencies in B.

### Transforming the two spins

Represent B_j(y)/√y, j=1,2, by integrating exp(−pjy cosh u)
against a signed measure μ_j on u≥0. Its continuous part is
−m_j(u)du. F_even and Θ supply only locally finite atoms, also
allowing u=0. All absolute Laplace transforms exist by the trace
assumptions and kernel bounds. The first mode of T₂ B divided
by √y is B_2(y/2)/√(y/2). The first mode of U_h B divided
by √y integrates

    exp(−py cosh(u+h)) + exp(−py cosh(u−h))

against μ_1. For a direct check put w=log y. After extracting
√y, the shifted Laplacian on spin one becomes
−∂_w² + p² exp(2w). For k(w,u)=exp(−p exp(w) cosh u),
∂_u² k = (∂_w²−p² exp(2w)) k. The sum of shifts solves the
wave equation with twice the initial displacement and zero
velocity. Uniqueness on compact characteristic cones suffices.
For bounded times, cosh(u±h)≥exp(−|h|) cosh u, so differentiation
under the integral on compact w ranges is valid by thermal
convergence at a smaller positive height.

Consequently C_1(y)/√y has measure

    μ_2 − (u ↦ u+h)_* μ_1 − (u ↦ |u−h|)_* μ_1

against exp(−py cosh v). Its absolutely continuous density is
−D(v), with

    D(v) = m_2(v)−m_1(v+h)−m_1(v−h),    v>0,

by evenness, including the two branches in E72. No smoothness
of either atomic measure was assumed.

### Growth that survives the first cancellation

For v>h put A=√2 exp(v/2), c=(α+β)/2, d=(α−β)/2.
In each leading term of (4) put P=X+s, Q=X−s. In the order
m_2(v), m_1(v+h), m_1(v−h) the pairs (P,Q) are

    (A,2/A), (A,1/A), (A/2,2/A).

The leading term 2L(X)L(s) is exactly

    cosh(αP)+cosh(βP)+cosh(αQ)+cosh(βQ)
    − 2 cosh(cP)cosh(dQ) − 2 cosh(dP)cosh(cQ).

Thus both pure P terms at P=A cancel. The dominant remaining
difference is

    −2 cosh(cA) [cosh(2d/A)−cosh(d/A)].

Every other term, including all arithmetic errors in (4), is
O(A² exp(αA/2)), since d<α/2. In particular

    A² D(v)/cosh(cA) → −3d² = −14.13194184… .                (6)

The full signed tail grows in magnitude faster than any exponential
in v. As a check the [interval calculation](../scripts/einstein_radius.py)
evaluates the original three densities with their arithmetic
envelopes, yielding −14.91668, −14.16278 and −14.13387 for
A=6, 30 and 120. The asymptotic proof uses the identity, not
extrapolation. No interchange with a cusp expansion was used.

### Consequence for the allowable frequencies

If (5) held, use

    K_{ir}(py) = ∫₀^∞ exp(−py cosh v) cos(rv) dv.

For real r the cosine series then converges absolutely and
uniformly to a bounded density. Even allowing exceptional
eigenvalues below 1/4, the density is bounded in absolute value
by exp(v/2) Σ |b_r|, sufficient for absolute Laplace convergence
and interchange. Signed measures with these Laplace transforms
are unique. Push forward by cosh v, damp by exp(−t), then push
the finite measure to [0,1] by exp(−t). Equality of all moments
follows by using py=1,2,… . Polynomial approximation gives
equality of measures. Undo the maps and the positive damping
on compact intervals. Thus the continuous density must agree
almost everywhere with −D, impossible by (6).

A finite union of cuspidal eigenspaces gives (5) by separation
of variables and square integrability at infinity. More generally
the genuine cuspidal expansion converges on compact sets by
spectral truncation in Laplacian power domains and local Sobolev
embedding. One can group equal eigenvalues before testing (5).
The obstruction concerns the coefficients after removing K.
It allows the cancellations of a genuine infinite expansion.
The [independent internal check](einstein_wave_referee_20261226.txt)
received the unboundedness premise and cuspidality as assumptions.
It checked the transform and summability argument. The explicit
growth (6), choice of B and match to the cited theorem are lead
work. The growth proof avoids reliance on any exceptional-eigenvalue
exclusion.

### A target for an actual spectral calculation

In the normalization of (5) there is a useful large-height check

    lim_{y→∞} C_1(y) / [√y K₀(2πy)] = 2 M_1(5/4) − M_2(2)
                                      > 2.4 × 10¹².

Indeed the transformed measure has density −D through a neighborhood
of zero with no atom. The gap removes both F contributions there.
For Θ the spin-one pair at zero shifts twice to h, matching
the four spin-two pairs at h. The normalized kernel exp(−py cosh v)
divided by K₀(py) concentrates at zero. Outside a fixed neighborhood
use absolute convergence at y=1 and exponential suppression relative
to K₀(py), which is bounded below by a positive constant times
exp(−py)/√y for y≥1 by integration through 1/√y. Continuity gives
the displayed limit. It is a limit of the full smoothed signal.
Taking the limit in each spectral term and summing without a
uniform tail would lose precisely the issue in (5).

## Replay and research decision

In the bootstrap environment after the quota check run

    python scripts/einstein_radius.py
    python -m unittest tests/test_einstein_{links,cusp,radius}.py

These tests include a direct divisor-pair check of the two shifts,
a missing-factor failure and both sides of the rapidity fold.
They are internal controls. The E72 exclusion and E73 necessary
condition do not require a finite truncation of unknown levels.

Work with a smoothed cusp expansion next. Keep its Bessel factors
and bound both the omitted frequencies and the unknown heavy
primaries. On the open interval in E72 the spin-one transformed
measure of C is fixed, since F has no atoms in either band and
the Θ shifts cancel. Test how accurately a finite window can
detect this forced response. A limit on its own cannot justify
a finite exclusion. Seek a quantitative bound before computing
a catalogue of eigenforms. A successful construction must still
enforce positivity, integer multiplicities, discreteness and the
full crossing conditions.
