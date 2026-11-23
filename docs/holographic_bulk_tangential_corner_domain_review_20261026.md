# Tangential corner domain: a usable post-front residual repair

2026-10-26. Completed bounded independent sidecar. Only this file is edited.

**Core construction:** finite tangential truncation by itself need not
produce the weighted forcing norm. For the ALREADY selected zeroth
corner profile, a concrete post-front correction cancels its z and z^2
residuals, has zero initial Cauchy data, and leaves a time-integrable
weighted forcing. This changes an approximation and its retained error,
not the physical source or boundary condition. The full retarded error
map into TD8 remains to be established.

## 1. The finite-N obstruction is conditional, not a divergence theorem

Use the complete divided tensor operator L and the selected profiles
from the parent/action ladder. For
q_N=sum_(n=0)^N z^(3+n) u_0^(n)(x) f_n(T/z), its exact residual is

```text
L q_N=z^(N+2)u_0^(N+1)(B_x f_N-f_(N-1))
                         -z^(N+3)u_0^(N+2) f_N.        (TC1)
```

If the selected f_N has a nonzero leading tangent coefficient
f_N(r)=r^(N+1)a_N+lower powers, the first term is
z T^(N+1)u_0^(N+1) B_x a_N. B_x is injective on the two-dimensional
tangential tracefree A block: it maps its a,b to the two mixed slots.
Unless that coefficient vanishes or another retained piece cancels it,
the squared z^(-5/2)-weighted forcing integral diverges as int z^-3 dz.
The second term also has a z^2 contribution, logarithmically divergent
in the same squared norm unless cancelled. The pre-front increase in
the explicit powers of z therefore does not establish post-front
integrability at any finite N.

This does NOT prove a_N nonzero, nor exclude cancellations between the
full original peeled sectors. It is not a proof that all-order summation
is necessary: one can instead repair the low boundary residual directly.

## 2. Use the already selected zeroth model, not an unproved ladder limit

Let f=f_ref be the unique fast reflecting zeroth profile selected in
[CA8](holographic_bulk_corner_evolution_action_review_20261026.md).
It is embedded in all six tensor slots, with T_b=-U. Regular-singular
infinity gives, for r>=2,

```text
f(r)=r a+b log r+c+e(r),
a in the tangential A block,  b,c in the mixed V block,
|D_r^j e(r)| <= C_j r^(-delta)(1+log r)^m,
delta=Delta-3=sqrt(5)-2>0, D_r=r partial_r,              (TC2)
```

for each fixed finite j needed below. The scalar fast branch has power
r^(-delta); the next integer descendants are at most r^-1 times
finite logarithms. The leading A root has no logarithm; the V logarithm
is the possible resonance forced by that A coefficient. TC2 follows
from the selected model's full Frobenius expansion, not from the weaker
bound |f|<=Cr log^m r alone. The constants a,b,c are fixed connection
coefficients of this same model. Their numerical values and nonvanishing
are not needed in the construction.

Put u=u_0=3kappa A(x) for the actual reflected order-three source coefficient,
and q_0=z^3 u(x)f(T/z). Its exact residual is

```text
R=Lq_0=z^2 u' B_x f(T/z)-z^3 u'' f(T/z).                (TC3)
```

This is the original coefficient with all its x dependence. No new
center function or source is chosen. Its finite ordinary x derivatives
are in L2 and bounded by the source estimates.

For T>0 use l=log(z/T). In the region z<T/2, TC2 gives

```text
R=z R_1+z^2(R_2L l+R_20)+R_>,
R_1=T u' B_x a,
R_2L=-u' B_x b,
R_20=u' B_x c-T u'' a.                                 (TC4)
```

The omitted terms have at least power z^(2+delta) at fixed T, with
controlled powers of T and log(T/z). Merely saying O(z^3) would be
incorrect because delta is less than one.

## 3. Explicit cancellation by a zero-data correction

Let C=diag(0,0,3,3,4,4), and I_4=C-8I. The latter is invertible in
EVERY slot. Define, retaining all mixed tensor components,

