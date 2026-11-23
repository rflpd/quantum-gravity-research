# A convergent modular regulator for the assembled scalar response

2026-10-25, interval7. Parent construction for independent challenge.
This is a proof sequence in the existing free scalar vacuum standard
representation, preserving the original prepared tangent. It is not
a new heat/cap source, a finite-dimensional thermal state, a proof
about the old numerical cutoff, or a gravitational regulator scheme.

## 1. Preserve the modular geometry in the proof sequence

Use the notation of the
[combined-source domain review](holographic_bulk_combined_source_domain_review_20261025.md):
L=-log Delta, modular conjugation J, original centered two-particle
ket tangent xi_J in D(L), and

```text
m(lambda)=lambda/(1-exp(-lambda)), m(0)=1,
b=(1+J)m(L)^(1/2) xi_J,
B_J=||b||^2 <=4(U0^2+U0 U1),
||xi_J||<=U0, ||L xi_J||<=U1.
```

The review derives U0,U1 from the actual normal/radial/heat/cap row
and its geometric derivative. They are finite analytic bounds, not
fitted constants or new scalar boundary-mode norms.

For n>0 choose the bounded self-adjoint spectral mollifier

```text
R_n=exp(-L^2/n^2),
k_n(u)=n exp(-n^2 u^2/4)/(2sqrt(pi)),
R_n=integral_R du k_n(u) exp(iu L).                      (S1)
```

Here u parametrizes the full modular generator, so the right algebra
flow is sigma_u(O)=exp(iu K_R)O exp(-iu K_R). The unit-rapidity source
flow used elsewhere has a factor2pi difference; this is a convention
for the regulator variable, not a replacement of an endpoint angle.

R_n commutes with L and m(L), is a contraction, and converges strongly
to the identity. Since J L J=-L and R_n is real and even, it also
commutes with J. For a bounded analytic right observable,

```text
O_n=integral du k_n(u) sigma_u(O),
v_n=O_n Omega=R_n v,       v=O Omega,
xi_n=R_n xi_J.                                          (S2)
```

This smearing stays in the same right algebra, and real self-adjoint
O gives self-adjoint O_n. For a spacetime-smeared Wick stress the
statements needed here are statements about its vacuum vectors and
the corresponding weak forms. No bounded operator norm or unrestricted
sharp-time stress operator is asserted. Work first with compact
spacetime tensor tests inside the right wedge, for which v and its
finite geometric modular derivatives are defined in the free theory.

The background generator and its geometric action are not projected.
Their commutator commutes with (S2) on the common domain. Thus this
particular proof sequence has no artificial Delta_geom for the
consistently smeared tensor test. It is not the finite angular/spectral
matrix sequence previously left unproved in C17.

## 2. Convergence of the scalar tangent form

Using the same mollifier for the source vector,

```text
b_n=(1+J)m(L)^(1/2) xi_n=R_n b,
B_n=||b_n||^2 increases to B_J.                          (S3)
```

Strong convergence and commutation give this without a thermal trace.
There is also a quantitative bound requiring only xi_J in D(L),
not a new exponential boost-frequency hypothesis. The inequalities
m(lambda)<=1+lambda_+ and 1-exp(-2x^2)<=sqrt(2)|x| imply

```text
|||L|^(1/2)b||^2
 <=4 integral |lambda|m(lambda) dmu_xi(lambda)
 <=4[||xi_J|| ||L xi_J||+||L xi_J||^2],
0<=B_J-B_n
 <=(4sqrt(2)/n)[||xi_J|| ||L xi_J||+||L xi_J||^2]
 <=(4sqrt(2)/n)(U0 U1+U1^2).                            (S4)
```

This bounds the assembled scalar tangent form. It is not an evaluated
entropy number, proof of every finite-lambda source family, or estimate
of the gravitational correction. The source vector is centered, so
there is no added vacuum term at L=0.

## 3. A quantitative weak-charge limit

For a self-adjoint spacetime stress test O=T(g), the continuum prepared
charge is

```text
C_J(g)=delta omega_J(i[K_R,O])
      =-2 Re <xi_J, i L v>,
C_n(g)=-2 Re <xi_n, i L v_n>.                           (S5)
```

This is the continuum state-tangent identity. It does not claim that
xi_n is itself the original local Euclidean insertion at finite n.
It is an auxiliary approximation to that fixed vector and returns to
it in norm and the required modular form. Both endpoints and original
source weights were assembled BEFORE applying R_n.

For v in D(L), strong convergence already gives C_n(g)->C_J(g). For
the smooth compact spacetime tests used here v is in D(L^2), so
1-exp(-x^2)<=|x| gives the explicit error

```text
|C_n(g)-C_J(g)|
 <=2||(R_n-I)xi_J|| ||L v||
           +2||xi_J|| ||(R_n-I)L v||
 <=(2/n)[||L xi_J|| ||L v||+||xi_J|| ||L^2 v||].          (S6)
```

The limit equals the weak pairing with Lie_xi tau_J from M2/C16,
using the original action sign and minimal scalar stress. No standalone
imaginary-shifted Wick factors have been assigned distributions and no
1/omega fold tail has been replaced by exponential decay.

## 4. The allowed order of restrictions

Use first a compact spacetime test g_epsilon approximating an initial
test. At fixed epsilon, take n to infinity using S6. Then restrict the
resulting prepared matrix element to the initial slice using its actual
cap gap and B1--B8. The scalar charge's RT trace can subsequently be
taken with B9's endpoint bounds. This provides an iterated-limit route
for the assembled scalar functional.

It is NOT an interchange of the n and epsilon limits. The stress
vacuum-vector norms in S6 need not remain bounded when a time test
collapses to a slice. The source regulator alone does not make a sharp-
time stress operator a finite-variance observable. Nor does an interior
weak limit control arbitrary boundary layers in an unrelated cutoff.

The resulting candidate has rho_mod=0 for the FULL reflected real
source, and the explicit finite L2 momentum charge of M6/B8. An
individual endpoint/fold term or unmatched ket/bra pair retains its
own terms. The original selected E/L graph is not the full C_J(g).

## 5. Scope of this construction

S1--S6 give one explicit convergent scalar proof representation with
the geometric generator unchanged. They therefore remove the need to
ASSUME C17 for this particular assembled scalar sequence. They do not
retroactively verify old finite transfer matrices or supply a physical
metric/ghost/edge regulator that satisfies the gravitational Ward and
jump identities. Those still have to be coupled to the same contour
without changing the source or double counting its preparation.

The full original selected residual retains the metric whole-slice
defect, source/complementary and RT terms, and the stress-volume and
matter ledger. No numerical campaign, additional source heat scale,
unfitted entropy comparison or new physics is claimed by this proof.
