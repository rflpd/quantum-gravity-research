# Static primary mixed-state coefficient: reconciliation and model review

2026-10-24. Bounded independent model review, not external peer review or a
novelty claim. Only this review file was created. No frozen inputs were
changed, no old pilots were rerun, and no finite-T implementation or order-G
calculation was undertaken. No applicable AGENTS.md was found in the
workspace ancestry or docs directory.

**Finding:** the [October 24 candidate](holographic_mixed_primary_kernel_candidate_20261024.md)
is exactly the G=0 specialization of the existing
[October 1 four-point argument](holographic_fourpoint_entropy_argument_20261001.md),
with the same state, probability coordinate, subtraction, contour and
normalization. There is no new static kernel or new small-interval result.
The elementary value at alpha=pi/4 is a useful additional evaluation of
that existing formula. I find no algebraic error in it:

```text
Q(pi/4,3/2) = 3pi/8 - 34/35
           = 0.20666867366760103585206269730124215300250995333709... .
```

The important qualifications are the real-scalar Wick multiplicity, the
coefficient-versus-Hessian factor of two, and the distinction between a
finite quadratic BKM coefficient and a controlled higher-order remainder.
The requested alpha=pi/4 is inside the former domain but outside the strict
domain of the previously proved L4 remainder bound.

## Exact reuse and normalization

Write sigma for the interval vacuum, tau for the reduced normalized
global primary state, and d=tau-sigma. The state is the affine mixture
rho_p=sigma+p d, with p the probability, not an unnormalized source coupling.
At a faithful regulator,

```text
Q = (1/2) g_sigma(d,d),
D(rho_p || sigma) = p^2 Q + o(p^2),
D''(0) = 2Q.
```

The [October 1 results](holographic_fourpoint_entropy_results_20261001.md)
and [source audit](holographic_replica_interaction_source_audit_20261001.md)
already establish the interface

```text
Q(alpha) = (1/2) integral_0^1 [F(z,z)-1] dx,
z = sin(alpha)^2 (1-x^2),
F_GFF(z,z)-1 = z^(2Delta) + [z/(1-z)]^(2Delta).
```

Their symbol a is the interval half-angle, hence equals alpha here; it is
NOT the October 24 thermal-circle fraction a. Their epsilon is p, their
D is Delta, and their full interval width theta is 2alpha. These notation
changes account for the apparently different presentation. In particular,
their theta^6/140 equals (16/35)alpha^6.

Read-only inspection of the frozen report confirms that its saved free
comparison grid is Delta=1.2,1.5,2.5 and alpha=.05,.15,.3,.45. It does not
contain alpha=pi/4. The reported agreement with the old bulk spectral
integral, at most 2.84e-13 relative discrepancy, is existing evidence and
was not rerun for this review. The functional identity above, rather than
a fit to those numbers, is the exact reason to reuse the old result.

## Placements, fixed primary factors, and modular time

The [mixed modular kernel](holographic_mixed_modular_kernel_20261024.md)
and [previous contour review](holographic_mixed_preparation_contour_review_20261024.md)
use the reflected ordering correctly. Generalize the stated Cayley map to
an interval of half-angle alpha by setting r=tan(alpha/2):

```text
zeta = exp(tau_E+i phi),
w = i(zeta-1)/(zeta+1),
eta = (r+w)/(r-w),
q = log eta = u+i theta.
```

The primary ket at zeta=0 maps to w=-i and
eta=(r-i)/(r+i)=exp[-i(pi-alpha)]. Its reflected bra at zeta=infinity
maps to the conjugate point. Both have u=0. Taking angles in (0,2pi),
the bra is at pi-alpha and the ket at pi+alpha, so

```text
a = (pi-alpha)/(2pi),
b = (pi+alpha)/(2pi) = 1-a,
R_bare = sigma^(1-b) O2 sigma^(b-a) O1 sigma^a.
```

Here O1 is the upper bra insertion and O2 the lower ket insertion in the
ordered density kernel. At alpha=pi/4, (a,b)=(3/8,5/8). This agrees with
Sarosi--Ugajin, equations (2.6)--(2.8), in the existing local archive.

