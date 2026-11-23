# Scalar logarithm and normalization audit

Date: 2026-10-01. This advances the
[fixed-theory protocol](holographic_fixed_theory_entropy_protocol_20261001.md).
The leading logarithmic boundary coefficient can be isolated conditionally;
neither its independent bulk reproduction nor the physical spin-zero
completion has been established. No novelty claim follows.

## Source observations

[1811.05710v4](https://arxiv.org/html/1811.05710v4#S4.SS1),
equations 2.17 and 4.8-4.13, supplies the chiral residue. Section 3.1
factorizes VMFT; section 3.2 footnote 16 excludes discrete-times-discrete
states from its large-spin guarantee. [2107.07516v3](https://arxiv.org/html/2107.07516v3#S2.SS4),
equations 2.34 and 2.36, prints twice that unsquared ratio but a coefficient
corresponding to its square. The [earlier audit](holographic_scalar_source_normalization_review_20261001.md)
records separate dimension and entropy-amplitude inconsistencies.

## Independent asymptotic calculation

Define the positive chiral residue r, with Q=b+1/b, c=1+6Q^2 and
h=alpha(Q-alpha), on the small-b light branch. The ordinary-gamma form
lets us evaluate the ratio without implementing Barnes double gamma:

```text
r = (Q-2alpha)^2/[Q(Q-4alpha)]
    * product over t=b,1/b of
      Gamma(1+t^2-2t alpha)^2 /
      [Gamma(1+t^2) Gamma(1+t^2-4t alpha)].
```

The rational factor occurs once, outside the product. For x=b^2,
alpha/b=h+h(h-1)x+O(x^2). The rational factor and t=b ratio are each
1+O(x^2). For the other ratio put z=1+1/x and d=2alpha/b. Taylor
expansion at large z gives

```text
2 logGamma(z-d) - logGamma(z) - logGamma(z-2d)
    = -d^2 psi'(z) + O(z^-2)
    = -4h^2 x + O(x^2).
```

Since x=6/c+O(c^-2), our resulting three expansions differ:

```text
r     = 1 - 24h^2/c + O(c^-2),
2r    = 2 - 48h^2/c + O(c^-2),
2r^2  = 2 - 96h^2/c + O(c^-2).
```

Thus the printed unsquared expression and its printed expansion cannot
both hold in the same convention. Two chiral factors and the stipulated
identical-scalar pairing give 2r^2 as formal VMFT data. This explains the
algebraic discrepancy; it is not a proof that this formal completion is
the full spin-zero OPE coefficient of a physical CFT. No amplitude is
silently chosen in the entropy computation below.

The pole momentum 2alpha also gives, independently of the amplitude,

```text
h_X = 2h - 2alpha^2,
Delta_X = 4h - 4alpha^2 = 4h - 24h^2/c + O(c^-2).
```

This reproduces the formal vacuum-sector binding shift gamma=-24h^2.
Whether it is the complete physical spin-zero binding shift requires
controlling nonvacuum exchanges and contact interactions. A large-spin
statement is not that control. Setting a bare scalar quartic coupling to
zero does not by itself reconstruct a crossing-consistent correlator.

## Mixture dependence from replicas

Work at a fixed theory as in the preceding protocol. Let X be a
unit-normalized scalar primary with zero vacuum one-point function,
endpoint expectation C, and leading dimension 3. Then

```text
<X>_rho = epsilon C,
<X_i X_j>_(rho tensor ... tensor rho) = epsilon^2 C^2,  i != j.
```

This is exact in epsilon: the other replica sheets contribute the sum
(1-epsilon+epsilon)^(n-2)=1. It is not an extrapolation of a small-epsilon
Taylor remainder or an average of endpoint entropies. The leading scalar
term of the short-interval replica ratio has the form

```text
R_n includes (epsilon^2 C^2/2) (theta/(2n))^(2Delta_X)
             * n sum_(k=1)^(n-1) csc(pi k/n)^(2Delta_X).
```

For Delta_X=3 the integer replica sum is the polynomial

```text
sum csc(pi k/n)^6 = (n^2-1)(2n^4+23n^2+191)/945,
d/dn [n sum csc(pi k/n)^6] at n=1 = 16/35.
```

The integer sums and derivative are checked independently in the tests.
Selecting the physical continuation near n=1 remains an input; matching
integer values alone does not prove uniqueness of analytic continuation.

Write C^2=2+a/c+..., Delta_X=3+q/c+..., and use the usual smooth replica
continuation. Only differentiating the interval power produces the
leading logarithm. The derivative of the replica kernel and the
order-1/c amplitude a contribute nonlogarithmic terms instead:

```text
DeltaS_X = -epsilon^2 theta^6/140
           * [1 + (2q/c) log(theta) + nonlogarithmic/c + ...].
```

With c=3/(2G), the conditional order-G logarithmic coefficient is
`-q epsilon^2/105`. It depends on the leading C^2=2, but not a.
Changing the reference inside log(theta) changes only the nonlogarithmic
constant; theta is dimensionless on the unit cylinder.

## Matching target and its assumptions

In the fixed-bare-mass endpoint convention, delta_h=3 M1/4=-27/16.
Keeping the binding shift symbolic, q=gamma+4delta_h=gamma-27/4.
If the physical composite has the formal vacuum-sector value
gamma=-27/2, q=-81/4 and the result becomes

```text
DeltaS at G theta^6 log(theta)
    = (27/140) G epsilon^2 theta^6 log(theta).
```

Relative entropy has the opposite sign because the vacuum modular
energy is analytic in theta here. The coefficient decomposes into
9/140 from the stipulated endpoint self-energy and 9/70 from the
stipulated binding shift. This decomposition of boundary data does not
assign individual gauge-dependent bulk entropy or area contributions.

Sufficient assumptions are a fixed theory and common entropy regulator;
a unitary CFT with smooth physical replica continuation; fixed epsilon;
the stated leading normalization; and a single relevant dimension-three
scalar family. Every other nonvacuum family with a state-dependent
one-point function must have primary dimension above 3+eta for a
c-independent eta>0. The odd elementary scalar is excluded by Z2.
This spectral condition is an input, not proved by Z2 or the residue.

The scalar weights (3/2,3/2) exclude mixing with dimension-three stress
descendants. A single X with only vacuum-family insertions has zero
uniformized vacuum correlator. Two X insertions already cost dimension
six; adding stress costs at least eight. Vacuum-family terms through
dimension six have protected dimensions, hence cannot supply this
logarithm under the fixed-CFT assumptions. A different defect prescription
or running coupling would require separate analysis.

Degeneracy matters. For orthonormal leading scalar operators with
dimension matrix 3I+Q_matrix/c and endpoint one-point vector v, the
coefficient is instead `-G epsilon^2 v^T Q_matrix v/210`. One anomalous
dimension then does not suffice. Lower-dimensional families can contribute
through descendants or higher replica products and invalidate this
single-family target.

## Bulk ledger and feasibility decision

The target constrains the SUM of terms in the
[order-G ledger](holographic_next_order_ledger_20261001.md). It does not
determine how much arises from metric response, surface displacement,
interacting matter, dressing or local renormalization. Fitting a missing
bulk term to 27/140 would not independently reproduce it.

GO: first verify the physical spin-zero binding input in the specified
Einstein-scalar theory, including boundary conditions and contact scheme.
Then isolate the logarithmic part of the combined bulk calculation with
all potentially contributing ledger entries accounted for. This gives
a sharper test than another isolated one-particle mass coefficient.

NO-GO: claim the full nonlogarithmic theta^6 coefficient, a uniform finite-G
error bound, a completed bulk logarithm, or a time-dependent extension.
The numerical single-exchange function is a derivative diagnostic, not
an exact finite-c state entropy. Its use of sin(theta/2) does not determine
the omitted descendant terms. Original novelty qualification remains open.

Two separate agents challenged, respectively, the replica/log derivation
and the chiral/OPE calculation. Both agreed under the listed assumptions;
the latter independently evaluated the ordinary-gamma expression and
checked the displayed PDF. This is agent scrutiny, not external review.