```text
V=R_1/4,
P_2L=R_2L+B_T partial_T V+B_x partial_x V,
P_20=R_20-B_T V/T,
W_L=-I_4^(-1) P_2L,
W_0=I_4^(-1)(6W_L-P_20),
p=z^3 l V+z^4(l W_L+W_0).                              (TC5)
```

V is in the mixed block since B_x a is mixed. With E_C=-D_z^2+2D_z+C,

```text
E_C(z^3 l V)=-4z^3 V,
E_C[z^4(l W_L+W_0)]
 =z^4[I_4 W_L l+I_4 W_0-6W_L].                         (TC6)
```

The first term cancels z R_1 in the divided operator. Its B_T/B_x
derivatives produce precisely the two P_2 terms in TC5, including
partial_T l=-1/T. The order-four term cancels those z^2 terms.
Thus the full coupled time connection has not been dropped.

Choose a fixed smooth theta(r), zero for r<=2 and one for r>=3, and use
q_app=q_0+theta(T/z)p. This correction vanishes in an open neighborhood
of T=0 for every fixed z>0 and has zero initial Cauchy data. It is
supported away from the model front r=1, so it creates no sharp
characteristic-interface contact. The inherited slow traces stay zero;
the added powers are fast mixed z^3 log(z) and order-four terms.
Its role is an auxiliary approximation with an exactly retained forcing,
not an additional physical counterterm.


## 4. The corrected post-front forcing is time-integrable

Let F_app=L[q_0+theta(T/z)p]. For T>0 and z<T/3, the uncancelled
fractional part of TC4 is controlled by e(T/z). In particular,

```text
int_0^(T/3) z^-1 |e(T/z)|^2 dz
 =int_3^infinity r^-1 |e(r)|^2 dr < infinity,             (TC7)
```