The external primary factors can also be checked explicitly, without
inferring them from the proposed final kernel:

```text
dq/dzeta = 4 i r / [(zeta+1)^2 (r^2-w^2)],
|dq/dzeta| at zeta=0 = 2 sin(alpha),
lim_(zeta->infinity) |zeta|^2 |dq/dzeta| = 2 sin(alpha).
```

For a spinless primary of total dimension Delta, plane-to-q transport
therefore supplies (2sin(alpha))^Delta on each state insertion, including
the usual bra-at-infinity factor |zeta|^(2Delta). Meanwhile the thermal
two-point function is

```text
G(du,dtheta) = [2(cosh(du)-cos(dtheta))]^(-Delta),
N = Tr R_bare = G(0,2alpha) = (2sin(alpha))^(-2Delta).
```

Thus the product of the two primary factors is 1/N, and the physical
endpoint is tau=R_bare/N. Equivalently, in an unnormalized four-point
calculation the four fixed external factors cancel against the square of
the two-point normalization. This cancellation does not justify dropping
position-dependent factors inside a finite-T source integral.

Let H generate translations around the unit thermal circle, with the
normalization constant absorbed into H so sigma=exp(-2pi H). The declared
flow is

```text
M(s) = sigma^(i s) M sigma^(-i s),
O(theta) -> O(theta-2pi i s).
```

For the Heisenberg convention exp(i t H) O exp(-i t H), its real flow time
is t=-2pi s. Equivalently the holomorphic eta coordinate scales by
exp(2pi s) and the antiholomorphic one by exp(-2pi s). Conjugating the
holomorphic continued configuration is not the antiholomorphic modular
prescription. The final static scalar correlator is even in s, so changing
the overall flow sign leaves Q unchanged; the 2pi conversion still matters.

The spectrum fixes the coefficient independently of any source formula:

```text
integral_R ds [pi/(2 cosh^2(pi s))] exp(i s v)
    = v/[2 sinh(v/2)],

Q = (1/2) integral_R ds [pi/(2 cosh^2(pi s))] [F(s)-1]
  = integral_R dv [F(v/(2pi))-1]/[8 cosh^2(v/2)].
```

In the last line v=2pi s is an integration variable, not the spectral
variable in the preceding Fourier identity. The leading factor 1/2 is
the Taylor coefficient convention: using twice this kernel computes
D''(0), not Q. The earlier source audit already records the factor-two
inconsistency between the displayed Fisher equation (3.37) of the inspected
1705.01486v3 and its quadratic-entropy equations (3.19)--(3.21). This review
retains the spectral normalization, rather than importing that display.

## Wick contractions and exact reduction

After an overall angular translation, take one pair at theta=+/-alpha
and the other at theta=pi+/-alpha-2pi i s. Gluing the quarter-sandwiched
densities supplies the half-circle separation. The normalized four-point
function of the stipulated identical real generalized-free scalar has
three Wick pairings, each with multiplicity one.

The within-pair pairing is N^2, so its normalized contribution is exactly
one. Since integral_R pi/[2cosh^2(pi s)] ds=1, it cancels the -1/2 in Q.
It would be wrong to remove all disconnected Wick contractions: the two
crossed contractions are the entire G=0 answer.

For the equal-side cross pairing each two-point denominator is
4cosh^2(pi s). For the opposite-side pairing the two denominators are
complex conjugates along the prescribed continuation, with product
4[cosh(2pi s)+cos(2alpha)]^2. Hence their normalized products are

```text
E(s) = sin(alpha)^(4Delta)/cosh(pi s)^(4Delta),
P(s) = [2sin(alpha)^2/(cosh(2pi s)+cos(2alpha))]^(2Delta).
```

The branches are inherited continuously from the positive-gap Euclidean
configuration. For alpha<pi/2 the displayed final bases are positive.
Thus the candidate is precisely Q=(1/2)integral w(s)[E(s)+P(s)]ds.
A charged complex scalar with forbidden contractions would be a different
problem and need not have this multiplicity.

