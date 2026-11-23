# Affine-mixture replica interaction: source audit

2026-10-01. Bounded sidecar; no new method or exhaustive novelty claim.
Read the exchange results, fixed-theory entropy protocol and next-order
ledger. Use the exchange results' later **fixed physical dimension** branch,
Delta = D = 3/2, unit-normalized primary two-point function and c=3/(2G).
This supersedes the bare-mass convention only for this diagnostic.

**Finding:** the parent's compact four-point integral is the appropriate
quadratic relative entropy for the affine primary/vacuum mixture, for
0 < a=theta/2 < pi/2, subject to the stated continuum domain. It does not
require identifying this tangent with a source-prepared pure-state tangent.
The direct primary precedent is already archived: Sarosi and Ugajin,
[1705.01486v3](https://arxiv.org/abs/1705.01486v3), especially sections
3.5-3.7. There is a factor-two inconsistency in its displayed Fisher formula.
The full order-G answer still requires the normalized, all-channel four-point
coefficient and justification of the regulator/perturbation limits.

## Exact Mapping And Factor Audit

Write sigma for the interval vacuum, tau for the primary endpoint and
delta=tau-sigma; rho_epsilon=sigma+epsilon delta. Define
D_rel(rho_epsilon||sigma)=epsilon^2 Q+o(epsilon^2), so D_rel''(0)=2Q.
At a faithful common regulator, use the Hilbert-Schmidt modular operator
Delta_mod=L_sigma R_sigma^(-1) and w=sigma^(-1/4) delta sigma^(-1/4).
The elementary spectral identity fixes conventions independently of sources:

```text
2Q = sum_ij |delta_ij|^2 (log p_i-log p_j)/(p_i-p_j)
   = <w,k(log Delta_mod)w>,                 k(t)=t/[2 sinh(t/2)],
k(t) = integral_R du (pi/2) sech^2(pi u) exp(iut),
Q = (pi/4) integral_R du sech^2(pi u) C(u),
C(u) = <w,Delta_mod^(iu)w>.
```

The diagonal spectral quotient is 1/p_i. This is a normalization check,
not a recomputation of the parent's interaction response.
The seed's equations (2.6)-(2.8), with its K=-log(sigma)/(2pi), give

```text
tau = N e^[-(pi-a)K] V e^(-2aK) V e^[-(pi-a)K],
Tr exp(-2pi K)=1,     N=<V(pi-a)V(pi+a)>^(-1).
```

Consequently each copy of the tangent supplies a **bilocal ket/bra pair
minus the identity**. Sandwiching by sigma^(-1/4), gluing two copies and
flowing one gives pairs separated by half a modular thermal circle.
Both single-pair expectations are one: tangent subtraction gives
F-1, not the connected four-point function alone at finite G.
Here F is defined in the 12-34 frame by
`<V1 V2 V3 V4>=<V1 V2><V3 V4> F(z,zbar)`.

For s=2pi u and R=exp(s), the parent's holomorphic representative is

```text
w1=e^(ia), w2=e^(-ia), w3=-R e^(ia), w4=-R e^(-ia),
z=w12*w34/(w13*w24)=4R sin^2(a)/(1+R)^2.
```

Lorentzian modular continuation treats the antiholomorphic coordinates
independently: their corresponding scale is R^(-1), with conjugated angular
phases. It gives the same zbar=z. Thus the displayed points can be used as
a Euclidean representative of the reduced cross-ratios; complex conjugation
of all points is not itself the Lorentzian modular-flow prescription.
The ordered contour, continuously connected to u=0, fixes the sheet.
For this spinless static primary, C(u)=F(z,z)-1 is even. Therefore

```text
Q(a) = integral_R ds [F(sin^2(a) sech^2(s/2),same)-1]/[8 cosh^2(s/2)]
     = (1/2) integral_0^1 dx [F(z,z)-1],
z=sin^2(a)(1-x^2),       x=tanh(pi u) on u>=0.                 (A)
```

Source inspection: footnote 3 and (3.11),(3.36) explicitly use the affine
mixture. Equations (3.19)-(3.21) give minus the integral in (A) as the
quadratic entropy coefficient; (3.20) fixes the block as an OPE-block
two-point function. Equation (3.37) labels the same integral D_rel''(0),
despite its first equality containing `2 Tr(delta deltaK1-sigma deltaK2)`.
**No block redefinition repairs this:** its last line needs twice the
displayed integral, or must instead be labeled Q. Checked extracted text
and visually inspected archived PDF page 20 (printed p.19). The parent's
1/8 kernel is the coefficient convention, consistent with (3.19)-(3.21).
The [published PDF](https://inspirehep.net/files/51277813d50f51557c53eb204a2eaa01)
was also inspected as searchable text; no erratum search was performed.

Independent checks of (A): generalized free factorization gives
`F-1=z^(2D)+(z/(1-z))^(2D)`. At D=3/2, its leading contribution is
`sin^6(a) integral_0^1 (1-x^2)^3 dx = (16/35) sin^6(a)`, hence
`Q=theta^6/140+...`. The parent reports agreement with its older spectral
quadrature at four a values to approximately 2e-13; this sidecar did not
rerun that computation. The stress block has
`F1=(8h^2/3)z^2+O(z^3)`, so (A) gives
`Q1=(2h^2/45)theta^4+...=theta^4/40+...` at h=3/4.

## Domain, Spin And Replicas

The seed's (3.10), section 3.7 and appendix C restrict this contour to
a<pi/2. The quarter-sandwiched density has evolution gaps pi/2-a;
at a=pi/2 the pairs collide at u=0. In the free D=3/2 test,
`(z/(1-z))^3` becomes proportional to x^(-6). Extending (A) past this point
by its apparent symmetry under a -> pi-a is invalid. Work on a compact
subinterval below pi/2 and establish the needed continuum modular-vector
and integrability limits; a finite quadratic coefficient does not imply
a convergent all-orders epsilon series. Interchanging the G expansion and
the integral needs control as x -> 1 (z -> 0), including anomalous-dimension
logarithms. No such uniform interacting bound is supplied here.

Setting zbar=z **does not project onto spin zero**. All allowed even-spin
exchanges and descendants remain, including both stress chiralities. Nor
does it discard crossed Witten diagrams: F1 must be the full identical-real-
scalar correlator. A vacuum Virasoro block or the number-channel binding
matrix element alone is insufficient.

For an explicit replica check, put B_j=normalized primary ket/bra insertion
on sheet j. Linearity of state preparation gives, at integer n,

```text
Tr rho_epsilon^n / Tr sigma^n = < product_j [1+epsilon(B_j-1)] >_n,
A_n = n(<B_0>_n-1),
B_n = (n/2) sum_(j=1)^(n-1) <(B_0-1)(B_j-1)>_n,
[epsilon^2] log(Tr rho_epsilon^n / Tr sigma^n)=B_n-A_n^2/2,
Q = partial_n B_n|_(n=1).
```

The last equality uses A_1=0 and exactly affine modular energy. There are
two selected sheets, not four independent replicas or a 2n-point endpoint
entropy calculation. Section 3.6, particularly (3.31)-(3.35), relates the
pair sum to the same half-circle modular kernel. For the static 2d primary,
[2107.07516v3](https://arxiv.org/abs/2107.07516v3), (2.9)-(2.14), supplies
the explicit genus-zero uniformization and external Jacobians. Those
equations were inspected in the existing archive. The BKM derivation fixes
the continuation; arbitrary interpolation of integer replica data does not.

## What Tree Exchange Includes

At fixed physical D and unit two-point normalization, write
`F=F_GFF+G F1+O(G^2)`. The disconnected pairings have no order-G correction.
Thus, conditionally on the limit interchange,

```text
Q1(a) = (1/2) integral_0^1 dx F1(sin^2(a)(1-x^2),same).       (B)
```

For the specified Einstein theory with a minimally coupled quadratic real
scalar action, F1 is obtainable from the renormalized tree graviton-exchange
four-point function with every external pairing, the stipulated boundary
conditions and all required boundary/local terms. If the EFT has an
independent order-G scalar contact coupling, its diagram is also required;
minimal gravitational coupling alone does not fix that coupling. Two-point
self-energy effects are absorbed by the fixed-D/unit-residue conditions.
With bare mass held fixed instead, differentiating the disconnected
correlator contributes `D1 partial_D Q_GFF`; it cannot be dropped.

**Metric/QES answer:** the complete boundary correlator calculation of (B),
evaluated holographically on the vacuum interval cover (or its uniformized
AdS filling), computes the combined boundary Hessian. Its bulk metric,
constraint and surface effects are encoded in that observable, so separate
ledger terms must not then be added to it. This is an inference from the
exact boundary identity and the full AdS/CFT correlator dictionary, not a
claim that an isolated matter exchange or fixed-wedge bulk entropy includes
them automatically. [Dong and Lewkowycz, 1705.08453v3](https://arxiv.org/html/1705.08453v3),
(4.3)-(4.7),(4.11)-(4.14),(5.4), explicitly connect replica variations to
generalized entropy/extremality and retain surface terms in relative entropy
beyond leading bulk order. Inspected these equations and surrounding text;
their graviton-boundary discussion retains qualifications.

The initially requested archive,
[Bhattacharya and Parrikar, 2512.11754v2](https://arxiv.org/abs/2512.11754v2),
was inspected first: sections 1.1, 3.3, 4.1-4.4; (3.40),(3.44),
(4.2)-(4.13),(4.24)-(4.41),(4.55),(4.68)-(4.73), and closing caveats.
Its double-trace Euclidean source prepares a pure state, with tangent
`Tr_complement(|chi><0|+|0><chi|)`, not our
`Tr_complement(|1><1|-|0><0|)`. Its matter is non-coherent; single-trace
coherent preparation is a separate comparison. Equation (4.8) denotes the
second derivative, not Q. Its selected s-channel contribution reproduces
canonical energy and QES displacement via contour boundary terms. Other
diagrams and cancellation of the bulk stress term in (4.68) are explicitly
left unevaluated. It supports the mechanism, not completion of our result.
[Lashkari, 1508.03506v3](https://arxiv.org/html/1508.03506v3), section II
and (9), likewise concerns a pure superposition tangent and is not the
affine-mixture two-point shortcut. That section was inspected directly.

**Exact remaining input:** supply F1(z,z) on 0<z<=sin^2(a), including its
normalization, all channels, renormalization conditions and endpoint control,
then apply (B). A binding energy fixes only selected OPE logarithms, not
this function. No additional source-to-mixture tangent identification is
missing for the static primary. A smeared/time-dependent one-particle
endpoint instead needs its own four-leg preparation smearing and ordering;
the compact static cross-ratio formula has not established that extension.
No full finite-G bulk entropy or regulated interaction computation is claimed.
