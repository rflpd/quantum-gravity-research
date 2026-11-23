# Full tree exchange and the static entropy correction

Date: 2026-10-01. This completes the missing all-pairing input to the
[four-point entropy interface](holographic_fourpoint_entropy_argument_20261001.md)
at the specified perturbative order. It does not complete finite-G
entropy, reconstruct its separate bulk QES terms, or establish novelty.
The [independent review](holographic_mellin_inverse_review_20261001.md)
contains the detailed contour, Barnes, channel and normalization derivations.

## Model and source

Einstein gravity in unit-radius AdS3, real minimally coupled scalar,
standard reflecting quantization, physical external dimension D=3/2,
unit-normalized boundary two-point function and zero independent finite
scalar quartic. The normalized primary/vacuum mixture is affine in
epsilon. This is the fixed-physical-mass diagnostic, not the older
fixed-bare-mass semiclassical branch or the original moving quench.

The complete single-exchange amplitude is taken from
[Costa, Goncalves and Penedones, 1404.5625v1](https://arxiv.org/abs/1404.5625v1),
equations (157),(160),(164)-(166). It includes a regular term and a
Ward-fixed external normalization. We specialize and invert that existing
result; we do not claim to have discovered a new gravitational interaction.
The PDF and extracted text were already archived and are not downloaded twice.

## Fixed-contour limit

Use H=d_boundary/2, not the scalar weight. With upward Mellin contours,
the reduced single diagram E is the inverse of M/G with kernel

```text
integral ds dt/(4pi i)^2 u^(t/2) v^(-(s+t)/2)
  * Gamma(D-t/2)^2 Gamma(-s/2)^2 Gamma((s+t)/2)^2.
```

The on-shell Mack polynomial is
P(s,t)=s(s+t)+t(H-1)(t+2)/[2(2H-1)]. Initially the t contour is between
zero and tau0=2H-2, and -Re(t)<Re(s)<0. Moving t right to a fixed contour
crosses tau0 with factor minus one half of its residue. The s contour
for that residue must remain in its narrower strip; it cannot be silently
replaced by the final double-inverse contour.

The residue has an exact finite expression

```text
C_H(u,v) = A_H u^(H-1) (1-v)^2
           * hypergeometric_2F1(H+1,H+1;2H+2;1-v),
A_H = 2 pi^(1-H) D^2 Gamma(H+1)^3
      /[H(2H-1) Gamma(2H+2)].
```

At fixed positive u,v its H->1 limit is

```text
C_1(v) = 2D^2 [(v+1)/(v-1) log(v)-2],
C_1(1)=0.
```

The code independently evaluates the finite-H differential Barnes
expression at 50-digit precision for limit diagnostics. At H=1 it uses
the elementary expression, with an even log(v) series near v=1 to avoid
catastrophic subtraction. The residue alone is not the full stress block;
the remaining inverse cancels its unwanted mixed z*zbar leading term.

On the fixed contour define

```text
w_m=(1-D)_m^2/[m!(m+1)!],
S_D(t)=sum_(m>=0) w_m/(t-2m),
M_1(s,t)/G = -2D^2/Gamma(D)^2 * s(s+t) S_D(t)
             -2D^2 Gamma(2D-1)/Gamma(D)^4.
```

The apparent missing linear-s part has not been discarded. Polynomial
division of the residues produces a linear term whose exact Gauss sum
cancels that part of the regular amplitude. Only S_D is numerically
truncated; the canceled moments are evaluated analytically. The review
also derives and checks the corresponding finite-H reduction.

Set alpha=-s/2, beta=(s+t)/2 with Re(alpha)=Re(beta)=c=1/4. The measure
becomes d alpha d beta/(2pi i)^2. The code evaluates the fixed inverse
with a uniform two-frequency mesh and adds C_1. Its Gamma factors are
Gamma(alpha)^2 Gamma(beta)^2 Gamma(D-alpha-beta)^2. Source Ward factors,
the Mellin Jacobian and the pole's half-residue factor are all retained.

For H near one, the fixed contour stays away from every exchange pole.
S_H is uniformly bounded by its positive weight sum divided by the minimum
horizontal pole distance. The amplitude grows at most polynomially in
the two frequencies. The Gamma weight decays as a polynomial times
exp[-pi(|y_alpha|+|y_beta|+|y_alpha+y_beta|)]. This supplies an integrable
majorant and justifies the fixed-u,v H limit through the unbounded inverse.
It is not a uniform limit at u=0 or v=0, or a finite-G theorem.

## Three identical-field pairings

Each pairing occurs once, with no additional identical-state factorial:

```text
F1(u,v) = E(u,v) + (u/v)^D E(v,u) + u^D E(1/u,v/u).
```

The source's scalar Wick multiplicity is already included in its
normalization. E(u,v)=E(u/v,1/v) and the three terms give
F1(u,v)=(u/v)^D F1(v,u). The diagonal uses u=z^2, v=(1-z)^2.
All crossed arguments are positive, including those greater than one;
the real logarithm and consistent analytic continuation are used.

Numerical examples for F1(z,z):

| z | Full tree coefficient |
| --- | --- |
| 0.1 | 0.0241122035006 |
| 0.3 | 0.178432923369 |
| 0.5 | 0.465195243821 |

Changing pole count, frequency step/window and contour changes these
examples by less than 2e-9 in the automated checks (usually much less).
Crossing and within-pair interchange agree to rounding precision.
These identities partly follow by construction and are not, by themselves,
proof of the source normalization. The separate Ward and pole checks are
therefore retained. As z decreases, F1/(1.5 z^2) tends to one. Keeping
only C_1 would instead give twice the direct stress normalization.

## Independent scalar logarithm

The direct-channel double pole at t=2D produces a u^D log(u) coefficient
-I, where

```text
I=integral d alpha/(2pi i) Gamma(alpha)^2 Gamma(D-alpha)^2
   * [M_1(-2alpha,2D)/G].
```

Canceling a common parameter in the spectral hypergeometric function and
using Gauss summation gives
S_D(2D)=Gamma(2D)/[D^2(D+1)Gamma(D)^2]. Barnes' lemma gives
J=Gamma(D)^4/Gamma(2D) and the alpha(D-alpha)-weighted moment
J D^2(D+1)/[2(2D+1)]. Therefore

```text
K_pair = -I = -2D^2(2D-3)/(4D^2-1),
K_number = -8D^2(D-1)/(2D-1),
[z^(2D) log(z)] F1 = 2(K_pair+K_number).
```

The crossed terms each supply half of K_number in the u^D log(u)
convention; the earlier number-channel pinch must be retained. At D=3/2
the full coefficient is exactly -9. This Mellin derivation does not use
the radial binding report to determine the coefficient. Its agreement
with that independent calculation is a comparison, not a fit.

The derivation starts at generic noninteger D. Terminating integer cases
require removing the apparent canceled pole before taking the limit;
spectral degeneracies require their own interpretation. Our entropy
diagnostic uses D=3/2 and its isolated lowest scalar composite.

## Entropy output

Insert the full correlator into the previously checked mixture Hessian:

```text
Q1(a) = (1/2) integral_0^1 dx F1(z,z),
z=sin^2(a)(1-x^2), theta=2a.
```

With physical endpoint mass fixed, the order-G modular-energy shift is
zero. Thus the quadratic-mixture entropy correction is
-G epsilon^2 Q1. The analytic Mellin logarithm and beta integral give

```text
Q1(theta/2) = theta^4/40
             -(9/140) theta^6 log(theta)
             + C theta^6 + higher terms,
[G epsilon^2 theta^6 log(theta)] DeltaS = +9/140.
```

C has not been analytically isolated. The full numerical integral
includes its contribution; no value was fitted or substituted to enforce
the logarithm. The earlier mass-scheme-dependent 9/70 result remains a
separate conditional branch, not the value for this fixed-mass family.

| theta | Q1 from the full tree correlator |
| --- | --- |
| 0.60 | 0.00476616926493 |
| 0.30 | 0.000257269878011 |
| 0.16 | 0.0000183151439789 |
| 0.08 | 0.00000106581355963 |
| 0.04 | 0.0000000648356326758 |

These are numerical coefficient estimates, not certified decimal
intervals or finite-G predictions. The sign of the entropy contribution
is opposite that of Q1. The calculation concerns epsilon^2, not an
uncontrolled extrapolation to the complete epsilon=1 entropy.

## Endpoint and pole-tail control

For a fixed contour let
A0=Gamma(2c)/2^(2c) and A2=Gamma(2c+2)/2^(2c+2).
Gamma's integral representation bounds
|Gamma(D-2c-i(y_alpha+y_beta))|^2 by Gamma(D-2c)^2.
Cauchy-Schwarz then bounds the integral with one |alpha| factor by
sqrt(A0*A2). Together with the bounded S_D this gives

```text
|fixed inverse| <= C(D,c) u^(2c) v^(-c).
```

After summing pairings this bounds F1 near z=0 by powers
z^(4c), z^(2D-2c), z, and z^(2D)|log(z)|. All are integrable in the
entropy variable for our D and contour. The same bound holds uniformly
in the pole cutoff. This controls the endpoint and passage of the pole
sum through the inverse and entropy integral. It does not estimate the
finite-G remainder or certify the numerical integration mesh.

At D=3/2, the central-binomial representation gives w_m<=1/(4m^4)
for m>=1. For N>=2 and c<1/2,

```text
|S_D-S_D,N| <= 1/[16(N-1)^4].
T_N = Gamma(D-2c)^2 (8D^2/Gamma(D)^2) A0 A2/[16(N-1)^4],
J(p) = sqrt(pi) Gamma(p+1)/[4 Gamma(p+3/2)],
A=sin^2(a),
|Q1-Q1,pole-truncated| <= T_N * {
 J(4c) A^(4c) (1-A)^(-2c)
 + J(2D-2c) A^(2D-2c) [(1-A)^(4c-2D)+(1-A)^(-2c)] }.
```

This is a bound on pole truncation in the continuous integrals, not on
all floating-point errors. For N=512,c=1/4,a=0.3 it is approximately
1.963e-13; at a=0.02 it is approximately 8.251e-16. Frequency window,
mesh, final x quadrature and roundoff remain separate error sources.
The independent review also examines possible analytic bounds on the
frequency mesh/window; those additional bounds are not implemented or
counted as certified output in this batch.

## Failures, scope and decision

The first replay test failed because the reused numeric verifier could
not compare the initial log-slope entry, which is null (no previous point).
The new verifier now compares the null mask exactly and only compares
numeric entries with numerical tolerances. A negative control rejects a
null changed to zero. The original report and physics values were retained;
this was a verification-schema bug, not a changed physics tolerance.

GO: the static order-G, order-epsilon^2 combined replica coefficient is
now evaluated through the complete tree correlator, with an independent
analytic logarithm and partial numerical error control. The previous
statement that F1 is missing is superseded for this model and order.

NOT DONE: direct bulk reduced-state entropy, term-by-term QES/area/matter
reconstruction, interacting higher-epsilon remainder, uniform finite-G
error control, novelty qualification, or a calculation for observational
astronomical data. Adding separate QES ledger terms to this combined
correlator observable would double count; they belong in an independent
comparison. Before a moving extension, complete a documented error and
state-mapping decision. Do not silently treat this static result as that
extension. The research goal remains active.