Set A=sin(alpha)^2 and y=tanh(pi s). Then z=A(1-y^2), E=z^(2Delta),
and P=[z/(1-z)]^(2Delta). The measure is w(s)ds=dy/2. Evenness gives
the October 1 compact functional verbatim. In particular its closed form
is already available:

```text
J(k) = sqrt(pi) Gamma(k+1)/[4 Gamma(k+3/2)],
Q = J(2Delta) A^(2Delta)
    * [1 + 2F1(2Delta,2Delta+1;2Delta+3/2;A)].
```

At A=1/2, Delta=3/2, no fit or numerical quadrature is required:

```text
Q_same = (1/16) integral_0^1 (1-y^2)^3 dy = 1/35,
Q_opposite = (1/2) integral_0^1 [(1-y^2)/(1+y^2)]^3 dy.

[(1-y^2)/(1+y^2)]^3
    = -1 + 6/(1+y^2) - 12/(1+y^2)^2 + 8/(1+y^2)^3,

integral_0^1 (1+y^2)^(-1) dy = pi/4,
integral_0^1 (1+y^2)^(-2) dy = 1/4+pi/8,
integral_0^1 (1+y^2)^(-3) dy = 1/4+3pi/32,
Q_opposite = -1+3pi/8.
```

## Independent OPE normalization check from the archived primary source

