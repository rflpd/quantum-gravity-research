# E69–71 · Two necessary changes to the high spectrum

26 December 2026. [Milestone 1](project_einstein.md) stays open.
Restoring the full continued kernel removes the large E66 defect.
Even so, discretizing that kernel with the common quadrature and
joint rounding below fails a different necessary condition for
**every** choice of bounded spins. A modular correction supplies
the missing leading term. A second test shows why this still leaves
substantial work. All comparisons concern the torus trace.

## E69 · Separating missing images from quadrature

Use p=2π, a=21/4, t=Δ−a, g=11/4, and the complex invariant with
factor √y and phase exp(ipJx) as in [E68](einstein_reconstruct_20261226.md).
Let M be the exact signed vacuum completion in [Chang, Liu and Ma,
v2](https://arxiv.org/pdf/2609.39930v2) (CLM), §2.4, (3.4)–(3.7)
and Appendix A. Its threshold atom is −6 at t=J=0. It has a
continuum and is outside the milestone. Use the same vacuum in M
and the unknown F, with spins 0, +1, −1, 0 at energies −a, 1−a,
1−a, 2−a and signs +, −, −, +. The E66 high comparison on M is
exactly zero by modular invariance and exact low cancellation.

### Controls before modifying M

The [checker](../scripts/einstein_cusp.py) contracts the E66 first
direction with the |J|>22 projection of

    Θ_R = √y Σ_{n,m∈ℤ} exp(−πy(n²/R²+m²R²)+ipx nm).

Poisson inversion exchanges the axes and gives the S law, as in
E68. The factor 4 for n,m>0 combines all signs by cosine. Sum
through 26 on each axis and bound each omitted Gaussian by the
first missing term divided by one minus the largest subsequent
ratio, counting both signs. The full other axis costs ≤1+√(π/b)
for exponent −b n². Multiply by twice the sum of absolute link
weights and sum over heights. All heights are below one.

| Grid, R | Absolute upper bound | Lower bound omitting √y |
|---|---:|---:|
| 0, 1 | 2.32 × 10⁻¹⁵⁴ | 6.80 × 10⁻²¹ |
| 1, 3/2, reserved | 1.88 × 10⁻⁷⁹ | 4.18 × 10⁻²¹ |

The exact null identity comes from Poisson and the invertible
system in [E66](einstein_links_20261226.md). These small upper
bounds check the implementation.

### Explicit bound for the continued term

We use the CLM result (A.16) that A=sup over j≠0 of
|Z_{j,1}(1/2)|/√|j| is finite. Here is an explicit constant
for this application. Take their auxiliary modular sum P with
one direct primary (t,J)=(1,1). In the nonconstant-in-image part
of Q, a summand costs at most 2 min(2,p²(t+J)/m²), since
|S|≤m and the second cosine is one. Integrating this decreasing
majorant from zero to infinity gives ≤16π√t. Against
√y exp(−pyt) dω_J, where dω_J=dt/√(t²−J²), this contributes
less than 37 exp(−py|J|) per Fourier mode. Use
√t/√(t²−J²) ≤ 1/√(t−|J|).

Write Θ=Θ_1. On a fundamental domain Y≥0.86 the direct term
has modulus <1 and the scalar 2√Y cancels in P−2Θ. The remaining
theta part costs <2 by summing the geometric majorant for
exp(−πY n²) for positive n (each scaled term decreases).
The 37 bound summed over spins costs <38. Each continued term
costs at most A exp(−pY|J|), by the integral for K₀ and
cosh u≥1+u²/2. Thus globally

    |P−2Θ| ≤ 41 + 2z A/(1−z),    z=exp(−0.86p).

Extract a signed nonzero J coefficient at y=1/(4|J|).
The continued part has modulus |Z| K₀(π/2)/√|J|. The direct
term costs ≤1, the other density ≤37 and twice the theta
coefficient ≤4 by d(j)≤2√j. Bound K₀(π/2) from below by
exp(−π cosh(1/2)/2)/2 on the first half unit of its integral.
Taking the supremum and allowing 90 for all constant terms gives
A<1200. Reversing both Kloosterman indices gives the other sign.

### Real nodes for the full continued density

For j=|J|≥23 write t=j+2s², X=√(j+s²), α=p√10.5, β=p√6.5.
In (3.7) write S_l=S(j,l;q), c(z)=cosh(αz/q),
d(z)=cosh(βz/q), and set

    B_q(X,s) = S_0 [c(X)c(s)+d(X)d(s)]
                 − S_1 d(X)c(s) − S_{−1} c(X)d(s),
    C_j = −Z_{j,1}(1/2)−Z_{j,−1}(1/2),
    G_j(s) = 4/X [ C_j + Σ_{q≥1} (B_q(X,s)−B_q(0,0))/q ].

This is the M measure per sign in ds, since dω_j=2 ds/X.
The zero arguments in B_q(0,0) are simultaneous formal arguments.
Keeping this subtraction and the continued term is essential.
Use [E65](einstein_dense_20261226.md) Gauss–Legendre order
N=32+8 floor(√(2^(k+1)))+m² for 2^k≤j<2^(k+1) on each
[m,m+1], m≥0. The unrounded mass is w G_j(s) at each node of
weight w. No approximation to the continued zeta is inserted.

At a real node put D=α(X+s). The q=1 term in brackets is
[c(X)−d(X)][c(s)−d(s)] ≥ exp(D) min(1,s²)/8. Factor the
difference at z≥0 into exp(αz)/2 times the two factors
1−exp(−(α±β)z), using concavity through z=1. As in E60,
N≤4X², s≥1/(2N²) and w≥1/N². The first node bound follows
from the Legendre endpoint value and the Markov derivative bound,
the weight bound from the reciprocal sum of squared orthonormal
polynomials through degree N−1 on the unit interval. Thus the
first term is at least exp(D)/(512 X⁸).

For complex s=u+iv use D=α(√(j+u²)+|u|), since
|Re X|≤√(j+u²). The identity from integrating the second
derivative gives |cosh z−1|≤|z|² exp(|Re z|)/2. Splitting a
product minus one into two differences and using |S_l|≤q
bounds the sum from q≥r by

    4 α² (j+2|s|²) exp(D/r),   r≥1,

using Σ q⁻²<2. This also proves local normal convergence away
from the square-root singularities. For real s the terms after
the first plus |C_j| cost ≤8000 X² exp(D/2). Their ratio to
the first is <2 × 10⁻⁸ by maximizing 8000·512 X¹⁰ exp(−αX/2)
at X=√23. Including 4w/X the mass is ≥exp(αX)/(4096 X¹³)
>8 × 10²⁹. This proves positivity at the chosen nodes only.
The same bounds and Gaussian damping give absolute thermal
convergence for every y>0. Local finiteness follows from the
bounded j,m at bounded t. Changing each mass by ≤2 preserves
these conclusions.

### Absolute cost of discretization

Use the Bernstein ellipse s=m+1/2+(z+1/z)/4, |z|=16.
Throughout it |v|≤4, |s|≤m+5, |X|≥√j−4 by factoring
j+s². The preceding estimate with r=1 gives

    |G_j| ≤ 40000 (j+2(m+5)²) exp(D).

For a supremum L of G_j(s) exp(−py(j+2s²)) on this ellipse,
the positive unit-sum rule differs from integration by ≤5 L
times 16^(−2N). Indeed the Chebyshev coefficients cost ≤2L/16^n
by the Laurent expansion. Sum the tail from 2N and charge both
integration and the rule. No √y factor is included yet.

Uniformly for 0<y≤1 the error summed over j≥23 and m≥0 is
bounded by a constant, using D≤α(√j+2m+10), thermal growth
≤exp(32p), and N≥24+8√j+m². The exponential in √j decays
because 16 log 16>α. This is a bound on the summed **errors**,
even when the two traces themselves diverge in the hot limit.

On the E66 grids set b=α/(2√72), c=0.23p. Tangency at 72 gives

    D−py Re(j+2s²)
    ≤ α√72−49b−23c + α²/[4(2c−b)] + 32·0.327p
      − (c−b)(j−23).

Here the maximum in |u| is taken after completing the square.
Use N≥72+m². The checker sums the polynomial against
exp(−(c−b)(j−23)) 256^(−m) and obtains <5 × 10⁻⁷⁶ per sign
at each height. The first direction has twice the sum of
absolute weights <9 × 10²² on either grid. Hence the total
quadrature change is <9 × 10⁻⁵³, before rounding. The E66
rounding budgets <1.729 × 10⁻¹⁸ and <9.432 × 10⁻¹⁹ carry
over because nodes and allowed changes are identical. The
[old residuals](einstein_links_20261226.md) above 10⁻⁸ therefore
come from replacing the full image kernel. These bounds do not
establish an exact zero for the discrete rule.

## E70 · A required high-spin correction

For any milestone solution let D=F−M. Both vacuum contributions
cancel exactly, regardless of parity. By the gap, F minus its
vacuum decays exponentially at large Y. The M continuum contributes
O(Y^(−1/2)) there by the scalar expansion below and exponential
damping at nonzero spin. Thus uniformly in x

    D(x,Y) = 6√Y + O(Y^(−1/2)).

The comparison D−6Θ is bounded on a fundamental domain and hence
everywhere. This uses the same arithmetic idea as CLM Appendix A,
here applied to a hypothetical gapped completion. Let H_K denote
removal of the Fourier modes |J|≤K. For any fixed reduced h/q,
q>0, bounded λ, and K≥1 with yK→0, we get

    lim_{y↓0} √y H_K D(h/q+λy,y) = 6/(q√(1+λ²)).             (1)

Indeed the full D has this limit after scaling by √y since the
modular image has height 1/[q²y(1+λ²)]. The low projection of
the bounded remainder costs only O(log(2K+1)) by integration of
the Dirichlet kernel. The |nm|≤K terms of Θ have either |n| or
|m| at most √K. Their cost after both √y factors is at most
2y(2√K+1)(1+1/√y), which tends to zero.

More generally take the coefficient D_j(y) of exp(ipjx). For
a fixed finite interval I of scaled spins, endpoints arbitrary,

    lim √y Σ_{yj∈I} D_j(y) exp(ipj(h/q+λy))
      = (6/q) ∫_{uv∈I} exp(−π(u²+v²)+ipλuv) du dv.          (2)

The same logarithmic estimate removes the bounded remainder.
In Θ take u=√y n, v=√y m, first on a compact square, then use
Gaussian tails. Partition the lattice into residues modulo q.
The boundaries have measure zero and the mean of exp(iph nm/q)
over residues is 1/q by the finite character sum. This proves
(2), also for just positive spins. At λ=0 every interval of
positive length has a strictly positive limit. The correction
cannot be supplied solely by moving a sparse collection of
bounded spins. The scale is a signed difference after thermal
weighting, not a count of six new objects at every spin.

An [isolated internal referee](einstein_cusp_referee_20261226.txt)
received only the general claim for continuous invariant D with
b√Y+O(1) growth and the growing-cutoff question. The referee
independently obtained (1) with b in place of six, plus a sharper
integral profile. Equation (2) and the full-density application
are lead work. The independent result at λ=0 agrees with (2)
by taking the complement of a symmetric interval. The saved
first verdict includes further general statements unused here.

### Consequence for the E69 rule

Keep only |J|>22 in the test. At x=0 the unnormalized high
difference of the unrounded rule and M is O(1) by E69.
Applying the [E62](einstein_delay_20261226.md) joint rounding
on each dyadic spin block and unit s interval changes it by

    O(y^(−1/2) (1+|log y|)^6).

To see this, each two-dimensional prefix has signed error
O((1+k+log(2+m))⁵) after dyadic decomposition. Include the
absolutely summable initial rational approximation errors
separately. Two partial summations against the decreasing
weights charge this times exp(−py(2^k+2m²)). Sum the Gaussian
in m and the geometric spin blocks. Incomplete initial blocks
can be clipped, retaining the same incidence bound. This proof
uses only the counts' rounding discrepancies, so it applies
equally to the new masses.

Both terms vanish after multiplication by y, one √y from
the trace and one from (1). The required limit is six.
**No bounded-spin completion exists** for the unrounded
rule or any joint rounding satisfying this estimate, even if
an arbitrary fixed number of further spins can be changed.
No such conclusion follows for general errors bounded by
two per node. The result also allows a new construction with
a coherent bias. For instance adding the |J|>22 part of 6Θ
with integer counts supplies exactly the leading correction
and preserves E66. This is a proposed high part only. The
full Θ has forbidden low terms and cannot be added uncritically
to a physical spectrum.

For Θ alone, direct scaled high sums at y=1/n² give

| n | x=0 | x=1/2 | x=1/3 |
|---:|---:|---:|---:|
| 64 | 0.902958 | 0.448650 | 0.296092 |
| 256 | 0.987713 | 0.490865 | 0.325140 |
| 1024 | 0.997766 | 0.497964 | 0.331356 |
| Limit | 1 | 1/2 | 1/3 |

These are independent truncations at 7n on each axis with
Gaussian tail bounds, removing every product through 22.

## E71 · A second condition after the threshold repair

Let B=F−M−6Θ. In fact the same argument applies to any fixed
finite linear combination of Θ_R of total coefficient six in
place of 6Θ. Write B_j for its signed Fourier coefficient and
e_j=B_j/√y. Then there exist 0<δ<L<∞ and η>0 such that, for
all sufficiently small y,

    η ≤ y Σ_{δ≤y|j|≤L} |e_j(y)|² ≤ sup |B|².                  (3)

Thus the thermal sums must have a nonvanishing root mean square
difference in a moving spin range even after the leading
correction. This is an existence bound on a range, with no
numerical estimate of the onset.

### Why a nonconstant cusp remains

At J=0 expand (3.7) at t=0. For input (u,l) the first coefficient
of t is −8π²u Σ S(0,l;q)/q³. For l=0 the sum uses φ(q), for
l=±1 it uses μ(q) by inclusion-exclusion. Combining the four
vacuum terms gives the scalar density with respect to dt/t

    68π² t Σ_{q≥1} (φ(q)−μ(q))/q³ + O(t²)
       = 68π² t (ζ(2)−1)/ζ(3) + O(t²).

This agrees with the n=1 mixed and scalar entries of
[E27](einstein_repair_20261223.md). Absolute convergence of
the local power series follows from |S|≤q and the subtracted
cosines. The arithmetic control uses the first 256 terms and
0≤φ(q)−μ(q)≤q for the remainder. Integrating the first term
against the thermal weight gives, uniformly in x,

    B(x,Y) = −A/√Y + O(Y^(−3/2)),
    A = 34π (ζ(2)−1)/ζ(3) = 57.308505… .

The scalar Taylor remainder integrates to O(Y^(−3/2)), and
the rest beyond a fixed small energy is exponentially small
by absolute thermal convergence. No extra inverse power comes
from the lattice, whose nonconstant terms have a fixed gap.
This also proves a global bound on y|∂_x B|. On the fundamental
domain, both scaled derivatives are bounded by the same
convergence with one polynomial factor, using the scalar
expansion for the vertical derivative. The hyperbolic gradient
norm is modular invariant, giving the bound everywhere.

### Elementary proof of (3)

Take a large fixed H and Q=(Hy)^(−1/2). For every reduced r=h/q
modulo one with Q/2≤q≤Q take x=r+uy, 0≤u≤1/4. The transformed
heights at x and x+y are respectively

    1/[q²y(1+u²)]  and  1/[q²y(1+(1+u)²)].

Both are between H/3 and 4H. Their leading cusp values differ
in absolute value by at least A(√2−1)/(2√H), since
q√y≥1/(2√H) and the difference of the two square roots is
increasing with u. Choose H large enough that the uniform
remainders together cost less than half that bound. Distinct
fractions are at least Q⁻²=Hy apart. The intervals of length
y/4 are disjoint and their total length stays bounded below by
a positive constant depending on H. Indeed summing φ through
Q gives Q²/(2ζ(2))+O(Q log Q) by substituting
φ(n)=n Σ_{d|n} μ(d)/d and summing the remaining integers.

Hence ∫₀¹ |B(x+y,y)−B(x,y)|² dx ≥ c_H>0. Parseval gives
Σ |B_j|² |exp(ipjy)−1|² on the left. The part with y|j|<δ
costs ≤(pδ)² sup |B|². The part with y|j|>L costs at most
4 sup |y∂_x B|²/(pL)² by derivative Parseval. Choose δ small
and L large to leave at least c_H/2 in the middle. Since the
phase factor squared is at most four, (3) follows with
η=c_H/8. The upper bound is ordinary Parseval.

At the unrounded E69 nodes plus 6Θ the sum over high spins of
|e_j| is bounded uniformly by the E69 estimate. This violates
(3) as y tends to zero. The E62 joint rounding estimate alone
does **not** imply a vanishing mean square. The biased rounded
case therefore remains open under this test. For a future
construction the same argument makes the upper bound in (3)
important as well. A divergent mean square also fails.

## Replay and decision

After the project quota check, in the bootstrap environment run

    python scripts/einstein_cusp.py
    python -m unittest tests/test_einstein_{links,cusp}.py

These controls test the constants, exact lattice signs, rational
projection, a growing-cutoff failure and scalar slope. They do
not enumerate the infinite spectrum. The analytic arguments
supply the infinite tails. No new measurement or priority claim.

The large-c CLM construction already cancels the threshold with
a modular component and then repairs the spectrum. Our failure
concerns direct discretization without that step, and, in (3),
a specific class of overly accurate approximations after the
step. It does not address all CLM repairs at c=64. Next target
a modular contribution with a continuous scalar term, and test
its coupled rotating response before any further rounding.
