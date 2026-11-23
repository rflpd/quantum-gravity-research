# Moving quench four point protocol

Date: 2026-10-01. Frozen before evaluating an interacting moving correlator.
The preceding batch made progress on static error bounds and prior art.
This batch implements the GO decision in the
[moving gate](holographic_order_G_moving_gate_20261001.md), retaining its
fixed theory, physical dimension D=3/2, real field, boundary conditions,
unit two-point normalization and zero independent finite scalar quartic.

## State map

The normalized endpoint is the original primary insertion prepared at
Euclidean times +/-alpha, evolved to time t, and restricted to the interval
[c-R,c+R]. The other endpoint is the interval vacuum. Mix these endpoints
affinely at each fixed theory. Do not substitute a source perturbation.

In each light-cone coordinate write q_plus=c+t and q_minus=c-t. Relative
to the interval center the two preparation points are xi=-q+/-i alpha.
The interval uniformizing map, up to an irrelevant common scale, is

```text
W(xi)=-(R+xi)/(R-xi).
W(-q-i alpha)/abs(W(-q-i alpha))=exp(+i s),
s=atan(2 alpha R/(q^2+alpha^2-R^2)).
```

Here R<alpha/2, as in the original moving protocol, fixes the positive
angle branch with s<pi/2. The conjugate preparation point maps to exp(-is).
The chiral orientation reverses for the antiholomorphic pair. Multiplying
all four locations in a chirality by their common preparation modulus
does not change the cross-ratio or normalized correlator.

For real modular parameter u, set r=exp(2 pi u). A representative of the
normalized four insertions is

```text
holomorphic:     (exp(i s+),exp(-i s+),-r exp(i s+),-r exp(-i s+)),
antiholomorphic: (exp(-i s-),exp(i s-),-exp(-i s-)/r,-exp(i s-)/r).
z=w12*w34/(w13*w24)=sin(s+)^2 sech(pi u)^2,
zbar=sin(s-)^2 sech(pi u)^2.
```

The antiholomorphic modular flow is inverse, not ordinary complex
conjugation at the same r. The cross-ratios happen to be even in u.
Reflection swaps s+ and s-. Real modular flow takes positive z,zbar<1,
continuously connected to u=0 without a light-cone collision.
For scalar primaries all insertion Jacobians cancel between the four-point
function and the normalized two-point pair products. The common interval
vacuum conformal transformation acts on both endpoints. Its entropy anomaly
cancels in relative entropy. This identifies the same state, not just two
functions with equal dimensions.

The previously derived BKM kernel therefore gives the coefficient, not
the second derivative,

```text
D(rho||sigma)=epsilon^2 [Q0+G Q1+...] + o(epsilon^2),
Qn=(1/2) integral_0^1 dx Fn(z+,z-),
z+=A+(1-x^2), z-=A-(1-x^2), A+/-=sin(s+/-)^2,
F0 here means the full generalized-free F minus its identity pairing.
```

Both spins and pair reconnections remain. This is a coefficientwise
interacting interface, not a proof of an interacting continuum remainder.

## Free checks before interacting evaluation

Use the original three (t,c) settings (.5,.7),(1.5,.7),(.5,-.7), each at
R=.08,.04,.02 and alpha=1. Compare the compact integral with both old bulk
frequency grids, requiring relative difference below 2e-8. Recover the
static case, reflect t and c separately, and rescale all lengths together.
Deliberately omit the momentum tilt in the old bulk model: its result must
disagree by more than 1e-8 relative on every noncentered setting.

An independent closed expression is

```text
Q0=J(2D)(A+ A-)^D [1+AppellF1(2D+1;D,D;2D+3/2;A+,A-)],
J(p)=sqrt(pi) Gamma(p+1)/(4 Gamma(p+3/2)).
```

Test raw mapped insertion coordinates, not only the proposed final angle.
Finite floats and quadrature estimates are not certified intervals.

## Unfitted interaction constraints

These constants are recorded before the moving interaction evaluation.
The protected stress exchange for h=D/2 is

```text
F1_stress=(4 h^2/3)[k4(z+)+k4(z-)],
k4(z)=z^2 hypergeometric_2F1(2,2;4;z).
Q1_stress=(1/5)(A+^2+A-^2)+(6/35)(A+^3+A-^3)+O(A^4).
```

With P+/-=(c+/-t)^2+alpha^2, the leading small-radius coefficient is

```text
Q1=(16 alpha^4/5) R^4 (P+^(-4)+P-^(-4)) + O(R^6 log R).
```

The scalar dimension shift K=-9/2 was independently obtained by the static
radial and complete Mellin constructions. Leading squared OPE coefficient
2 implies, at fixed physical external D=3/2,

```text
F1_scalar_log=K (z+ z-)^(3/2) log(z+ z-),
Q1_scalar_log=K J(3)(A+ A-)^(3/2)
 *[log(A+ A-)+2 psi(4)-2 psi(9/2)].
```

This uses the already computed static OPE datum to predict moving
dependence; it is not a new independent derivation of K. The unknown finite
scalar OPE-amplitude correction adds a constant times (A+ A-)^(3/2).
It cannot change the leading logarithm. Consequently define

```text
Y(R)=[Q1(R)-Q1_stress(R)]/(A+ A-)^(3/2),
L(R)=log(A+ A-),
[Y(R)-Y(R/2)]/[L(R)-L(R/2)] -> K J(3)=-36/35.
```

Equivalently, the coefficient of R^6 log(R/alpha) in Q1 is
`-(144/35) (2 alpha/sqrt(P+ P-))^6`. The opposite sign applies to the
G epsilon^2 entropy correction. Replacing log R by log(R/alpha) shifts
only the finite R^6 term. No unknown coefficient is fitted in this test.

## Numerical and scientific limits

Only after the free checks pass, evaluate the same complete exchange
function at U=z+z-, V=(1-z+)(1-z-), including all three pairings.
Compare frequency/mesh/pole/node refinements and exact reflection/scale
symmetries. No monotonic slope-convergence threshold is imposed before
knowing numerical resolution; report actual differences and failure of
resolution without tuning K. A slope match alone does not prove the state
map or a total error enclosure.

For the moving Mellin error bounds the static spatial majorant generalizes
with W=A+ A-, Vmin=(1-A+)(1-A-) to

```text
Phi(a,b)=J(2a+2b) W^(a+b) Vmin^(-b)
        +J(2D-2b) W^(D-b) Vmin^(a+b-D)
        +J(2D-2a) W^(D-a) Vmin^(-b).
```

This follows by bounding each positive V(x) power at its appropriate
endpoint; in the contour strip used here the displayed V exponents are
negative. It reduces exactly to the static formula for A+=A-. The previous
Gamma, pole and mesh constants are unchanged. This bounds the integrated
Mellin approximation, not the final x quadrature or floating arithmetic.
Do not carry the static one-variable series bound into this two-angle
calculation without a separate proof.

At fixed physical dimension and normalized primary state the stress
one-point function and vacuum modular energy have no order-G dimension
shift. Thus DeltaS at G epsilon^2 is -G epsilon^2 Q1. This combined
replica observable must not have area or QES terms appended again.
Direct term-by-term bulk entropy/geometry reconstruction remains separate.
Novelty and a precise community-open target remain unqualified; this is
an extension/test of the established holographic framework, not empirical
evidence or a theory of everything.
