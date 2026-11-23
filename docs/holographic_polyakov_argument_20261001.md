# Ward residues and the completed low spin amplitude

October 1, 2026. This derives the independent input and scalar projection
for the [frozen protocol](holographic_polyakov_protocol_20261001.md).
The model, physical external dimension and perturbative order are unchanged.
Independent residue and dimensional-limit reviews are separate artifacts.

## Stress block fixes the poles

Write k(z)=z^2 2F1(2,2;4;z) and T=D^2[k(z)+k(zbar)]/3. The exact identity

```text
I(z)=integral_0^1 log(1-zx)dx=-1-(1-z)log(1-z)/z,
T=4D^2[I(z)+I(zbar)]-2D^2 log(v)
```

implies, for v>0,

```text
T(u,v)-T(0,v)=4D^2 integral_0^1 log[1-u beta_v(x)]dx,
beta_v(x)=x(1-x)/[1-(1-v)x].
```

The maximum of beta is 1/(1+sqrt(v))^2. Expanding inside this disk gives
the proposed C_m exactly; Euler's beta integral yields its hypergeometric
form. The remainder after m=N is at most
4D^2 q^(N+1)/[(N+1)(1-q)], q=abs(u)/(1+sqrt(v))^2. The nearby root collision
of z and zbar is removable in their symmetric sum. No old bulk amplitude
enters this derivation.

For 0<Re(b)<m, two beta integrals give the Mellin transform

```text
integral_0^infinity v^(b-1) C_m(v)dv
 = -4D^2 Gamma(b)Gamma(b+1)Gamma(m-b)Gamma(m+1-b)/[m!(m+1)!].
```

Set s=2b-2m. Comparing with the inverse kernel and its minus-half t-residue
determines Q_m(s) in the protocol for every m>=1. The factor
Gamma(D-m)^2 is kept with the residue before taking any integer-D limit.
We use noninteger D=3/2 throughout the finite-coefficient calculation.

## The leading pinch and regulated Mack normalization

The m=0 Barnes strip collapses. Introduce h>0 and

```text
P_h(s)=s(s+2h)+a_h, a_h=2h^2(h+1)/(2h+1).
```

Barnes' first lemma fixes a_h by requiring the inverse to vanish quadratically
at v=1. For the complete polynomial its inverse is

```text
B_h(v)=a_h Gamma(h)^2 Gamma(h+2)^2/Gamma(2h+4)
       *(1-v)^2 2F1(h+2,h+2;2h+4;1-v).
```

The prefactor tends to 1/3. Although a_h is order h^2, its integrated term
diverges as 4/h; the other term cancels this divergence. Thus dropping the
trace term before integrating is an invalid limit, explicitly rejected by
the numerical control. The full residue tends to T(0,v), not zero.

The generic-d Mack construction supplies a second route. Its literal
unnormalized spin-two sum has s^2 coefficient

```text
L_raw=(tau+1)(d-tau-3)(d-tau-2)/[tau^2(tau+2)].
```

Dividing by this coefficient BEFORE tau=d-2 gives

```text
P_{d-2,2}(s,t)=s(s+t)+(d-2)t(t+2)/[4(d-1)].
```

The normalization factor is present in the earlier primary source
[1804.09334v2](https://arxiv.org/abs/1804.09334v2), (3.8). Its absence in
the literal later Appendix A sum explains our failed zero-valued naive
substitution. We retain the source discrepancy as a normalization caveat,
not an external error announcement. Symbolic finite sums test both the
raw zero and the correctly normalized nonzero polynomial.

For d=2+2h define B_d=d(d-1)Gamma(d+2)/[16 Gamma(1+d/2)^4]. The regulated
monic physical residues have coefficient
-2 B_d (d/2-D)_m^2/[Gamma(D-h)^2 m!(1+d/2)_m]. Their leading block coefficient
is exactly 1/4. Multiplying by 4D^2/3 therefore gives the required physical
Ward limit. The constant multiplier is an analytic regulator path, NOT an
assertion about fixed-G normalization in every higher-dimensional theory.
Our code compares the complete Barnes inverse with its closed expression.

Physical and shadow CPW poles must be separated BEFORE the conserved d=2
limit. The fixed-contour series and the leading pinch are distinct steps;
one must not infer the inverse from the pointwise unprojected CPW limit.
The [independent limit review](holographic_polyakov_limit_review_20261001.md)
establishes the summability and channelwise contour conditions in detail.

## Cyclic assembly and the contact difference

With S=t, T=s+2D, U=2D-s-t, the fully symmetric half-cyclic prescription
is [1912.07998v2](https://arxiv.org/abs/1912.07998v2), (1.16),(1.20).
The elementary identity

```text
{s(s+2m)+(-s-t)(-s-t+2m)}/2
 = s(s+t)+t(t-2m)/2
```

reduces it to a pole-only three-channel sum plus the single full constant
b_P=2D A W. At D=3/2, b_P=-192/pi^2. In finite numerical sums W must also
be truncated; otherwise the algebra is testing different objects. The
infinite sum W is evaluated by Gauss' identity, not a fitted constant.

Only AFTER constructing this amplitude do we compare it with the old
minimal-EFT input. That input's full constant is -3C0=-216/pi^2. Their
difference is 24/pi^2, equivalent to an added potential coefficient
lambda=-12pi in the convention G lambda phi^4/4!. This coupling describes
the alternative prescription; we do not add it to the physical baseline.
Within the stated degree-one spin-two ambiguity, full crossing symmetry
leaves one constant. This is not a theorem excluding higher-derivative EFTs.

## Lowest scalar projection without fitting

Project the bare pole-only amplitude before adding b_P. In the direct
channel, q=t/2 and

```text
J(q)=Gamma(q)^4/Gamma(2q),
T(q)=q^2(q+1)/[2(2q+1)],
A(q)=8D^2 J(q)T(q)S_D(2q)/Gamma(D)^2.
```

The double and simple poles of Gamma(D-q)^2 give K_direct=-A(D) and
a_direct=-A'(D)-2 EulerGamma A(D). Gauss summation supplies S_D(2D) and
its q derivative; symbolic substitution at D=3/2 gives

```text
K_bare_direct=-9/4,
a_bare_direct=-93/8+18log(2).
```

The complete known stress block is subtracted, including the q=1 pole
and leading pinch. Neither is silently assigned to the scalar coefficient.
In each crossed channel, the beta=0 residue and leading pinch give

```text
K_bare_cross=-9/2,
a_bare_cross=-9+72L/pi.
```

The derivative of alpha*beta contributes to a, although it vanishes in
the leading logarithmic residue. The same previously reviewed contour
functional is reused here, now acting on independently reconstructed input.

One full constant b contributes K=-bJ(D) and
a=K[4psi(D)-2psi(2D)+2 EulerGamma]. At D=3/2 this ratio is 5-8log(2),
so b_P adds K=6. Assembling the three channels gives the frozen prediction

```text
K_P=-21/4,
a_P=3/8+144L/pi-30log(2),
I_P=213/8+144L/pi-72log(2).
```

This exactly equals the minimal-EFT invariant. The formal VMFT difference
is 141/8+144L/pi, strictly positive by the earlier rational certificate.
Using that certificate reuses a proven integral enclosure, NOT a new
independent integration. The [residue review](holographic_polyakov_residue_review_20261001.md)
independently challenges the construction and scalar projection.

The result is an independent amplitude-input check and a contact-prescription
identification, not a new entropy state, a changed gravity equation, a proof
of novelty, or an all-orders bulk quantum calculation.
