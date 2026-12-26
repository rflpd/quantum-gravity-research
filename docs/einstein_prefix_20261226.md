# Coarse integer tests for the entire modular spectrum

26 December 2026 · E57 · [Project Einstein](project_einstein.md)

**Result.** The frozen torus problem is equivalent to feasibility at
unbounded orders N of finite integer linear systems with O(N³) variables,
O(N²) rows and O(N log N) bits per coefficient. Even unrelated feasible
solutions at unbounded orders would suffice. We have no such sequence.
The result controls description size. It supplies no polynomial-time
solver and no bound on the order that would decide existence.

**Why change the method?** At order 25 the [E51](einstein_jet_20261226.md)
mesh has denominator 2^133. The new mesh has denominator 25. The
two methods place different demands on a finite example. E51 demands
accurate equalities and keeps a longer tail. Here a proof of the sign
of the omitted tail gives one-sided inequalities. Accuracy need only
improve for each fixed derivative. Finite tests are consequently weaker.
The [application](einstein_chiral_20261226.md) shows how much can escape
detection at 27 and how to reject it using independent temperature tests.

## Finite problem

Use cL=cR=64, Virasoro only, one vacuum, no other currents. Write
a=21/4, p=2π, g=11/4, t=Δ−a, integer signed J, and t≥max(g,|J|)
for all nonvacuum primaries. Require a locally finite spectrum with
positive integer multiplicities, thermal convergence for all positive
inverse temperatures and full S and T. Define

    P_mn(t,J) = t^m T_m(J/t) L_n^(2m)(4πt)
    V(f) = Σ_{i,j∈{0,1}} (−exp(−p))^(i+j) f(i+j−a,i−j)
    R(f) = V(f) + Σ_{t<N} count exp[−p(t+a)] f(t,J).

