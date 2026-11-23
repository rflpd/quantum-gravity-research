# Finite-T mixed wavepacket: bounded adversarial model review

2026-10-24. Review of the [wavepacket argument](holographic_mixed_wavepacket_argument_20261024.md)
and [protocol](holographic_mixed_wavepacket_protocol_20261024.md). This is
model review, not external peer review or a novelty assessment. Only this
file was written. No pilot, source quadrature, numerical coefficient,
script replay, or production calculation was run or independently audited.
No applicable AGENTS.md was found in the workspace ancestry or docs.

**Verdict:** the conformal weights, independent endpoint reflection, two
crossed Wick products, branches, uniform bound and primary limit are
consistent for the stipulated real generalized-free scalar at Delta=3/2,
alpha=pi/4 and T>=1. No algebraic correction to the integrand is needed.
The main qualification is the continuum identification: a positive finite
four-point number alone does not establish a modular L2 vector for the
physical reduced state. The argument is valid using the stated standard
thermal GFF representation, with the half-circle reconstruction and
functional identification made explicit below. Its alternative wording
about passing from a faithful regulator should not be read as a license
to use arbitrary unrelated cutoff density matrices.

A direct bound below establishes domination of the explicit scalar kernel
without using that operator identification. This cleanly separates two
claims: convergence of the written integral, and its identification with
the physical BKM coefficient. Neither claim supplies an L4 bound, a
uniform nonlinear entropy remainder, or an order-G result.

## Weights and independent endpoints

Put f(zeta)=1-2cos(alpha)zeta+zeta^2 and use q=log eta. Directly,

```text
dq/dzeta = 2 i sin(alpha)/f(zeta),
dq/d(log zeta) = 2 i sin(alpha) zeta/f(zeta).
```

The scalar factor J^Delta in the argument follows, including the cylinder
factor |zeta|^Delta. Dividing the original source weight by
b0=exp(-Delta T)I(Delta) gives precisely its dnu_T. The integral still uses
the original t,phi coordinates, so no additional change-of-integration-
measure Jacobian belongs in that formula. Such a Jacobian would be needed
if the integration variables themselves were replaced by u,theta.

Physical reflection is zeta -> 1/conjugate(zeta), not merely
zeta -> conjugate(zeta). Under the stated maps it sends w and eta to their
conjugates, preserves u, and exchanges theta with 2pi-theta. Moreover,

```text
|f(1/conjugate(zeta))| = |f(zeta)|/|zeta|^2,
J(1/conjugate(zeta)) = J(zeta).
```

Thus the reflected bra has the same real source measure as the ket. It
has an independent source label: reflection fixes the distribution and
its adjoint, not a delta function identifying two integration points.
The preparation is |B_T 0><B_T 0|, not an incoherent integral of
point-insertion projectors. Restricting the bilocal kernel to individually
matched reflected points would change both Zbar and the state.

The norm integral correctly uses theta_i+theta_j. Its equality to the
mode sum and Zbar>=1 are analytic consequences of the normalized ground
amplitude b0 and the orthogonal one-particle expansion in the
[preparation argument](holographic_mixed_preparation_argument_20261024.md).
This lower bound is not inferred from approximate numerical quadrature.

## Four-leg factorization and branches

Label the legs of the first copy U_i,L_j and those of the second
U_k,L_l. All four measures are independent. The three real-GFF Wick
pairings are exactly

```text
(U_i,L_j)(U_k,L_l) -> Zbar^2,
(U_i,U_k)(L_j,L_l) -> P_same(s) conjugate(P_same(s)),
(U_i,L_l)(L_j,U_k) -> P_opposite(s) conjugate(P_opposite(s)).
```

The conjugate factors follow from the reflected locations and the same
real measures on the upper and lower legs. Independence permits each
four-leg integral to split into a product of two two-leg integrals. No
constraint j=i or l=k is used. This factorization would require revision
for a non-factorizing source density, a different charge selection rule,
or an interacting connected four-point function.

For P_same, exchanging its two integration labels changes v=theta_i-theta_j
to -v and leaves cosh(u_i-u_j) unchanged. This conjugates the kernel, so
P_same is real. It need not be declared pointwise real before integration.
The opposite sum does not change sign under this exchange; P_opposite
is generally complex. Both P(-s)=conjugate(P(s)) relations hold. All
three Wick pairings have multiplicity one; the displayed modulus squares
have no missing or additional factor two.

