# Stronger forcing weights for the retained corner approximation

2026-10-26. This extends the preceding explicit post-front repair. It
does not establish a retarded tensor propagation estimate. The actual
source coefficient U(x)=3 kappa A(x) and the selected reflecting model
are unchanged; all omitted initial families remain separately required.

## RV1. The one remaining fractional boundary term

Use the five-component tracefree basis and matrices of the
[tangential argument](holographic_bulk_tangential_corner_argument_20261026.md).
Let delta=sqrt(5)-2, Delta=3+delta=1+sqrt(5), and e_U=(0,0,0,0,1).
The selected zeroth model has the sharpened infinity expansion

```text
f_ref(r)=r a+b log r+c+d r^(-delta)e_U+e_1(r),
|(r d_r)^j e_1(r)| <= C_j r^-1(1+log r)^m, r>=2.     (RV1)
```

Here a is in the tangential block, b,c in the mixed block, and d is
the fixed scalar fast connection coefficient; no numerical value or
nonvanishing is required. This follows from the same regular-singular
system: fast exponents are1,0,-delta; its first-order connection lowers
an infinity power by one, and its second derivative lowers it by two.
The scalar exponent differs nonintegrally from the integer branches.
Its leading eigenvector is e_U and it has no leading logarithm. Integer
branches can have logarithmic descendants beginning at the displayed
mixed power zero. After these terms and the scalar leading term are
removed, the next possible power is at most -1. The bound includes the
finite conormal derivatives used below.

For q_0=z^3 U(x) f_ref(T/z),

```text
Lq_0=z^2 U' B_x f_ref-z^3 U'' f_ref.                  (RV2)
```

The [previous domain construction](holographic_bulk_tangential_corner_domain_review_20261026.md)
adds theta(T/z)p_int, where theta is zero for r<=2 and one for r>=3.
Its explicit z^3 log(z/T) and z^4 terms cancel the z and z^2 pieces
of RV2, including the time connection. In the inner region z<T/3,
the first remaining noninteger term is

```text
R_delta=d T^-delta U' z^(2+delta) B_x e_U
                  =3d T^-delta U' z^(2+delta)e_Vx.    (RV3)
```

All remaining terms from RV1 have at least z^3 times finite logarithms
at fixed T. Their time coefficients must still be estimated as T->0;
fixed-time radial integrability alone is insufficient.

## RV2. An explicit extra zero-data correction

For s=Delta+1 the mixed radial indicial factor is

```text
3-s(s-2)=3-(Delta+1)(Delta-1)=-2Delta,
Delta^2-2Delta-4=0.
```

Consequently set

```text
p_delta=(3d/(2Delta)) T^-delta U'(x) z^(Delta+1)e_Vx,
q_app=q_0+theta(T/z)(p_int+p_delta).                  (RV4)
```

The radial part of Lp_delta is exactly -R_delta. The remaining terms
are explicitly

```text
(3d/(2Delta)) [
 delta(delta+1) T^(-delta-2) U' z^(Delta+1)e_Vx
 -T^-delta U''' z^(Delta+1)e_Vx
 -delta T^(-delta-1) U' z^Delta B_T e_Vx
 +T^-delta U'' z^Delta B_x e_Vx ].                   (RV5)
```

No component or connection is suppressed. The cutoff correction is
zero in a neighborhood of the initial slice for every fixed z>0 and
is supported away from the front r=1. On z~T its size is O(T^4 U'),
and its first derivatives are O(T^3 U'); its base-energy Cauchy norm
tends to zero. Thus it supplies no new initial delta. Its radial power
Delta+1 is fast and introduces no excluded slow trace. This is an
auxiliary approximation with retained forcing, not a physical vertex.

## RV3. Improved integrated forcing norm

Define the weight using ordinary dx dz measure:

```text
F_beta(F)=||z^(-1/2-beta)F||_L2(dx dz).
```

The previous beta=2 estimate is the z^-5/2 norm. For any fixed
2<beta<3, scaling z=T rho on0<z<T/2 gives

```text
F_beta(L q_app(T); z<T/2)
 <= C_beta T^(2-beta) [||U'||_2+T||U''||_2
                            +T^2||U'''||_2+T^3||U''''||_2].       (RV6)
```

For clarity, the e_1 contribution z^2 U'e_1(T/z) requires precisely

```text
integral_0^(1/3) rho^(3-2beta)|e_1(1/rho)|^2 d rho < infinity.
```

RV1 bounds its integrand by C rho^(5-2beta)(1+|log rho|)^(2m),
which is integrable exactly below the sufficient threshold beta=3.
The integer repair's remaining z^3 and z^4 terms satisfy the same
bound. RV5 has the corresponding finite integrals with still faster
radial powers. On the transition T/3<z<T/2, two cutoff derivatives
cost T^-2; multiplying the O(T^4 U'+T^5 U'') correction and the
weighted square-root volume T^-beta again gives T^(2-beta).

For T/2<z<z_* the uncorrected f_ref is bounded, including r=1. Here
integral_(T/2)^z_* z^(3-2beta) dz <= C_beta T^(4-2beta).
The -z^3 U'' term has a bounded radial integral for beta<3.
A fixed upper radial cutoff, with T0<z_*/2, has derivatives supported
away from the model front and contributes a bounded forcing. Combining
these facts and integrating T^(2-beta) at zero proves

```text
integral_0^T0 F_beta(L[chi(z) q_app](T)) dT
                       <= C_(beta,T0,z_*,f,theta) ||U||_H4,
                         2<beta<3.                  (RV7)
```

This is a sufficient open range, not an optimality theorem at beta=3.
The prior repair without p_delta supplied only beta<2+delta for the
remaining fractional term. No claim that d is nonzero is needed for
the improvement; when d=0 the extra correction vanishes.

The approximation still belongs locally to the earlier L6 class; the
added correction has higher radial power and vanishes more rapidly at
the initial corner. The full correction p_int is NOT asserted to belong
to the stronger beta-weighted instantaneous energy space.

## RV4. Initial remainder compatibility and remaining obligation

For reference define

```text
N_beta(r)^2=integral [z^(-1-2beta)(|r_1|^2+|d_x r_0|^2+|d_z r_0|^2)
                                     +z^(-3-2beta)|r_0|^2] dx dz.
```

The proved initial-radial remainder r_0 in z^(4+eta)H_b^1, with its
ordinary first time and x derivatives in the same weighted class, admits
N_beta for every beta<3 (indeed the radial condition allows beta<3+eta).
In dz/z measure its worst term is z^(-2-2beta)(|D_z r_0|^2+|r_0|^2).
After inserting z^(4+eta), its extra factor is z^(6+2eta-2beta), bounded
at zero in this range. This uses the full earlier peeling of a,c,gamma,
forced z^3 and z^4 jets; q_app alone has NOT performed all that peeling.
The source-preserving approximants must use that same stronger topology.

RV7 and this initial norm make a stronger retarded estimate testable.
They do not prove it. The original error must still be evolved with the
complete remaining Cauchy data and forcing, in the inherited reflecting
realization. Neither a universal positive tensor energy bound nor a
compact-tested distribution implies the needed TD8 tail norm.

The literature search revisited
[Vasy's scalar AdS wave theorem](https://arxiv.org/abs/0911.5440) and
[Enciso--Kamran's Einstein problem](https://arxiv.org/abs/1412.4376).
Neither is imported as a theorem for this unrestricted harmonic tensor
operator. RV1--RV7 are derived from the locally frozen equations and
the previously selected model, not from those papers. No new physics,
full order-G entropy or state identification is claimed.
