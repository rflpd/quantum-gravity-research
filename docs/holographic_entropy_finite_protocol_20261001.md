# Finite entropy coefficient protocol

Date: 2026-10-01. Previous goal turn: progress, from a completed physical
completion comparison with independent analytic challenges. This batch
propagates the already-derived full scalar data into the specified entropy
observable and controls a small-interval truncation. It is not another
independent calculation of the full gravitational exchange.

## Fixed state and order

Keep the canonical minimal real scalar in AdS3 Einstein gravity, physical
external D=3/2, standard reflecting quantization, unit two-point norm,
no independent finite scalar quartic, c=3/(2G). In each theory take the
interval-reduced affine mixture rho=(1-epsilon)sigma+epsilon*tau, with
sigma the vacuum and tau the normalized global primary state. The cylinder
circumference is 2pi and interval width is theta=2a.

The earlier modular construction defines relative entropy
D(rho||sigma)=epsilon^2 Q+o(epsilon^2), Q=Q0+G Q1+...,
with Q1=(1/2) integral_0^1 F1(z,z) dx and z=A(1-x^2), A=sin^2(a).
The entropy coefficient at order G epsilon^2 is -Q1. This coefficientwise
calculation does not prove a finite-G or interacting-epsilon remainder.
Do not append separate area or bulk entropy terms to the full correlator
observable, which would double count it.

## Frozen prediction

Use the complete stress block T=(3/2)z^2 2F1(2,2;4;z) and the existing
analytic extraction

```text
F1(z,z)=T(z,z)+z^3[-9 log z+a1]+r(z),
a1 certified in [-14.8284463844,-14.8282603390].
```

The exact input is the rational interval in scalar-finite-v1, not its
rounded decimal display. Define

```text
J(p)=sqrt(pi) Gamma(p+1)/(4 Gamma(p+3/2)),
d3=psi(4)-psi(9/2)=2log2-319/210,
Qsmall(A)=2A^2/5+A^3[(8/35)(a1-9log A-9d3)+12/35].
```

The proposed width expansion is

```text
Q1=theta^4/40-(9/140)theta^6 log theta+C theta^6+o(theta^6),
C=a1/280+2941/58800.
```

For general scalar data at the same external dimension,
the log coefficient is K/70 and the finite coefficient is
1/840+a1/280-319K/29400. The stipulated formal pair K=-9,a1=-36 gives
C_formal=-437/14700. These formulas are frozen before the new finite-angle
entropy evaluations; no coefficient will be fitted to those evaluations.

## Remainder and comparison

Derive a uniform pointwise upper bound for r(z) on 0<z<=1/16 before
promoting the small-interval approximation to a controlled estimate.
Project that bound using J and its logarithmic derivative. The omitted
stress series has the independent positive bound
32 A^4/[105(1-A)]. Use the exact A prediction for a numerical interval
comparison, avoiding a separate unbounded sine expansion.

Evaluate the existing full beta/log-beta entropy series at A=2^(-n) for
n=6,8,10,12. These checks use the original Mellin integral rather than its
small-z residue approximation, but share its underlying full-exchange input.
Record approximation, numerical and physical higher-order errors separately.
Exact rational coefficient bounds do not certify floating entropy values.

Challenge the projection independently, including the one-half convention,
the stress theta^6 term, log2 cancellation, entropy sign and uniform endpoint
integration. A separate independent derivation should challenge the pointwise
remainder. If its bound is too conservative to distinguish quantities at the
chosen widths, report that fact rather than treating agreement as a proof.
No novelty, publication error, empirical, or many-worlds claim follows.
