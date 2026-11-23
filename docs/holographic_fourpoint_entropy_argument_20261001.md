# From the mixture Hessian to a bulk correlator

Date: 2026-10-01. Previous batch: genuine progress on connected binding,
not completion of the interacting entropy. This batch turns the static
entropy task into an explicit integral whose missing input is identifiable.
It uses known modular-response methods, not a new theory or claimed novel
formula. The [source audit](holographic_replica_interaction_source_audit_20261001.md)
independently challenges the mapping, scope and source normalization.

## State, quantity and convention

At each fixed theory let sigma be the interval vacuum and tau the reduced
normalized global scalar primary state. Set delta=tau-sigma and form the
affine mixture rho=sigma+epsilon delta. For interval width theta=2a on
the unit cylinder, define

```text
D(rho||sigma) = epsilon^2 Q(a) + o(epsilon^2),
D''(0) = 2Q(a).
```

Keep physical primary dimension D=1.5 and two-point normalization fixed
when expanding in G, as explicitly chosen in the preceding batch. This
is not the older fixed-bare-mass semiclassical branch. Work with a common
regulator within each theory, not a presumed common Hilbert space across
theories. The static primary remains a diagnostic for the original quench.

## Kernel without a replica interpolation guess

At a faithful finite regulator put
w=sigma^(-1/4) delta sigma^(-1/4),
Delta_mod=L_sigma R_sigma^(-1). The prior Hessian spectral identity gives

```text
Q = (1/2) <w,k(log Delta_mod) w>,
k(v) = v/[2 sinh(v/2)], k(0)=1,
k(v) = integral_R du (pi/2) sech^2(pi u) exp(iuv).
```

This follows directly in the eigenbasis of sigma from
Q=(1/2) sum_ij |delta_ij|^2 (log p_i-log p_j)/(p_i-p_j), with diagonal
quotient 1/p_i. Consequently

```text
Q = (pi/4) integral_R du sech^2(pi u) C(u),
C(u) = <w,Delta_mod^(iu) w>.
```

A noncommuting three-level test checks this against the existing Hessian
implementation. Doubling the integral fails the independently fixed
coefficient convention. This finite-matrix test does not prove continuum
interacting domains; the free continuum result has its separate proof.

The known Rindler representation of the primary density matrix has one
ket/bra bilocal pair. Gluing the two copies in C(u) separates their centers
by half a modular circle. Both normalized single-pair expectations equal
one; subtracting the vacuum in both tangents therefore leaves F-1.
Define the full, normalized four-point function in the 12-34 frame by

```text
<O1 O2 O3 O4> = <O1 O2><O3 O4> F(z,zbar).
```

With R=exp(2pi u), one holomorphic representative is
w1=exp(ia), w2=exp(-ia), w3=-R exp(ia), w4=-R exp(-ia).
The modular continuation gives inverse R for the antiholomorphic
coordinates, not ordinary conjugation of the holomorphic configuration.
Nevertheless its two cross-ratios coincide:

```text
z=zbar=sin^2(a) sech^2(pi u).
```

The prescribed contour and a<pi/2 avoid the bilocal collision. Applying
x=tanh(pi u) and reflection symmetry gives the working interface

```text
Q(a) = (1/2) integral_0^1 dx [F(z,z)-1],
z=sin^2(a)(1-x^2).                                      (1)
```

Setting zbar=z does NOT select spin zero: all exchanged spins and
descendants remain. Nor is F-1 the same as subtracting every disconnected
pairing. At leading order those crossed free pairings supply Q itself.
Forgetting the identity subtraction adds a spurious constant 1/2 to Q;
the test suite deliberately checks this failure.

## Existing primary precedent

