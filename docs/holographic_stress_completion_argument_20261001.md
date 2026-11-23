# Stress blocks and the full exchange completion

Date: 2026-10-01. This is a diagnostic of what the formal lowest-scalar
target retains, not a construction of a new physical CFT. The external
scalar has fixed physical D=3/2, unit two-point normalization, and
c=3/(2G). All displayed interacting quantities are coefficients of G.
The minimal bulk action and previous full-exchange results are unchanged.

## A specified block sum

Let k(w)=w^2 2F1(2,2;4;w). The elementary expression, continued with
its logarithm rather than repeatedly resetting to a principal branch, is

```text
k(w)=6[(1-2/w) log(1-w)-2],
T(z,b)=D^2/3 [k(z)+k(b)],
U=zb, V=(1-z)(1-b),
S(z,b)=T(z,b)+(U/V)^D T(1-z,1-b)
                  +U^D T(1/(1-z),1/(1-b)).
```

T is the direct-channel two-chirality stress block. S is an explicitly
defined three-channel stress-block sum. We do NOT identify it with the
entire finite-c VMFT construction. Whether its leading two coefficients
coincide with those of the formal target is a separate, testable question.
It must not be called a physical crossing completion merely because all
three channels appear in its definition.

On the Euclidean section b=conjugate(z), U and V are positive. On the
diagonal 0<z=b<1, the third block is evaluated on opposite chiral banks
of its cut; their imaginary parts cancel. Thus

```text
S(z,z)-T(z,z) = z^3 [A(z) log(z)+B(z)],
A(z)=4D^2[-(1+z)/(1-z)^4+(2z-1)],
B(z)=4D^2[-2/(1-z)^3-(2z-1)log(1-z)-2].
```

This formula specializes the powers to D=3/2. Its analytic limits are
A(0)=-8D^2=-18 and B(0)=-16D^2=-36. Therefore

```text
S(z,z)=T(z,z)+z^3[-18 log z-36]+o(z^3),
K_S=-9, a1_S=-36.
```

These are exactly the previously stipulated formal two-chirality target
data. This equality is for two leading coefficients, not for functions
or a full operator spectrum. It is not a fitted equality: the only inputs
are the Ward-normalized stress block and the stated channel factors.

## Closed-loop obstruction

Take a loop z around 1 counterclockwise, b=conjugate(z) clockwise, not
enclosing 0 and avoiding both singular points. U=|z|^2 and V=|1-z|^2
stay positive, so their real powers have no monodromy. The holomorphic
logs entering the three blocks change by

```text
log(1-z):            +2pi i,
log(z):                   0,
log(-z/(1-z)):       -2pi i.
```

The antiholomorphic changes have opposite signs. Applying the rational
prefactors in k gives the exact change after returning to the same point:

```text
delta S = 8pi i D^2 (z-b) [1/U-U^D].
```

For example start at z=1+i/2, b=1-i/2, and use radius 1/2 about 1.
Then U=5/4, and

```text
delta S = 18pi [5sqrt(5)/8-4/5] > 0.
```

Positivity follows already from U>1 and D>0. It does not require numerical
precision. This nonzero Euclidean monodromy rules out S as a single-valued
four-point function of the identical local scalar. A routine that resets
every logarithm to its principal branch at the endpoint would report zero
change incorrectly; the implementation includes that negative control.
The loop test diagnoses this S only, not every possible physical theory
with the same two coefficients.

## What the full exchange adds

The full correlator F1 was constructed earlier from the three complete
graviton exchange diagrams, including regular terms and the dimensional
pinching-pole contribution. Define the diagnostic remainder R=F1-S.
Using the independently residue-derived coefficients of F1 gives

```text
R(z,z)=z^3[9 log z+(a1_EFT+36)]+o(z^3),
delta K=9/2,
delta a1 in [21.1715536156,21.1717396610].
```

The interval is the existing exact rational a1 enclosure shifted by 36;
no finite-z fit enters it. The direct diagram contributes -3/8 to delta a1
after stress subtraction. Each crossed diagram contributes the difference
between its complete finite residue and its corresponding stress block.
Neither dropping a regular Mellin term nor adding a fitted quartic was used.

This subtraction locates the change relative to a specified stress-only
construction. It is NOT an independent second derivation of F1, a proof
that monodromy uniquely fixes R, or an identification of S with full VMFT.
The remainder carries nonlocal exchange content; it need not be a local
contact. The previous contact-invariant gap still excludes one
derivative-free contact as a way to remove both changes. A local contact
cannot repair S's Euclidean monodromy either: adding a single-valued
function cannot cancel a nonzero monodromy. This last observation is a
function-level restriction on S, distinct from the two-datum exclusion.

## Relation to prior art

The distinction being tested is already present in
[1811.05710v4, section 3.1 and section 5.1 footnote 25](https://arxiv.org/html/1811.05710v4).
That source distinguishes VMFT from a single-valued Euclidean correlator
and distinguishes a vacuum block from the full gravitational dressing,
including double-trace exchange. Our explicit S and its loop diagnostic
illustrate this distinction; they do not establish a newly discovered gap.
The separate target audit checks whether block normalization or operator
identification changes the formal a1 comparison. No source is claimed
to contain the particular S construction or the local formulas above.

Floating loop tracking and full-exchange rows are diagnostics, not interval
certificates. The analytic monodromy and residue/series arguments provide
the conclusions. No finite-G remainder, uniqueness, empirical physics,
publication error or novelty claim follows.