The factor 1/2 in Q is the coefficient convention, Q=D''(0)/2 at a faithful
regulator. With y=tanh(pi s), w(s)ds=dy/2; evenness then gives exactly
Q=(1/2)integral_0^1 (...)dy. Only Zbar^2 cancels the normalization
subtraction. The crossed pairings are not a connected four-field cumulant.

For T>=1 the support bound gives pi/2+delta0<=theta<pi. Hence

```text
|theta_i-theta_j| < pi/2-delta0,
pi+2delta0 <= theta_i+theta_j < 2pi.
```

The same-side compact denominator has positive real part. For the
opposite-side denominator its imaginary part is -2y sin(theta_i+theta_j),
strictly positive for y>0. At y=0 its real part is positive. Thus neither
branch crosses the negative real axis or zero, and the principal power
is the correct continuation from s=0. Negative s follows by conjugation.
The sign of this imaginary part is tied to the declared modular-flow
convention; reversing that convention conjugates the answer without
changing Q. Treating analytically continued antiholomorphic coordinates
as ordinary conjugates of the flowed holomorphic coordinates would not
be a valid derivation of this result.

There is no endpoint singularity at y=1: the bracket tends to 2exp(-iv),
which is nonzero, while the explicit numerator tends to zero. This
observation does not certify a finite-order Gauss quadrature error.

## A uniform bound that does not presume the modular vector

The stated bound integral dnu_T<=M0 is correct because
f(zeta)=(1-exp(i alpha)zeta)(1-exp(-i alpha)zeta), |zeta|<=exp(-1),
and the remaining time/angle measure is normalized and positive.

In fact the proposed propagator bounds hold at every real s, not just
at s=0. Set c=cosh(du)>=1, h=cosh(2pi s)>=1 and a=cos(v). Then

```text
|c+cos(v+2pi i s)|^2
 = c^2+h^2+2 a c h+a^2-1
 = (c-h)^2+2(1+a)c h+a^2-1
 >= (1+a)^2.
```

Consequently the modulus of the complete two-point denominator is at
least 2(1+cos v)=4cos^2(v/2). On the same-side support it is at least 2;
on the opposite-side support it is at least 4sin^2(delta0). Since Delta
is real, the modulus of the selected complex power is the corresponding
power of the modulus. Triangle inequalities give, uniformly in s and T,

```text
|P_same(s)| <= M0^2 2^(-Delta),
|P_opposite(s)| <= M0^2 [4sin^2(delta0)]^(-Delta),

0 <= (|P_same|^2+|P_opposite|^2)/Zbar^2 <= B0.
```

This proves the argument's B0 and its real-s tail bound directly. The
Hilbert-space Cauchy--Schwarz route also works once the physical vector
has been identified; it is not needed to establish this scalar domination.
No numerical value of B0 or tail threshold was recomputed for this review.

For completeness, the union of source images for T>=1 lies in the image
of the closed disk |zeta|<=exp(-1), which is compact and avoids the real
eta axis and map poles. Thus u is uniformly bounded and there is also
some epsilon0>0 with theta<=pi-epsilon0. This upper angular margin,
although not needed in the displayed crossed-propagator bound, controls
the unflowed norm denominator and the intrapair separation in the next
construction. It must not be replaced by the lower angular bound alone.

## What establishes the actual modular L2 vector

The notation C_T(0) is the norm of an unnormalized, quarter-sandwiched
density vector; it is not the norm of the original one-particle ket.
Writing rho for the interval reference and R_T for the unnormalized
reduced preparation after division by |b0|^2, the matrix mnemonic is

```text
X_T = rho^(-1/4) R_T rho^(-1/4),
Y_T = X_T/Zbar-rho^(1/2),
||X_T||_2^2 = C_T(0),
||Y_T||_2^2 = C_T(0)/Zbar^2-1 <= B0.
```

In a continuum algebra these must be standard-form/reference-relative
L2 vectors, not literal inverses of a trace-class vacuum density matrix.
The existing [common-algebra argument](holographic_continuum_domain_argument_20260930.md)
and [Hessian identification](holographic_hessian_argument_20261001.md)
specify the relevant bosonic KMS framework. Its identification with the
physical free field is an input, with the limitations recorded in the
[prior proof review](holographic_independent_proof_review_20261001.md).
The present wavepacket does not prove a new local-net equivalence.

Here is a concrete way to supply the shortened domain step in the new
argument. For independent upper angle theta_i and lower reflection angle
theta_j, set a=theta_i/(2pi), b=1-theta_j/(2pi). The elementary block is

```text
R_ab = rho^(1-b) O2 rho^(b-a) O1 rho^a,
X_ab = rho^(-1/4) R_ab rho^(-1/4)
     = rho^(.75-b) O2 rho^(b-a) O1 rho^(a-.25).
```