since delta>0. This is the crucial strict margin. The remaining terms
from -z^3 u'' f have weight integral
int_0^(T/3) z (1+log(T/z))^(2m) dz=O(T^2).
Differentiating p produces only the following types at the worst order:
z^3 u'/T, z^3 T u''', z^4 u'/T^2, z^4 u''/T, and
z^4(u'''+T u'''') times finite powers of log(z/T).
Their z^(-5/2)-weighted L2 norms on z<T/3 are respectively bounded
by constants times ||u'||, T^2||u'''||, ||u'||, T||u''||,
and T^2||u'''||+T^3||u''''||.

On the transition T/3<z<T/2, derivatives of theta cost T^-1 or T^-2.
There p=O(T^4 u'+T^5 u'') and its first derivatives are
O(T^3 u'+T^4 u''). The weighted volume has square-root scale T^-2,
so the commutator is bounded by C(||u'||+T||u''||), not an inverse
power of T. No front derivative at r=1 is differentiated by theta.

Together,

```text
||z^(-5/2)F_app(T)||_(L2(dx dz; z<T/2))
 <= C [||u'||_2+T||u''||_2+T^2||u'''||_2+T^3||u''''||_2].
                                                               (TC8)
```

For T/2<z<z_* the original model f is bounded, including its front.
Its residual TC3 has the earlier bound
C[||u'|| sqrt(log_+(z_*/T))+z_*||u''||], with harmless bounded
terms when the region is empty. This logarithm is integrable in T.

A radial cutoff equal to one for z<z_* and zero above 2z_* can be
applied, taking 0<T<T0<z_*/2. Its derivative support then has T/z<1/2,
away from the model front, and contributes only a bounded forcing
controlled by finitely many u derivatives. Consequently the entire
cutoff approximation satisfies the concrete estimate

```text
int_0^T0 ||z^(-5/2)L q_app(T)||_L2(dx dz) dT
                      <= C_(T0,z_*,f,theta) ||u||_H4(R). (TC9)
```

The original coefficient u=3kappa A supplies this H4 norm. No new heat
parameter, center source, regulator or high-frequency truncation was used.

The correction has zero Cauchy data also in the base energy sense:
on its support z<T/2, its value and first derivatives give
E_0-like norm O(T^3||u'||+T^4||u''||+...) as T tends to zero.
This checks that no extra initial boundary delta was silently inserted.
It is NOT a claim that p belongs to the beta=2 energy space at positive
time: its mixed z^3 log(z/T) term generally does not. That stronger
requirement is unnecessary for TC9.

The value q_app is locally L6 on this small Poincare slab, including
the front and the lower boundary, with whole-line x integration.
The worst model boundary value is z^2 times finite logarithms; the
correction is faster. u and its needed derivatives have the appropriate
L2/L-infinity bounds from H4. This is an explicit approximate field,
not an L6 theorem for the actual cap.

## 5. Exactly what remains for the original response

This construction improves the selected zeroth U-family approximation.
It is not the parent f_1 with its nonzero original z^4 initial value,
and it must not be substituted for that initial datum. The missing
order-four and other peeled families remain in the initial remainder
or must be added with their own exact source-compatible data.
The correction is zero-data and so does not alter that bookkeeping.

Writing the exact full cap as q_app+e leaves the SAME reflecting tensor
equation L e=-F_app and the original remaining Cauchy data. TC9 admits
the forcing in the specific weighted L1-in-time norm considered last
interval. It does not prove that this retarded operator maps that norm
and the actual initial remainder into TD8 or the causal B2 domain.
No positive auxiliary energy theorem is being presumed.

Thus the next domain obligation has become an explicit inhomogeneous
mapping estimate, rather than an uncancelled nonintegrable forcing.
The original source/contact/geodesic rows, the Ward constraints of the
full sum, and the physical cut comparison remain intact. q_app and its
error are not asserted separately physical or conserved.

## 6. Parent audit and input receipts

Reviewed the complete parent
[tangential corner argument](holographic_bulk_tangential_corner_argument_20261026.md),
SHA256

```text
1a4ced55eb571c839ab1e3644a0ea1c81c80ebce8de6cdebd6dc4be289481116
```

Accept its exact finite hierarchy/residual and its retained first
descendant datum. Its lowest-front recurrence also checks:
the even indicial coefficient is -m(2m+1), the odd one is
-(m+1)(2m+3), with forcing E_(m-1) and 2E_m+O_(m-1),
respectively. They give the stated factorial E_m and O_m.
The first odd coefficient is -(2/3)c_*; its exponent 3/2 lies below
the homogeneous fractional exponents and cannot be cancelled by them.
These are formal coefficient statements; no convergence of the full
hierarchy or actual-cap front transfer is endorsed.

The formal sinc has multiplier sinh(a k)/(a k), not a bounded trigonometric
multiplier. The parent's explicit scope restriction is correct.
Its finite-N post-front obstruction is conditional on the relevant
coefficient/cancellation, exactly as in section 1 above.

The selected zeroth-profile input is
[the earlier action review](holographic_bulk_corner_evolution_action_review_20261026.md),
SHA256

```text
cf6a923e0049d2c114b585a54d8ae289e0052b3c45e342c293d204b6c4a2725a
```

The use here is limited to its selected fast continuation and its
regular-singular infinity domain. No new reflecting branch was chosen.
TC2 sharpens its stated coarse bound using the same specified fast
indices and diagonal indicial blocks.

The new usable result is TC5--TC9: explicit zero-data repair of the
known selected zeroth profile and a full small-time weighted forcing
bound. It neither requires a proof that its leading A coefficient is
nonzero nor implies actual B2/TD8 convergence.

Operational receipt: the updated AGENTS and checkpoints were read. The
live guard was run before work and subsequent batches; the dedicated
45-second monitor, session 8347, was confirmed live and inspected.
Its last reported reading was 54% at 12:04:49 UTC; the 12:04:23 direct
guard also reported 54%. The monitor was stopped and its exit confirmed
at this checkpoint. No agents, numerical/source campaigns, new scripts,
or frozen-file edits. Nine displayed labels are unique, code fences
balance, and local links resolve. No numerical connection coefficient
was used or certified.


