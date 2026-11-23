# Lowest scalar finite OPE coefficient

Date: 2026-10-01. Same fixed-physical-D=3/2 minimal Einstein-real-scalar
model and unit external two-point normalization as the existing complete
Mellin reconstruction. No added quartic is adopted. This calculation
extracts the second datum proposed in the
[contact discriminator](holographic_contact_matching_results_20261001.md).
It uses pole residues and convergent positive series, not a fit to old
small-cross-ratio values.

## Observable and channel decomposition

Write the lowest scalar dimension and squared OPE coefficient as

```text
Delta_X=3+G K+..., C_OOX^2=2+G a1+...,
F1(z,z)=F1_stress(z,z)+z^3[2K log z+a1]+o(z^3).
K=-9/2, F1_stress=(3/2) z^2 2F1(2,2;4;z).
```

The target is a1, with the complete known stress block subtracted. The
spin-zero dimension-three family is isolated in the specified minimal
field content. A different spectrum or degenerate family would require
a matrix-valued analysis and would not automatically obey this extraction.

For one exchange let q=t/2, alpha=-s/2, beta=q-alpha, and

```text
w_m=(1-D)_m^2/[m!(m+1)!], S_D(2q)=(1/2) sum_m w_m/(q-m),
C0=2D^2 Gamma(2D-1)/Gamma(D)^4,
M=8D^2 alpha beta S_D(2q)/Gamma(D)^2-C0,
J(q)=Gamma(q)^4/Gamma(2q),
T(q)=q^2(q+1)/[2(2q+1)].
```

The full correlator remains
`E(U,V)+(U/V)^D E(V,U)+U^D E(1/U,V/U)`, with
`U=z^2,V=(1-z)^2`. The explicit H->1 pole in E is
`P(V)=2D^2[log(V)coth(log(V)/2)-2]`. Both this pole and the regular
constant are retained. The prior Mellin proof fixes their conventions.

## Direct exchange finite part

At V=1 the remaining Barnes function is

```text
A(q)=J(q)[8D^2 T(q) S_D(2q)/Gamma(D)^2-C0].
```

Moving the upward q contour right subtracts residues. Since
`Gamma(D-q)^2=(q-D)^(-2)+2 EulerGamma/(q-D)+...`, the pole at q=D gives

```text
K_pair=-A(D), a_pair=-A'(D)-2 EulerGamma A(D).
```

At D=3/2, A(D)=0. The needed spectral values follow from Gauss sums:

```text
S_D(2D)=Gamma(2D)/[D^2(D+1)Gamma(D)^2],
sum_m w_m/(D-m)^2
 = (1/D^2) 2F1(-D,-D;2;1)
 = Gamma(2D+2)/[D^2 Gamma(D+2)^2].
```

The second identity uses `(-D)_m/(1-D)_m=-D/(m-D)` and is applied here
at noninteger D=3/2. At integer dimensions, terminating-series removable
poles and degeneracies must be treated separately, not by blind substitution.
The derivative of S_D(2q) is taken in q with external D fixed. Inserting
the identities gives

```text
a_pair=(405pi/512) sum_m w_m/(3/2-m)^2-111/40=-3/8.
```

The q=1 exchange pole must also be retained when extracting this scalar
coefficient on the diagonal. Its leading term is
`-(2D^2/3) U[1+(1-V)/2+O((1-V)^2)]`. Meanwhile
`P((1-z)^2)=(4D^2/3)(z^2+z^3)+O(z^4)`.
Together these supply exactly `(2D^2/3)(z^2+z^3)`, the stress block
through z^3. They leave no additional scalar finite constant at that
order. The q=D residue above is therefore the direct-channel contribution
after stress subtraction, not an accidental inclusion of its descendant.

## Crossed exchanges

By the within-pair symmetry, the third exchange can be written as
`U^D E(1/V,U/V)`. At leading U^D both crossed terms have the finite and
logarithmic coefficients of E(1,U). Their O(z) argument/prefactor changes
contribute only higher powers, including logarithms.

In the fixed inverse for E(1,U), shift beta left across zero, retaining
0<Re(alpha)<min(1,D). Define

```text
L = integral d alpha/(2pi i) Gamma(alpha)^2 Gamma(D-alpha)^2
                              alpha S_D(2alpha).
```

The beta=0 residue and P(U) give, per crossed exchange,

```text
K_cross=-2D^2+C0 J(D),
a_cross=-4D^2+[8D^2/Gamma(D)^2] L
        +C0 J(D)[4psi(D)-2psi(2D)+2 EulerGamma].
```