I read Sarosi and Ugajin, *Modular Hamiltonians of excited states, OPE
blocks and emergent bulk fields*, [1705.01486v3](https://arxiv.org/abs/1705.01486v3),
in its [existing local text](../data/derived/holographic-moving-entropy-v1/1705.01486v3.txt):
equations (2.6)--(2.11), (3.19)--(3.21), (3.36)--(3.37), and (5.1)--(5.4).
The needed primary-source formula is already archived, so no additional
download or web search was needed.

Distinguish the exchanged dimension delta_X from the external Delta.
Equations (5.1)--(5.3) derive the scalar contribution from the local OPE
block, B_X approximately (2alpha)^delta_X X, and its unit-normalized
thermal two-point function. Together with the coefficient kernel (3.19),
they give the positive relative-entropy coefficient

```text
Q_X = (C_OOX^2/2) (2alpha)^(2delta_X)
      * integral_R dv [2cosh(v/2)]^(-2delta_X-2)
      + higher powers of alpha,

integral_R dv [2cosh(v/2)]^(-2delta_X-2)
    = sqrt(pi) Gamma(delta_X+1)
      /[2^(2delta_X+1) Gamma(delta_X+3/2)],

Q_X = C_OOX^2 sqrt(pi) Gamma(delta_X+1)
      /[4 Gamma(delta_X+3/2)] * alpha^(2delta_X) + ... .
```

The sign is positive because their displayed quadratic entropy term is
minus relative entropy after subtracting the first-law term. In the
affine probability mixture each nonidentity OPE amplitude is multiplied
by p, so this quadratic term is p^2 Q_X. Their section 3.7 explicitly
uses that affine mixture; it is not a pure-source tangent substitution.

The generalized-free OPE data are independently fixed by normalization:

```text
X = :O^2:/sqrt(2),
<X(x)X(0)> = |x|^(-4Delta),
delta_X = 2Delta,
C_OOX = sqrt(2).
```

The two contractions in the norm of :O^2: fix sqrt(2); there is no
adjustable coefficient to match to the candidate. Odd O correlators
vanish, and in the strict stipulated G=0 generalized-free limit this is
the leading nonidentity exchange. Substitution yields

```text
Q = sqrt(pi) Gamma(2Delta+1)/[2 Gamma(2Delta+3/2)]
    * alpha^(4Delta) + higher powers,
Q at Delta=3/2 = (16/35)alpha^6 + O(alpha^8).
```

This independently recovers the candidate's coefficient and the older
theta^6/140 result. The gamma-function argument uses the exchanged
dimension 2Delta, not Delta. Omitting the real-field factor C_OOX^2=2,
confusing theta with alpha, or treating Q as the second derivative would
each give a different, incorrect coefficient for this question. At finite
coupling a lower-dimension stress contribution need not vanish; the
claim here is explicitly the G=0 generalized-free coefficient.

## Domain, bounded check, and concrete disposition

The primary's intrapair thermal powers are alpha/pi and the two interpair
powers are 1/2-alpha/pi. They are all positive for 0<alpha<pi/2. At
alpha=pi/4 they are all 1/4. The compact integration has
0<=z<=A<1, so neither crossed denominator vanishes. The centered
quarter-sandwiched norm read from the same correlator is

```text
||sigma^(-1/4) d sigma^(-1/4)||_HS^2
    = A^(2Delta) + [A/(1-A)]^(2Delta).
```

At alpha=pi/4, Delta=3/2 this is 9/8, finite. This is the symmetric L2
condition for the quadratic modular vector, not an L4 remainder estimate.
As usual in the continuum, the trace notation denotes the corresponding
modular-space limit in the specified free theory, with a common faithful
local reference; it is not a density matrix relative to the rank-one
global vacuum.

A direct tail bound is available for this particular primary kernel.
Since cosh^2(pi s)-A >= (1-A)cosh^2(pi s), for Delta>0 and L>=0,

```text
0 <= Q - Q_(|s|<=L)
 <= [2^(4Delta)/(2Delta+1)] A^(2Delta)
    * [1+(1-A)^(-2Delta)] exp[-(4Delta+2)pi L].
```

At the requested parameters this is 18 exp(-8pi L). A new, bounded
in-memory algebra/quadrature check of this single special point used
SymPy exact rational integration and mpmath at 70 decimal digits; no
repository pilot or implementation was executed. The compact integral
agreed with the closed form to the displayed 60 digits. Integrating only
s in [-4,4] gave

```text
0.206668673667601035852062697301242153002509865835357450021734
```

and the analytic omitted-tail upper bound is 3.9375781113838e-43. The
observed difference from the exact expression was 8.7501735804272e-44.
The tail estimate is analytic; these numerical quadratures and decimal
rounding are not certified interval enclosures. The elementary integrals
above establish the exact special-point value without numerical reliance.

At alpha=pi/2, P becomes [(1-y^2)/y^2]^(2Delta). For Delta=3/2 its
integral diverges as y^(-6); approaching from below gives
Q approximately (3pi/32)(pi/2-alpha)^(-5). The apparent symmetry under
alpha -> pi-alpha in the algebraic expression is not a continuation of
the physical ordered kernel. Under compatible interval restriction,
BKM monotonicity also forbids a finite coefficient on any larger interval:
it must dominate those of nested intervals approaching pi/2. This is a
statement about the quadratic metric, not a claim that the finite-p
relative entropy diverges at half the circle.

The [existing free-field proof review](holographic_independent_proof_review_20261001.md)
restricts its explicit cubic probability remainder to
s_plus,s_minus<pi/4; in the static case these angles equal alpha. It
therefore supplies no such remainder certificate at alpha=pi/4, although
the quadratic integral just evaluated is finite. Likewise, convergence
of finite-T states in trace distance does not establish convergence of
this unbounded metric or a uniform probability remainder. Those issues
must stay with the parent's separate weighted wavepacket analysis.

The concrete correction is to the candidate's research status: its
static mapping and OPE coefficient are already covered by October 1,
not outstanding new research gates. The finite-T source weights and
uniform primary limit are distinct work. Neither this review nor the
special-point evaluation changes the frozen result, establishes a
higher-order probability bound, or supplies an interacting coefficient.

Read-only provenance checks matched the existing receipts:

| Existing artifact | SHA256 |
| --- | --- |
| data/derived/holographic-fourpoint-entropy-v1/report.json | 64565f512211274227a3a6d163d849090c9daaf5eb944b41cf5fd2daf127ce16 |
| data/derived/holographic-moving-entropy-v1/1705.01486v3.txt | 1708e500b5aa245885bc3139c28e65b203fb7ab87c183e5e6e69e85a82e4848b |
| data/raw/holographic-moving-entropy-v1/1705.01486v3.pdf | 1f265cad579831da61e5b42958ec68182680ea7c3e6793731ff7b98473f7b866 |
