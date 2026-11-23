# Finite scalar contact diagnostic

Date: 2026-10-01. This diagnostic asks which physical change could move
the lowest connected scalar coefficient between the minimal EFT and
formal VMFT values. It does not change the zero-quartic baseline. Matching
one number by solving for a coupling is not an unfitted prediction and
does not identify a complete CFT or the full VMFT function.

## Fixed convention and local interaction

Use the same real canonically normalized scalar in AdS3 of radius one,
physical dimension D>1, unit boundary two-point function, and standard
reflecting boundary condition. Add to the potential

```text
delta V = G lambda phi^4/4!.
E2-2E1+E0 = G (K_minimal + delta K) + O(G^2).
```

The positive sign in the potential gives a positive contact energy shift
for positive lambda. In the Euclidean correlation function the connected
vertex has the negative sign from exp(-I). Any one-body counterterm is
fixed by the external physical-dimension prescription; its contribution
cancels from this connected energy difference.

## Independent radial matrix element

The normalized lowest mode is
`f(r)=(1+r^2)^(-D/2)/sqrt(2pi)`, with frequency D. The interaction
Hamiltonian measure is `2pi r dr`, since lapse times spatial volume is r.
Normal ordering `(a+a^dagger)^4` gives six `a^dagger^2 a^2` terms, and
their connected expectation between occupation numbers 2,1,0 is twelve.
Thus

```text
integral 2pi r dr f(r)^4 = 1/[4pi(2D-1)],
delta K = (12 lambda/4!) integral 2pi r dr f(r)^4
        = lambda/[8pi(2D-1)].
```

Ordering changes only lower-degree operators and leaves this connected
combination unchanged. The test uses a finite oscillator matrix as well
as a separate radial quadrature. At resonant dimensions the number is a
matrix element and requires a mixing analysis before being called an
energy eigenvalue. The main D=3/2 target is the isolated lowest scalar of
the specified minimal field content.

## Contact diagram and Mellin projection

[1404.5625v1](https://arxiv.org/abs/1404.5625v1), Eq. (67) at J=0 and
boundary d=2 gives C_D=1/(2pi). Its unit-normalization footnote divides
one factor sqrt(C_D) from each external operator, so the normalized bulk
leg is `(2pi)^(-1/2) [z/(z^2+|x-x_i|^2)]^D`.

[1011.1485v1](https://arxiv.org/abs/1011.1485v1), Eqs. (14)-(16) and
(20)-(26), gives the contact Schwinger integral and its Mellin constant.
Its overall N must be retained when translating to the earlier local
Mellin convention. Four unit-normalized legs and the AdS3 star integral
give the coefficient of G

```text
M_contact = -lambda Gamma(2D-1)/[8pi Gamma(D)^4].
```

There is ONE contact vertex. No extra three-pairing sum multiplies it.
The four identical contractions cancel the action's 4!, as usual; that
does not introduce an additional factor three.

In the same inverse-Mellin convention used for the exchange, the double
pole at t=2D yields the coefficient of U^D log U as minus the residual
Barnes integral. Its constant-amplitude projection is

```text
J_B = integral_(Re a=D/2) da/(2pi i) Gamma(a)^2 Gamma(D-a)^2
    = Gamma(D)^4/Gamma(2D),
[U^D log U] F_contact = -M_contact J_B
                     = lambda/[8pi(2D-1)] = delta K.
```

This derives the same connected shift from the normalized Witten contact
and its pole residue without calibrating the Mellin constant to the radial
result. No subtraction of the independent gravitational regular term is
part of this contact construction. The source conventions, vertex and
Barnes normalization must all be carried together.

The Mellin constant is crossing symmetric and introduces no single-trace
exchange pole. At D=3/2 its leading OPE contribution is U^(3/2) log U,
after the stress order z^2 on the diagonal. Accordingly the leading stress
Ward normalization does not constrain this coupling. Passing crossing and
the Ward test cannot, by themselves, distinguish these theories.

## Exact one-datum match and its limits

The previously calculated minimal coefficient and the formal VMFT target
are

```text
K_minimal = -2D^2(8D^2-2D-7)/(4D^2-1),
K_formal = -4D^2,
K_formal-K_minimal = -2D^2(2D+5)/(4D^2-1).
```

Solving for a single nonderivative quartic gives

```text
lambda_match = -16pi D^2(2D+5)/(2D+1).
D=3/2: lambda_match=-72pi, delta K=-9/2,
       K_minimal=-9/2, K_minimal+delta K=-9,
       gamma_00=(3/2)K: -27/4 -> -27/2.
```

This is a parameter match to ONE datum. It does not prove that VMFT is
this local theory, that such a term occurs in the compared paper, or that
all other spins/radial levels/OPE amplitudes agree. More general local
derivative interactions could affect this datum too, so the number does
not determine a unique action. The negative quartic would make the
truncated potential unbounded at large field if treated as a global model;
a local perturbative diagnostic supplies no stable UV completion.

At fixed physical D=3/2 the induced change in the static entropy logarithm
is

```text
delta [DeltaS/(G epsilon^2 theta^6 log theta)] = -delta K/70
                                                       = -lambda/(1120pi).
lambda_match: +9/140, taking the coefficient +9/140 -> +9/70.
```

The moving normalized scalar slope changes by `J(3) delta K=(8/35)delta K`,
so the matched coupling takes `-36/35 -> -72/35`. Those consequences follow
from the already fixed OPE shift; they are not independent data validating
the inferred coupling. No moving numerical report is recalibrated here.

## Discriminating incorrect explanations

An added one-body energy `a n+b` has zero connected second difference, so
it cannot account for this gap. Multiplying the whole gravitational answer
by two would also double the protected stress term and is not a resolution.

The regular constant in one full exchange is
`C_reg=-2D^2 Gamma(2D-1)/Gamma(D)^4`. Each crossed copy of a constant-contact
diagram is the same crossing-symmetric function. Removing this term from
all three exchanges is therefore a change of theory equivalent to
`lambda_remove=-48pi D^2`, not a harmless propagator convention.
At D=3/2 this gives `delta K=-27/4` and total `K=-45/4`, not `-9`.
Its failure to reproduce the formal target is an exact rational test.
Removing only a chosen fraction can be another fitted contact change;
crossing symmetry alone need not detect it. The fixed action, not a
desired answer, specifies which local terms to keep.

## Scientific decision

The contact response makes the model-matching question explicit. It does
not resolve why the formal VMFT input was used under the compared paper's
stated assumptions. That question is separately examined in the
finite-spin source audit. Full error certification of finite-radius
decimals is not required to compare these rational leading coefficients.
For this batch the scientific discriminator takes priority over extending
the moving numerical integration machinery. Its outstanding error gaps
remain recorded, not silently declared closed.