[Sarosi and Ugajin, 1705.01486v3](https://arxiv.org/abs/1705.01486v3)
was already an archived seed, not a newly discovered research direction.
Its Rindler density representation and quadratic OPE-block expansion
support (1); its discussion explicitly includes affine mixtures.
The audit finds its displayed (3.37) uses the coefficient kernel while
labeling a second derivative. We retain Q versus 2Q as fixed above,
consistent with its earlier quadratic-entropy expression, rather than
copying that final prefactor. This is a normalization issue in an inspected
display, not an assertion about all versions or an exhaustive erratum search.

## Independent free-field check and exact reduction

For a generalized free scalar with dimension D>1,

```text
F0(z,z)-1 = z^(2D) + [z/(1-z)]^(2D),
J(p) = (1/2) integral_0^1 (1-x^2)^p dx
     = sqrt(pi) Gamma(p+1)/[4 Gamma(p+3/2)],
A=sin^2(a),
Q0 = J(2D) A^(2D)
     * [1 + hypergeometric_2F1(2D,2D+1;2D+3/2;A)].        (2)
```

We implemented the compact integral independently of the older bulk
frequency/momentum contraction. All 12 comparisons (D=1.2,1.5,2.5 and
a=0.05,0.15,0.3,0.45) agree within 2.84e-13 relative difference using the
older refined grid. The direct modular integral, beta/log-beta moments
and closed hypergeometric expression also agree. At D=1.5 this gives
Q0=theta^6/140+theta^8/1680+... with the existing normalization.
This is a useful dimensional reduction, not independent evidence for a
new entropy law. Numerical quadrature errors are not certified enclosures.

The interface permits 0<=a<pi/2 for the quadratic coefficient. At a=pi/2,
z reaches one and the free crossed term behaves as x^(-6): this is a real
divergence, not a removable coordinate artifact. The previous free L4
remainder certificate has a narrower domain and is not extended here.

## What the order-G calculation actually requires

At fixed physical D and two-point normalization, formally expand

```text
F = F0 + G F1 + ...,
Q1(a) = (1/2) integral_0^1 F1(A(1-x^2),A(1-x^2)) dx.       (3)
```

The two-point-renormalized disconnected terms have no order-G change.
With a bare-mass family instead, an additional D1 partial_D Q0 term
would appear. A coefficientwise perturbative use of (3) does not prove
uniform differentiability of a family of full interacting CFTs.

For the specified Einstein plus real scalar EFT, F1 requires all tree
graviton-exchange pairings and their regular/local and boundary pieces,
with the stated zero independent finite scalar quartic. Two-point
self-energy and external normalization are fixed by the chosen conditions;
they are not discarded while allowing the physical dimension to drift.
The current radial binding and number-channel Mellin result do not supply
this full function. At a minimum the future implementation must check

```text
F1(z,z) = [z/(1-z)]^(2D) F1(1-z,1-z)
```

on the Euclidean line, external-leg normalization, the stress Ward
coefficient, the scalar logarithm, the annihilation pairing, the regular
exchange term and integrability near z=0. Crossing alone is not a unique
solution: it does not fix allowed contact interactions. Endpoint control
and agreement with a direct exchange construction are still necessary.

This route computes the COMBINED boundary Hessian from a bulk correlator
using the holographic dictionary. If the complete renormalized F1 is
obtained, adding separate metric/area/QES terms to (3) would double count
that observable. This does not establish that an isolated fixed-wedge
matter entropy or one exchange channel already contains those effects.
A term-by-term generalized-entropy reconstruction remains an independent
check, not an extra term to append to the complete correlator answer.

## Evaluated stress sector and conditional logarithm

The known Ward-normalized stress contribution at order G is

```text
F1_stress(z,z) = (8h^2/3) z^2 hypergeometric_2F1(2,2;4;z),
h=D/2, c=3/(2G).
```

Both chiralities are included. Integrating this term, not fitting a
coefficient, gives at h=3/4

```text
Q1_stress = theta^4/40 + theta^6/840 + O(theta^8).
```

The first term matches our existing stress check; the second is the
protected stress contribution only, not the unknown total theta^6
constant. The stress block alone fails the full crossing equation above;
a negative control confirms that it cannot be promoted to the full F1.

For an isolated term b z^p log(z), (3) yields

```text
b J(p) A^p [log(A)+digamma(p+1)-digamma(p+3/2)].
```

Inserting the earlier candidate scalar dimension shift K=-9/2 and leading
OPE coefficient squared 2 gives b=2K=-9, p=3, and reproduces the
conditional entropy logarithm +9/140. This is an algebraic consistency
check with an imported binding input, NOT an independent computation of
the interacting bulk logarithm. The report explicitly records it as such.

## Feasibility decision

GO for a bounded static calculation of the full renormalized tree F1
followed by (3). The primary-mixture mapping is now specified and checked;
it is not necessary to invent an interacting reduced density matrix or
borrow a pure-source tangent. This replaces a diffuse list of missing
inputs with a concrete correlator computation for this route.

NO-GO for claiming that F1, complete Q1, an interacting epsilon remainder,
a uniform finite-G bound, or a termwise bulk generalized entropy has been
computed. All remain unfinished. Keep the time-dependent order-G extension
gated until the static calculation and its limits are controlled. The
overall goal, original quench state, and current-prior-art novelty audit
remain unchanged and incomplete.
