# Global Isolated Join: Argument and Scope

This extends the [actual pre-boundary join](holographic_bulk_join_argument_20261004.md).
The source, corrected complete TT covariance, observation-first ordering,
Wick factors and six covariant components remain fixed. The computed
quantity is J_F without the3G multiplier, not an entropy or observable.
The [protocol](holographic_bulk_global_protocol_20261004.md) preserves
prospective thresholds and failed attempts. The [independent review](holographic_bulk_global_review_20261004.md)
derives the domains, tail bounds and necessary full-fold terms. Its
analytic checks are distinct from the parent's numerical checks.

## Complete Scalar Kernel

Set x=(1+Z)/2, d=x(x-1), S=sqrt(x)sqrt(x-1),
R=log(sqrt(x)+sqrt(x-1)). The exact hypergeometric reduction is

```text
g=3(2x-3)/(32pi x^2 S)-3(4d+3)/(64pi d^2)
  +9(2x-1)R/(64pi S^5).
```

Separate roots matter: their product is NOT the principal sqrt(d).
Fifty-digit comparisons with the original hypergeometric expression and
its first two derivatives check the identity on both complex banks.
For real positive Rindler time the upper causal value is Z+i0.
The direct discontinuity is the previously qualified one. Below Z=-1,
S is negative real and the logarithm jumps by i*pi, giving

```text
i Disc g=9Z/[2(Z^2-1)^(5/2)], Z<-1.
```

Resetting principal branches after a complex modular winding is NOT
authorized by this real-time formula. The full modular contour remains
a separate calculation with bank tracking.

## Raw Tensor and Finite Parts

Use p=partial_x Z, q=partial_y Z, M=partial_x partial_y Z, not a parallel
propagator with apparent1/(1+Z) poles. In the five raw structures
`gx gy, pp qq, MM+MM, gx qq+pp gy, (Mp+pM)q+...`, the coefficients are

```text
B1=[d^2 gxx+4d Z gx+(12d+1)g]/3
B2=-[96g+32Z gx+(2Z^2-1)gxx]/48
B3=-[2d^2 gxx/3+8d Z gx/3+(8d+1)g]/2
B4=-[48g+16Z gx+(Z^2-1)gxx]/48
B5=[48Zg+(16Z^2-4)gx+(Z^3-Z)gxx]/48,
d=(Z^2-1)/4.
```

Here gx,gxx mean scalar derivatives with respect to x=(1+Z)/2,
not observation metric components. Substitution from the old geodesic
basis cancels its spurious denominators identically for arbitrary g.
The complete scalar has half-integer singular parts plus a regular
analytic part at each endpoint; its apparent integer poles cancel.
This can also be seen by setting x=w^2 at zero (R=i*pi/2-i*asin(w))
and x=1+w^2 at one (R=asinh(w)). Differentiation and the polynomial raw
coefficients introduce no free integer-pole delta contacts. Canonical
half-integer extensions, not pointwise timelike integration, fix the
endpoint distribution.

The common direct weight is (1+Z)^(-9/2)(1-Z)^(-5/2).
With D=Z^2-1 its five smooth numerators divided by8pi are

```text
D^2(2Z^3+4Z^2-3Z-2)
-(4Z^5+8Z^4-12Z^3-32Z^2+59Z-30)
-D^2(2Z^3+4Z^2-Z-6)
-D(2Z^3+4Z^2-7Z+6)
D(2Z^4+4Z^3-3Z^2-10Z+10).
```

Below Z=-1 the weight is (Z^2-1)^(-9/2); numerators divided by8 are
`(-3ZD^2,-15Z(2Z^2+5),-3ZD^2,15ZD,3D(3Z^2+2))`.
Analytic continuation of beta integrals gives exact rational multiples
of pi for the direct Chebyshev moments. Their first nine values/pi are
`0,0,0,0,0,0,32,-128,448`. A gamma denominator pole means zero.
For the reflected sector use Z=-1/(1-v), v in[0,1]: the residual weight
is v^(-9/2), and the smooth numerator includes
(1-v)^7/(2-v)^(9/2). Its v=1 limit is zero by the reflected tail bound.
Integrals of each power v^k are exactly2/(2k-7).