T_m is Chebyshev of the first kind. Use its polynomial extension.
The [change of basis](einstein_oriented_referee_20261226.md#crossing)
spans each exact total degree of the chiral Laguerre products.
Indeed the angular and radial functions have the required eigenvalue,
and at fixed t the highest power of J separates each angular degree.
An alternative proof uses the chiral orthogonality measure, which in
t and s=J/t is proportional to exp(−4πt) dt ds/√(1−s²). Chebyshev
orthogonality separates m and each remaining radial weight is
t^(2m) exp(−4πt). These polynomial identities also hold at vacuum points.

For integer N≥3 use one nonnegative integer for each signed cell

    floor(Ng) ≤ i < N²,    |J| ≤ floor(i/N),
    max(g,i/N) ≤ t < (i+1)/N.

The spin boundary is a cell boundary. The total count is at most
C=2^(16(N+6)). Put D=2^(32N). For each odd d≤N take the test f=P_0d.
For m+n=d−2, m,n≥0, take both tests

    f = ρ P_0d ± P_mn,    ρ=N^m |L_n^(2m)(4πN)/L_d(4πN)|.

Require the following integer upper estimate of R(f) to be nonnegative.
Use the same count variables across every test. For a cell [b,b+h)
write W(t)=exp(−p(t+a)), z(X)=f(b+X,J). Define

    H = max(W(b) z(0), W(b+h) z(h))
        + W(b) h²/8 Σ_k |[X^k](z″−2p z′+p² z)| h^k.

Linear interpolation error is bounded by h²/8 times the maximum
absolute second derivative. Thus H bounds every weighted atom on
the closed cell, including any interior maximum. Choose integers
in [DH,DH+2) and [DV(f),DV(f)+2) for the column and vacuum term.
The [column generator](../scripts/einstein_prefix.py) increases
Arb precision until both endpoints of each enclosure justify the
chosen integer. Choose once per entry. No exact tie decision is needed.

The grid has at most N²(2N−1) cells. The number of rows is the sum of
2d−1 over odd d≤N. For encoding size all roots of the Laguerre factors
in a row are between 0 and 4d by the [compression argument](einstein_oriented_20261226.md#a-general-comparison-for-the-unseen-tail).
At x=4πN the ordinary denominator has magnitude at least (8N)^d/d!.
The numerator including N^m is at most N^m(13N)^n/n!. Hence ρ is at
most exp(O(N log N)). Direct binomial expansion of both polynomial
families gives the same bound on absolute coefficient sums, even
after substitution of t=b+X, |J|≤N, differentiation twice and
evaluation at the fixed vacuum points. The exponential weights on
the cells are below one. This proves the bit bound including D.

## Proof in both directions

**Necessity.** Each polynomial has zero full weighted sum including
the vacuum. The [E56 tail comparison](einstein_oriented_20261226.md#a-general-comparison-for-the-unseen-tail)
makes every listed polynomial nonpositive on t≥N, including t=N.
For clarity, the ordinary Laguerre roots dominate in descending order
the generalized roots from compression to x^m times polynomials of
degree below n. Pad the latter with m zeros. Above 4d the paired
factors (x−β)/(x−α) decrease for β≤α, and the two remaining factors
1/(x−α) also decrease. Thus the endpoint ratio suffices for the
entire tail. The T_m factor has magnitude ≤1. Truncation and both
upper roundings preserve each inequality. The degree-one equality
gives Σ W(t)(4πt−1) over all copies equal to V(P_01)<68. Since
4πg−1>33 the total weighted mass is below 3. The count at t<N is
below 3 exp(p(N+a))<C. This proves feasibility at every order.

**Sufficiency.** Choose any unbounded sequence of feasible orders,
increasing after extraction. Place all copies at their clipped left
endpoints. Write μ_N for the resulting nonvacuum counting measure
times W and M_k,N for its integral of (1+t)^k. For any fixed row
degree d, ρ=O_d(N⁻²) by leading powers. The polynomial and its
first two derivatives are bounded throughout the cell by constants
times (1+b)^d, since |J|≤b. The translated absolute coefficient
majorant satisfies the same bound for h≤1. Therefore the excess of
H over the left value is at most K_d W(b)(1+b)^d/N. All additive
rounding costs together are below 2(C+1)/D, which tends to zero.

First use only the thermal rows. For each fixed odd d,

    V(P_0d) + ∫ L_d(4πt) dμ_N ≥ −K_d M_d,N / N − o(1).

At d=1, 4πt−1 dominates a positive constant times 1+t across the
support, so for large N the term on the right can be absorbed. This
bounds M_1,N and the mass uniformly. For any fixed odd d the negative
leading term gives L_d(4πt)≤A_d−c_d(1+t)^d with c_d>0. Absorb the
same error for large N, using the mass bound for A_d. This bounds
M_d,N, hence all smaller moments. No estimate uniform in d is needed.

Undo W on compact intervals. The number of copies there is uniformly
bounded. Extract a subsequence of locally finite counting measures by
ordering individual copies by t, padding by infinity, and taking a
diagonal subsequence on compactified support. Only finitely many
indices can reach each bounded interval. Integral counts survive,
collisions add and both gap equalities are closed. For any q>k the
weighted degree-k tail beyond T is bounded by M_q,N/(1+T)^(q−k).
Consequently each fixed polynomial integral converges. In each pair
of inequalities the error tends to zero and ρ times the thermal
residual tends to zero. Both signs force exact crossing on P_mn.
Every odd total degree occurs by taking d=m+n+2.

**From moments to modularity.** Polynomial moments alone would not
suffice. Apply the [E51 factorial argument](einstein_jet_20261226.md#why-increasingly-accurate-finite-witnesses-suffice)
to the limiting measure. For odd d, x=4πt≥8d gives −L_d(x)≥(x/2)^d/d!
by the root bound. Below 8d the magnitude is ≤(8d)^d/d!, and the
vacuum terms are bounded in total by 4(4d+21π)^d/d!. The exact
thermal equation thus bounds the d-th moment by K B^d d! for fixed
K,B, enlarging them for even degrees using the next odd moment.
This yields a positive exponential moment and absolute convergence
near both chiral temperatures equal to one. The odd equations
therefore imply the analytic S identity near that point.

If the positive primary thermal series had a positive abscissa σ
of convergence, then σ<1. The S image evaluated at 1/b divided by b,
less the vacuum at b, is analytic across b=σ. It agrees with the
primary series just above σ by continuation along the real interval.
Its derivatives there give, by monotone convergence from above,
the signed Laplace moments at σ. The convergent Taylor series for
a small shift to σ−ε now sums nonnegative terms to a finite value.
This contradicts the abscissa. Thermal convergence follows for
all b>0. Nonnegative chiral energies bound compact complex domains
by the diagonal sum at the smaller real part. This applies also
on the S image. Hence the analytic identity extends to both right
half-planes, and integer spin gives T. This proves the equivalence.

## Internal challenge and finite checks

A fresh reviewer received the statement, cell error condition and
model without the proof or implementation. First verdict passed both
implications. Their independent argument used orthogonality and a
Jacobi matrix trace-power comparison with the extra 2/x term in the
logarithmic derivative. They did not review the program. Their
closing sentence could be read as asserting existence. That does
not follow until the unbounded feasibility assumption is proved.
No external review or priority claim.

The [tests](../tests/test_einstein_prefix.py) check every column
at N=3 against direct degree-one and degree-three formulas, exercise
gap and spin boundaries, and reject a population of order exp(p(N+a))
escaping at t≈N while retaining nonzero weighted mass. Such examples
explain why local convergence alone would fail. The E56 controls
below supply positive finite tests. They are not full spectra.

| N | Candidate cells | Rows | Occupied 88 / 90 | Minimum rounded residual divided by D, 88 / 90 |
|---:|---:|---:|---:|---:|
| 9 | 663 | 45 | 74 / 71 | 0.8915 / 0.9155 |
| 25 | 15435 | 325 | 209 / 213 | 0.1370 / 0.1396 |
| 27 | 19475 | 378 | 211 / 211 | 0.1237 / 0.1251 |

Values in the last column are rounded down. Replay uses the exact
decimal proposals, splitting the paired counts. Only occupied
columns need evaluating. This checks the inequalities as integers.
The new N=27 pass and the E51 order-27 failure are consistent
because these finite relaxations differ.