The source support gives a>.25 and b<.75 independently, while
a<.5<b. All three powers .75-b, b-a, a-.25 are therefore strictly
positive and sum to .5. With the uniform angular margins above, their
lower bounds are delta0/(2pi), epsilon0/pi, delta0/(2pi), respectively.
No pointwise condition b=1-a is imposed. Sewing two such blocks and
taking the trace leaves the four powers

```text
b-a,   a+.5-b',   b'-a',   a'+.5-b,
```

all strictly positive, with uniform margins and sum one. Thus the sewn
GFF four-point norm is a separated Euclidean correlator for every choice
of the four independent endpoints. In angular units the three evolution
gaps within a single half-circle block are

```text
theta_j-pi/2,   2pi-theta_i-theta_j,   theta_i-pi/2,
```

whose sum is pi. Equivalently, the two insertions lie in one thermal
half-circle at times

```text
t1 = theta_i-pi/2          in (0,pi/2),
t2 = 3pi/2-theta_j        in (pi/2,pi),
```

with uniform margins from its boundaries and between the insertion
supports. This statement uses independent i,j, not a matched pair.

In the standard reflection-positive thermal GFF construction, such
half-circle Euclidean products are vectors. Their inner products are
the reflected four-point kernels. Those kernels are smooth on this
compact separated support and are positive definite as kernels on
arbitrary linear combinations, a stronger property than one positive
diagonal value. Smear or approximate the source functions within these
margins. Convergence of the mixed four-point inner products then gives

```text
||X_n-X_m||_2^2
 = C_nn(0)+C_mm(0)-2 Re C_nm(0) -> 0.
```

Completeness constructs X_T in the same GFF Hilbert space. This is the
missing justification if the sentence about a finite separated correlator
is read as a proof rather than as an invocation of that reconstruction.
Uniform bounds on C_nn alone would give no such Cauchy conclusion.

If this construction is implemented through regulators, the required
convergence assumption is explicit: use approximations within this one
thermal GFF standard representation whose mixed two-point kernels
converge uniformly on the compact separated Euclidean configurations
above, preserving the angular margins and reflection. Wick's theorem
then gives convergence of the mixed four-point kernels, including C_nm,
not just the diagonal C_nn. The same approximations must converge for
the physical prepared one-particle vectors. These are sufficient
conditions for the L2 and L1 identifications here; unrelated faithful
finite-matrix regulators need not satisfy them. If the standard GFF
Euclidean reconstruction is invoked directly, its analytic smeared-field
completion supplies this common-space construction instead. No numerical
pilot tests this reconstruction or proves these regulator assumptions.

One must also identify the vector with the physical normal functional.
For common analytic/field approximations the quarter-sandwich identity
holds on the analytic core. In Haagerup notation, with reference density
h, its embedding is R_n=h^(1/4)X_n h^(1/4), and Holder gives

```text
||h^(1/4)(X_n-X_m)h^(1/4)||_1 <= ||X_n-X_m||_2.
```

Meanwhile the same smoothed source preparations converge to B_T|0>/b0
in the physical one-particle Hilbert space, hence their reduced rank-one
normal functionals converge in norm. Uniqueness of the L1 limit identifies
the embedded X_T with R_T. This prevents an abstract finite Wick norm
from being assigned to an unrelated tangent. It also avoids needing an
uncut excitation operator with unjustified affiliation or inverse powers.

With this standard GFF reconstruction understood, the L2 claim is
legitimate. An arbitrary faithful matrix regulator, without common
representation, mixed-inner-product convergence and the physical L1
identification, is not an equivalent proof. The
[closed-product precedent](holographic_modular_product_argument_20261001.md)
illustrates why such identifications matter; its stronger L4 construction
need not be imported or asserted for this wavepacket.

## Limit and interpretation of the quadratic coefficient

At fixed s the source coordinates and normalized weights converge
uniformly to the primary values. The norm kernel is uniformly separated,
so Zbar->1; each crossed kernel is continuous on the relevant compact
support. The all-s estimate above provides the integrable majorant
B0 pi/[2cosh^2(pi s)]. Dominated convergence therefore proves convergence
of the explicit integral. After the physical L2 identification, this is
indeed Q_T->Q_primary for the same local algebra and state family.

The same mixed-inner-product construction can be used with two different
source T values, or one wavepacket and the limiting primary. Their
uniform support margins persist. The mixed norms converge to the primary
norm, so normalized centered vectors also converge in L2. The bounded
modular kernel k(v)=v/[2sinh(v/2)] then gives the same coefficient limit.
This is an alternative identification check, not a pilot computation.