## Domains and Critical Endpoint

At positive T>arccoth(rx), set kappa^2=(rx^2-1)sinh^2(T)-1,
B=sqrt(rx^2-1)cosh(T). The full causal initial-slice domain is
Z<=1, theta real, with

```text
X0=[B sqrt(kappa^2+Z^2)cosh(theta)-rx Z]/kappa^2
X2=[rx sqrt(kappa^2+Z^2)cosh(theta)-B Z]/kappa^2
X1=sqrt(kappa^2+Z^2)sinh(theta)/kappa
r=sqrt(1+X2^2), Y=Yx+atanh(X1/X0)
r dr dY=X2/kappa dZ dtheta.
```

All of this domain has X2>0, so no wedge-complement subtraction is
needed. The independent review bounds the contracted negative-Z tail
by C|Z|^-5 sech(theta), including integrable endpoint numerator
derivatives. These are asymptotic rates, not certified constants.

Exactly at T=arccoth(rx), use0<Z<=1, w real:

```text
X0=[rx^2(1+w^2)+Z^2]/(2rx Z)
X2=[rx^2(1+w^2)-Z^2]/(2rx Z), X1=w
r dr dY=X2/Z dZ dw.
```

There is no reflected sector at this time. The rescaling retains the
angular region that expands in unscaled horospherical coordinates.
Write Csrc=sum_j w_j(2ch_j^2+1)/(8sh_j^5),
L=[(1+a^2)cosh(Yx)+1-a^2]/(2a), A=Csrc/L^3.
As Z tends to zero, r=rx(1+w^2)/(2Z)+O(Z), Y=Yx+O(Z),
F0=A/r^3+lower orders. The leading T5 contraction has integrated endpoint

```text
critical_smooth(0)=-15 A/rx*(1,1/N,0,1/N^2,0,0), N=rx^2-1.
```

For example, its tt density is -15A/[pi rx(1+w^2)]; the integral is
exact, not a fitted endpoint. The review independently obtains
-15 f_infinity/(8rx), with f_infinity=8A. Other raw structures are
subleading. The remaining critical weight is (1-Z)^(-5/2), so its
finite-part moments are again exact rationals. Setting this smooth
endpoint to zero produces divergence despite a small trace residual.

## Numerical Independence and Limitations

Extended-precision source evaluation, direct contracted tensor rows and
cosine transforms repair amplification in the ordinary-double spectral
calculation. Source quadrature nodes remain double precision, separately
refined; extended arithmetic is not an arbitrary-precision certificate.
Wrong relative-Y parity and a zero critical endpoint remain callable
diagnostic branches. Neither failure changes the fixed physical source.

The independent finite-regulator strip integrates the complete complex
kernel, not its discontinuity polynomials, with theta in[-4,4] and
Z in(-infinity,1.3]. It uses F0 gradients, not finite-cap endpoint jets.
It approaches the finite-part result on this SAME strip as eta shrinks;
finite-eta error is not zero or fitted away. The strip is not a full
angular domain, and this check is not a proof of the full cap-fold limit.

## Full Fold: Next Obligation

The review's exact regulated identity sets A=int_E U:H[F] and Q=L A,
where L U is the TT projector, not a tensor identity delta. With the
previous bare-current ordering and V=H[c],

```text
int_D A:H[c]=int_boundary(D)[32piG omega_P(A,H[c])+Q grad(c)].
```

All region labels, faces and contour weights are retained. Dropping
Q or converting to homogeneous Einstein modes is invalid. A concrete
causal scalar endpoint contact has one-sided transform
`(pi/4) z lambda^2 K2(lambda z)=pi/(2z)-pi z lambda^2/8+...`.
Its advanced/retarded cancellation is lost under a vertex time window.
The review identifies an explicit smeared boundary remainder R_epsilon
in equation(24). Proving that it vanishes in the required common weak
limit, including the mixed radial term, is the NEXT task. The separated
Euclidean boundary coefficient alone does not prove that interchange.

Infinite modular boost, counterterm currents, edge/corner charges,
interacting state normalization and matter terms remain required ledger
entries. This batch does not finish Figure4(a), renormalized orderG,
the theory of everything, or any empirical discovery.