The derivative of the polynomial alpha*beta in M is essential in the
finite part even though that polynomial vanishes at beta=0. Dropping it
would retain the earlier logarithm but corrupt the new observable.

To evaluate L, expand the m>=1 denominators on the contour and use a
Barnes transform. Put `W(x)=2F1(1-D,1-D;2;x)`. Then

```text
L=J(D)/2-J(D)D/4 * integral_0^1 [W(x)-1]
                     2F1(D+1,D+1;2D+1;1-x) dx.
```

At D=3/2 use the Euler transform and define a manifestly positive integral

```text
B=integral_0^1 [(W(x)-1)/x] H(x) dx,
H(x)=2F1(3/2,3/2;4;1-x),
J=pi^2/32, L=J/2-(3J/8) B.
```

At x=0 the integrand tends to `(1/8)*32/(3pi)=4/(3pi)`; at x=1 it
tends to `32/(9pi)-1`. Thus this is an ordinary integrable positive
expression, not a cancellation of separately divergent integrals.

## Complete coefficient and invariant

Combining a_pair+2a_cross yields

```text
a1=33/8+144 L/pi-36 log 2
  =33/8+9pi/4-(27pi/16) B-36 log 2.
```

This exact convergent-integral representation isolates the complete
minimal-EFT finite coefficient. It need not be assigned a guessed closed
form to test the proposed contact reconciliation. For the earlier
contact-insensitive invariant, using the explicitly specified formal
two-chirality VMFT a1=-36, K=-9 convention,

```text
I_EFT=a1-(5-8log2)K, I_formal=9-72log2,
gap=I_EFT-I_formal=141/8+144L/pi
                       =141/8+9pi/4-(27pi/16)B.
```

A nonzero gap rules out matching both data by the single derivative-free
quartic, within these conventions. It does not rule out other interactions,
settle all possible finite-spin completions, or prove a publication error.

## Coarse analytic exclusion

All W-series coefficients are nonnegative. Hence
`0<=W(x)-1<=[W(1)-1]x`, where W(1)=32/(9pi).
Also `1<=H(x)<=32/(3pi)` by its positive series and Gauss value. Therefore

```text
pi^2/64+pi/8-4/9 <= L <= pi^2/64,
285/8+9pi/4-64/pi <= gap <=141/8+9pi/4.
```

These bounds already exclude zero without any numerical quadrature.
Even elementary `3<pi<22/7` gives the weaker exact bounds
`505/24 < gap < 1383/56`, in particular `21<gap<25`.
This is the decisive analytic result; extra decimal precision is optional.

## Reproducible rational enclosure

The following stronger certificate uses exact rational arithmetic, not
floating evaluations of special functions. Expand

```text
h_k=(3/2)_k^2/[k!(4)_k],
B=sum_(m>=1,k>=0) w_m h_k Beta(m,k+1).
```

All terms are positive and Beta(m,k+1) is rational for these indices.
For a rectangle 1<=m<M, 0<=k<K, its exact sum B_MK is a lower bound.
To bound its complement, use the elementary central-binomial estimate
`[binom(2j,j)/4^j]^2<=1/(j+1)`, proved by recurrence. It implies

```text
w_m <=1/(4m^4), h_k <=24/(k+1)^2.
```

The omitted m tail, integrated against H, is at most
`8/[27(M-1)^3]`, since H<=32/(3pi)<32/9. For the k tail use
`(W-1)/x<=W(1)-1<5/27` and integrate `(1-x)^k`, giving a bound
`20/(9K^2)`. The union bound safely overcounts the overlap:

```text
B_MK <= B <= B_MK + 8/[27(M-1)^3] + 20/(9K^2).
```

Bounds on pi come from the Machin identity
`pi=16 atan(1/5)-4 atan(1/239)` and alternating rational series, with
next-term remainders. Bounds on log2 use its positive atanh series
`2 sum_(n>=0) 1/[(2n+1)3^(2n+1)]` and a geometric upper tail.
Combining these intervals in the displayed linear expressions gives
exact rational upper/lower bounds on a1 and gap. Decimal endpoints are
rounded outward by integer division. This certificate is for these
derived perturbative coefficients, not for a full finite-G theory or
the previous floating-point moving entropy integrals.

Separate finite-grid inverse-Mellin values and ordinary quadrature may
be compared as diagnostics. They do not define the coefficient or the
certified enclosure. A numerical coincidence with a simple constant
must not be promoted to an exact identity without another proof.