For precision, a finite modular L2 form by itself should not be justified
by interchanging a derivative with an arbitrary regulator limit. The
actual one-sided expansion D(rho+p d||rho)=p^2Q+o(p^2) can use the common
finite-algebra restrictions already constructed in the local precedent.
At each restriction, rho_t>=(1-t)rho and inverse-BKM order monotonicity
give g_(rho_t)(d,d)<=g_rho(d,d)/(1-t). Integrating the finite-matrix Hessian
along the affine path yields

```text
D_n(p) <= 2 Q_n [p+(1-p)log(1-p)],    0<=p<1.
```

Here Q_n increases to the physical L2 modular form Q by the existing
Hessian identification, and entropy of restrictions increases to D.
Thus the same upper bound holds with Q. Conversely D>=D_n for every n
gives liminf_(p->0+) D(p)/p^2>=sup_n Q_n=Q. The upper bound has limit Q
after division by p^2. This supplies the stated little-o expansion under
those common-algebra assumptions, without an L4 hypothesis or a new
two-sided cubic error estimate. The inverse-BKM order property is already
used in the local [entropy-bounds protocol](entropy_remainder_bounds_protocol_20260930.md).

The primary value and OPE coefficient overlap the October 1 work exactly,
as recorded in the [primary review](holographic_mixed_primary_review_20261024.md).
There is no new static result here. The finite-T weights and controlled
quadratic limit are the distinct content. At alpha=pi/4 the old strict
L4 remainder strip does not cover the primary endpoint. Nothing above
extends that certificate, gives a quantitative T convergence rate, or
justifies exchanging this limit with an interacting expansion.

## Protocol disposition and provenance

The 18-row plan separates source and modular refinements at T=1 and
preserves failure information. The same-grid mode-norm comparison is a
useful normalization check; sharing the time quadrature means it is not
an independent certification of the continuous time integral. The
convergence criteria and the analytic tail bound serve different purposes
and must remain distinguished, as the protocol already specifies.

The protocol version last inspected includes scalar-loop contraction
replay at both s=0 and s=+.7. The latter exercises complex arithmetic;
neither numerical conjugacy nor a successful negative control alone
establishes the continuum branch or domain. For a scalar negative-control
comparison, the symmetric real-s integral of the wrong P_opposite^2 is
equivalently the positive-half integral of Re(P_opposite^2). It should not
be silently converted back to a modulus square. No claim is made here
about passing any numerical gate or about the parent's script/results.

The argument's continuum qualification should be read with the explicit
GFF reconstruction above, and its uniform-limit proof can use the direct
bound without a circular appeal to the vector. These are precise
supplements to the frozen reasoning, not changes to its source, target,
or integrand. No full order-G or L4/full-entropy claim is supported by
this bounded review.

| Reviewed input | SHA256 |
| --- | --- |
| docs/holographic_mixed_wavepacket_argument_20261024.md | a4ae3e135ca3490062be976ddc0390512671277b40bd7974ae8981adb0d1aaf3 |
| docs/holographic_mixed_wavepacket_protocol_20261024.md | 0a2b08d99f41e3855b53f8a3ef9d7129a056bb570f88c1e7b5750b08498a7bc9 |

## Post-pilot addendum: signed flow and final scope

The [results draft](holographic_mixed_wavepacket_results_20261024.md) and
[order-G accounting note](holographic_mixed_wavepacket_orderG_20261024.md)
were subsequently inspected. This addendum fixes the leg-level sign
convention explicitly; it changes no frozen integrand or numerical output.

Keep rho=exp(-2pi H), O(theta)=exp(theta H)O exp(-theta H), and
rho^(is)O(theta)rho^(-is)=O(theta-2pi i s). Let sigma_s=2pi s. Label the
original upper/lower endpoints U_i=theta_i and L_j=-theta_j modulo 2pi.
Choose the first copy as the flowed copy, shifted by half a circle as in
the ordered modular trace:

```text
U_i^f = pi+theta_i-i sigma_s,
L_j^f = pi-theta_j-i sigma_s,
U_k   = theta_k,
L_l   = -theta_l.

G_+(du,v;s) = [2(cosh(du)+cos(v+i sigma_s))]^(-Delta),
G_-(du,v;s) = [2(cosh(du)+cos(v-i sigma_s))]^(-Delta).
```

The propagator of the appropriate angular difference then gives:

| Contraction | v | Kernel |
| --- | --- | --- |
| U_i^f with U_k | theta_i-theta_k | G_- |
| L_j^f with L_l | theta_j-theta_l | G_+ |
| U_i^f with L_l | theta_i+theta_l | G_- |
| L_j^f with U_k | theta_j+theta_k | G_+ |

The spatial differences follow the same leg labels; cosh makes their
orientation immaterial. The analytic branches start at the same positive
Euclidean values. Consequently G_+=conjugate(G_-)=G_- at -s. The printed
P_same and P_opposite use G_+, so they can consistently be assigned to
the lower-flowed contractions in this table. Their required partners use
G_-. No reversal of the declared rho^(is) flow is necessary with that
assignment. If P is instead defined to denote the upper-flowed
contraction, its printed formula must be read at -s, or conjugated.

Thus there is a representative-label ambiguity, not a sign error in Q_T.
P_same is unchanged after integration because it is real; P_opposite is
conjugated. The products |P_same|^2 and |P_opposite|^2, the full even
coefficient, the primary limit and all domination bounds are unchanged.
The earlier primary review's theta-2pi i s transport remains the adopted
operator convention.

For a future connected exchange or causal-contour calculation, retain the
four labelled positions above, specify which copy flows, and continue
from their ordered Euclidean configuration. The two representatives
approach complex singularities from opposite directions. A change
s -> -s must carry the contour orientation, boundary values and any
retarded/advanced or discontinuity assignments with it. Invariance of
the final free modulus squares does not identify those individual causal
pieces or authorize dropping their labels.

The principal continuum conclusion is unchanged. In the stipulated
standard thermal GFF representation the uniformly separated half-circle
products, their positive-definite mixed kernels and the physical L1
identification construct the required modular L2 vector. The direct
all-real-s propagator inequality above independently proves the uniform
majorant and dominated convergence of the integral. A finite positive
C_T(0) value or a sequence of unrelated faithful matrices would not
establish that physical identification. No additional L2 divergence or
failure of the stated domination was found within these assumptions.

The results report 18 cases passing all 11 gates with 32 workers in
76.21 seconds. Read-only inspection of the saved replay records pass=true
and a maximum scalar-contraction discrepancy of
2.2156008687132588e-15, consistent with the reported 2.216e-15. This is
implementation evidence, not a proof of modular domains, a certified
quadrature enclosure, or a new independent replay by this reviewer.
No numerical calculations or pilot reruns were performed for this addendum.

The order-G note correctly keeps normalization differentiation and the
fixed-dimension versus fixed-bare-mass conversion explicit. Its free Wick
factorization is not assigned to a connected interacting exchange. This
is consistent accounting, not a validation or evaluation of C1, Z1,
Delta1, any causal bulk diagram, or a surface contribution.

Final scope: a finite, physically identified G=0 BKM coefficient and its
primary limit under the stated common GFF reconstruction; the primary
formula itself is old work. The review supplies no L4 certificate,
controlled full finite-p entropy, uniform interacting limit, or completed
order-G reconstruction. The results draft's pending-review statement can
be resolved by citing this review and retaining these qualifications.

Additional read receipts:

| Artifact | SHA256 |
| --- | --- |
| docs/holographic_mixed_wavepacket_results_20261024.md | 20c1b6efaae401df2778f5f6ee873c840138cf5bb3d3d9f481f7d904e8e7edd6 |
| docs/holographic_mixed_wavepacket_orderG_20261024.md | f1c5e2578c7433260c82b28db604988092240272de96ffabb49a752cd0304569 |
| data/derived/holographic-mixed-wavepacket-v1/report.json | ebc323539b6f1a0fa125e5a3bbb49d5f9b1ba836430296c0763be35cfaca50b5 |
| data/derived/holographic-mixed-wavepacket-v1/replay.json | 9c4a9b57374e58ec0d8bba85d091b3cc68f325877f65398242d870137871efea |

Convention clarification following the parent's objective audit: the
explicit correction now opening the order-G note supersedes the frozen
wavepacket argument's statement that the objective requires fixed bare
mass universally. The October 1 static-frequency benchmark uses fixed
bare mass; the October 1 four-point and October 4 conditional primary-source
branches use fixed physical dimension. Retain each branch's stated
prescription and document conversions when comparing branches. A
fixed-physical-dimension calculation is not blocked merely because another
benchmark used fixed bare mass. This changes no G=0 result or continuum
domain conclusion and requires no rerun. The corrected order-G note was
read at SHA256
`00b59f6d52ec02ff054763cbc2b760db271019a5081880e2c1feb1ba3074ba1c`;
its earlier receipt above identifies the previously inspected version.
