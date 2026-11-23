# Finite Quadratic Shape and Pullback Ledger

October 4, 2026. Completed bounded internal AI mathematical review, not
external peer review. Only this new document is written. Frozen reviews,
parent scripts and numerical reports are not modified or executed.

## Decision

The regular AdS3 metric gives the normal Jacobi operator
`J=1-partial_Y^2`, not a gradient-only operator. With the independently
qualified leading canonical matter shape derivative, the decaying
linearized QES displacement is exactly

```text
v^p=-k F_m,       v^m=-k F_p,       k=-3G/sqrt(2).              (1)
```

These are the normal components of `V=-(k/2)grad F`. They follow from
the combined area and matter force; no QES condition is used to set the
matter coefficient. For the actual compact source, the quadratic
coefficient of the shape correction RELATIVE TO THE SAME FUNCTIONAL
AT FIXED X is

```text
C_shape,on = -k^2/(8G) integral_R dY
                         (F_p F_m + F_pY F_mY).                (2)
```

The corresponding second derivative is `2 C_shape,on`. This is only
the leading order-G shape-dependent difference. It is not the whole
quadratic generalized entropy, whose fixed-X second metric, state and
counterterm contributions remain present.

In this ledger `Q2=integral V.delta s` is ONE mixed contribution, not
the whole stationary shape correction. The complete coordinate-flow
pullback must change the second metric variation as well as the first.
Finite endpoint terms are displayed below, before the actual-source
exhaustion removes them. Neither (2) nor this coordinate identity proves
a charge cancellation or identifies the physical selected diagram.

## Conventions and Inputs

The background metric in coordinates (p,m,Y) is

```text
g_YY=1+pm,             g_pm=(2+pm)/(4(1+pm)),
g_pp=-m^2/(4(1+pm)),   g_mm=-p^2/(4(1+pm)),   g_aY=0.
X0: p=m=0,            g_pm|X0=1/2,          g_YY|X0=1.        (3)
```

All metric first derivatives vanish on X0. The coordinate Y is proper
length there, and its null normal frame is parallel. Normal indices
`a,b` run over p,m. Write `[Z]=Z(Y_+)-Z(Y_-)` on a finite interval I.
A prime means `partial_Y` at X0, not a normal derivative.

Use the Taylor convention

```text
g(lambda)=g0+lambda h+(lambda^2/2) j+O(lambda^3),
h=k H[F],     H_ab[F]=nabla_a nabla_b F-g_ab F,
(Box-3)F=0,   k=-3G/sqrt(2),
S_bulk(lambda,X)=S_bulk(0,X)+lambda S1(X)+O(lambda^2),
s_a(Y)=delta S1/dX^a(Y)=k F_a/(8G).                            (4)
```

Here j is the second metric derivative, not the boundary source. The
source is the actual smooth gapped compact preparation. The entropy
input is precisely the canonical, leading free-state result of the
[entropy-shape review](holographic_bulk_entropy_shape_review_20261004.md),
including its cut-prescription qualification. No new proof of that
input, regulator-independent extension, or cocycle limit is asserted.

The physical normal displacement and h are both O(G). We retain
shape-dependent terms of order G in the coefficient of lambda^2.
The vacuum bulk-entropy shape Hessian and the metric-induced correction
to its shape force give O(G^2) here. This power counting assumes a
fixed renormalized Newton constant and an O(1) matter sector; divergent
area counterterms must already be assigned consistently to the area
coupling. They cannot be discarded and then counted again as matter.

## Direct Area Taylor Expansion

First take the normal graph p=lambda v^p(Y), m=lambda v^m(Y), with
Y unchanged. Direct substitution of (3) gives

```text
g0(Xdot,Xdot)=1+lambda^2(v^p v^m+v^{p prime}v^{m prime})
                +O(lambda^4),
B(v)=integral_I (v^p v^m+v^{p prime}v^{m prime}) dY,
A[g0,X_lambda]=A0+(lambda^2/2)B(v)+O(lambda^4).
Thus A''[g0,X_lambda]|0=B(v).                                 (5)
```

In particular the `v^p v^m` term comes from evaluating g_YY at the
moved surface. It survives for constant v on an interior plateau.
Terms involving g_pp and g_mm start at fourth order for this graph.

For a general first metric variation define

```text
M_h(v)=integral_I [h_aY v^{a prime}+(1/2)v^a partial_a h_YY] dY,
f_a[h]=(1/2)partial_a h_YY-partial_Y h_aY,
M_h(v)=integral_I f_a[h]v^a dY + [h_aY v^a].                   (6)
```

The normal-graph area expansion is then

```text
A'[g_lambda,X_lambda]|0=(1/2) integral_I h_YY dY,
A''[g_lambda,X_lambda]|0
 = integral_I [(1/2)j_YY-(1/4)h_YY^2] dY+B(v)+2M_h(v).        (7)
```

This fixes all mixed-derivative factors. In particular M is the mixed
area derivative, not twice that derivative. The first integral in the
second line is the second area derivative at fixed X0 and is not zero.

Integration by parts in the bilinear variation of B gives the interior
normal force

```text
delta B(v)=integral_I [(Jv^m)delta v^p+(Jv^p)delta v^m] dY
              +[v^{m prime}delta v^p+v^{p prime}delta v^m],
J=1-partial_Y^2.                                               (8)
```

This is a Lorentzian normal Hessian: it is not positive on arbitrary
timelike deformations. On the actual time-reflection-even spatial
sector v^p=v^m it is positive with fixed or decaying endpoints.
Calling a general Lorentzian stationary surface a minimum would be
incorrect.

## Descendant Metric Force and QES Equation

It is necessary to differentiate the connection before restricting
normal derivatives to X0. In (3),
`partial_a Gamma^b_YY|X0=-delta_a^b`. Hence

```text
h_YY=k(F''-F),        h_aY=k F_a',
partial_a h_YY=k F_a'',
f_a[h]=-(k/2)F_a''.                                           (9)
```

In the third expression the derivative of the Christoffel symbol in
the scalar Hessian cancels the derivative of `-g_YY F`. Differentiating
only the restricted value `h_YY|X0=k(F''-F)` as though it were an
identity off X0 would incorrectly leave an extra `-k F_a` term.

Subtract the generalized entropy at fixed X0 in the SAME metric and
state family. Its normal-graph quadratic coefficient is

```text
C_I(v)=B(v)/(8G)+M_h(v)/(4G)+integral_I s_a v^a dY.            (10)
```

The entire fixed-X second derivative, including j and the intrinsic
second state variation, cancels in this difference. It has not been
computed or shown to vanish. After integrating the mixed term by parts,

```text
C_I(v)=B(v)/(8G)+k/(8G) integral_I (J F_a)v^a dY
                       +k/(4G)[F_a' v^a].                     (11)
```

For fixed endpoint variations the linearized QES equation is

```text
J(v^m+k F_p)=0,       J(v^p+k F_m)=0.                          (12)
```

Equivalently, with mean-curvature convention `K=nabla_e e`, the
normal shape curvature variation is `delta_v K_a=-g_ab Jv^b`,
the fixed-curve metric curvature variation is `delta_h K_a=-f_a[h]`,
and `-(delta_v K_a+delta_h K_a)/(4G)+s_a=0` reproduces (12).
This checks the force sign independently of a coordinate gauge name.

On the complete geodesic, the decaying boundary condition removes the
two homogeneous solutions e^Y and e^(-Y), proving (1). On a finite
interval, (1) solves the interior equation but its actual endpoint
values must be supplied; zero finite-endpoint Dirichlet data would
generally require an additional homogeneous solution. Such a finite
problem is not silently identified with the complete surface.

In conformal first-order gauge `gamma=h+Lie_V g0=-k F g0`, the
fixed-curve metric force is `f_a[gamma]=-k F_a/2`. Thus
`f_a[gamma]/(4G)+s_a=0` at X0. This is quantum stationarity to the
order retained, not classical extremality: the corresponding fixed-X
mean curvature is `k F_a/2`, generally nonzero.

## Stationary Shape Ledger and the Two Charges

Let

```text
I0=integral_R F_p F_m dY,       I1=integral_R F_p' F_m' dY.
```

With decaying endpoints, evaluation at (1) separates (10) into

```text
background quadratic area:   B/(8G)   =  k^2(I0+I1)/(8G),
mixed metric/area:           M/(4G)   = -k^2 I1/(4G),
mixed state/shape:           integral s.v = -k^2 I0/(4G)=Q2,
total quadratic coefficient: C_on    = -k^2(I0+I1)/(8G).       (13)
```

Thus `C_on=(1/2) integral v^a(f_a[h]/(4G)+s_a)` after integration
by parts and use of stationarity. It is not `Q2/2` unless the
additional derivative contribution happens to vanish. In the real
time-reflection-even actual state, I0 and I1 are nonnegative and the
correction is nonpositive. This sign is a relative shape result, not
a sign prediction for the complete entropy coefficient.

On a finite interval the direct normal-graph expression is instead

```text
C_I(V_perp)=-k^2/(8G) {
    integral_I (F_p F_m+F_p' F_m') dY + [(F_p F_m)'] }.         (14)
```

The endpoint term is retained. It follows directly from (6), rather
than from imposing stationary boundary conditions that the actual
truncated profile does not satisfy.

In the reflection-even case F_p=F_m, the endpoint correction to the
SECOND DERIVATIVE, not to C_I, is specifically
`-k^2 [F_p F_p']/(2G)`. Thus the parent's `-k^2/2 [F_p F_pY]`
is correct with its G=1 convention.

In the fixed-vector convention and increasing-Y orientation of the
[Ward argument](holographic_bulk_ward_argument_20261004.md) and
[gauge-source review](holographic_bulk_gauge_source_review_20261004.md),
the two separately defined bilinear charges are

```text
Q1=integral_X chi_[xi,V](h)
   =-k^2/G integral (F_pp F_mm+F_p' F_m'/4) dY,
Q2=integral_X chi_V(Lie_xi gamma)
   =-k^2/(4G) integral F_p F_m dY.                             (15)
```

Equation (13) identifies exactly where Q2 appears. It does not license
adding Q2 a second time under a different name, or treating Q1 as the
rest of the shape correction. Q1 contains independent second-normal
jets. For example local KG Cauchy data can have F=F_p=F_m=0 along
X, but F_pp=F_mm=c(Y) nonzero, with F_pm=0. One construction has
`F(t=0,x,Y)=c(Y)x^2+O(x^3)` and `partial_t F|t=0=0` in the parallel
normal chart. The KG equation gives the required second time jet.
Then this shape ledger and Q2 vanish there while Q1 need not. This
is a local counterexample to a universal identity between Q1 and the
shape terms, not a replacement for the actual prepared state.

The charges in (15) are bilinear current normalizations. They are not
automatically second entropy derivatives or lambda^2 coefficients.
Their relative signs in an exterior Stokes formula also include its
inner-boundary orientation, which (13) does not change.

## Fixed Flow, Acceleration and Tangential Terms

Let Phi_lambda be the coordinate flow of the fixed background vector
V. Its pullback acts on the metric family as

```text
Phi_lambda^* g_lambda
 =g0+lambda gamma+(lambda^2/2) j_tilde+O(lambda^3),
gamma=h+Lie_V g0,
j_tilde=j+2 Lie_V h+Lie_V^2 g0.                               (16)
```

The word fixed matters: using a lambda-dependent vector would add its
second-generator contribution. At the level of functionals the exact
geometric identity is
`A[Phi_lambda^*g_lambda,X0]=A[g_lambda,Phi_lambda(X0)]`.
Consequently a plus pullback moves the image surface in the PLUS V
direction on the right side. The inverse coordinate description must
use the inverse transformation, not another plus sign.

For a general embedded path with initial velocity (v^p,v^m,w), write

```text
X_lambda^a=lambda v^a+(lambda^2/2)alpha^a+...,
X_lambda^Y=Y+lambda w+(lambda^2/2)alpha^Y+....
```

Direct Taylor expansion of its induced length gives

```text
A'=(1/2)integral_I h_YY dY+[w],
A''=integral_I [(1/2)j_YY-(1/4)h_YY^2] dY
        +B(v)+2M_h(v)+[w h_YY+alpha^Y].                       (17)
```

The normal acceleration drops out because the background curve is
extremal. Tangential acceleration survives as an endpoint term. The
first-order tangential velocity contributes `[w h_YY]`, not an extra
interior normal force. This identity keeps the endpoints at the same
PARAMETER labels; their physical images may have moved.

For the fixed flow, `alpha^mu=V^nu partial_nu V^mu|X0`. These also
equal covariant accelerations on X0 because its Christoffel symbols
vanish in (3). With `v=V_perp` and `w=V^Y=-k F'/2`,

```text
alpha^Y=k^2(F_m F_p'+F_p F_m')/2+k^2 F'F''/4,
[w h_YY+alpha^Y]
 =k^2[(F_p F_m)'/2-F'F''/4+F F'/2].                          (18)
```

Reparametrizing the flowed surface to use its final Y as the graph
coordinate changes its second normal graph acceleration to
`alpha_graph^a=alpha^a-2w v^{a prime}`. Thus a linear normal graph
and the flow are not identical paths at second order. Their normal
acceleration difference does not affect (7), but their transported
endpoints and the tangential terms in (17) do matter on a finite segment.

Combining (16)-(17) gives the finite area pullback check

```text
integral_I [(j_tilde-j)_YY/2-(gamma_YY^2-h_YY^2)/4] dY
     =B(V_perp)+2M_h(V_perp)+[w h_YY+alpha^Y].                 (19)
```

This is valid before source exhaustion and without using KG, since
the Hessian gauge identity holds for every smooth F. For an explicit
pointwise test put f=F|X0, a=F_p|X0, b=F_m|X0. Then

```text
(j_tilde-j)_YY/k^2
 =2ab-a''b-ab''-4a'b'+f'^2-f'f'''/2-f''^2+2ff''.              (20)
```

Together with `h_YY=k(f''-f)` and `gamma_YY=-kf`, (20)
reproduces (19), including the derivative of (18). Omitting the
second-order pullback would fail this local identity even though the
first-order conformal gauge condition is satisfied.

## Matter Pullback and Endpoint Domain

The same diffeomorphism must act on the state/algebra and the metric:

```text
S_bulk[Phi^*g,Phi^*rho,X0]=S_bulk[g,rho,Phi(X0)].               (21)
```

This denotes a common covariant cut prescription, not a left-only
unitary on a fixed factorizing Hilbert space. At the order retained,
the right side minus its fixed-X value has quadratic coefficient
`integral s_a V^a`, and second derivative `2 integral s_a V^a`.
Vacuum shape terms quadratic in V and metric corrections to the matter
shape force are O(G^2), as specified after (4). A metric pullback with
the state held artificially unchanged does not obey (21).

For a finite segment, the area endpoint identity (17) is exact.
However an isolated open segment is not itself a complete entangling
surface. Its matter entropy requires a boundary completion. This
review does not assign an invented local entropy density to its moving
endpoints. Either use compactly supported shape variations with fixed
anchors/completion, retain that completion's contribution, or take
the controlled actual-source exhaustion. Equations (10) and (14) are
finite integrals of the interior shape ledger, not an entropy theorem
for an unspecified truncated region.

For the actual source, the bounds in the entropy-shape review extend
under any fixed finite number of Y derivatives:

```text
F|X0=O(sech^3 Y),       F_p,F_m=O(sech^4 Y),
F_pp,F_mm=O(sech^5 Y).
```

These follow directly by differentiating its compact-source denominator,
whose positive real A is comparable to cosh Y. Thus the normal endpoint
term in (14) is O(k^2 sech^8 Y/G), while (18) is at worst
O(k^2 sech^6 Y). The first-order `[w]` also vanishes. All the displayed
shape integrals converge absolutely. Take the finite Taylor variations
with their endpoint terms first, and only then send Y_- to minus
infinity and Y_+ to plus infinity with the source gap fixed. This is
not an unproved simultaneous source-gap or infinite-boost limit.

After that exhaustion, (19) gives an area quadratic-coefficient change
`k^2(I0-I1)/(8G)`. Adding the single matter change Q2 gives exactly
(2), agreeing with the direct moving-surface calculation. Equality
of these descriptions is coordinate covariance, not the vanishing of
the physical answer.

## What the Printed Gradient Formula Can Mean

The archived [paper](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
uses precisely this regular metric in Appendix A, (A.2). Its displayed
(2.4)-(2.5), read as the complete normal-graph area Taylor expansion
with the induced metric fixed at X0, omit the contribution from
`g_YY(X_lambda)=1+lambda^2 v^p v^m`. A constant normal displacement
on an interior plateau is a decisive local check: the exact area
density is `sqrt(1+lambda^2 v^p v^m)`, whereas a gradient-only
expression has no quadratic contribution there.

In the parallel normal frame of (3), the intrinsic/rough normal
Laplacian is partial_Y^2. Its normal-bundle connection does not by
itself generate the missing zeroth-order term. A notation in which
the hatted operator already denotes the full Jacobi operator, or a
different displacement variable with explicitly transformed terms,
could encode the curvature contribution. Such an interpretation must
be demonstrated; it is not supplied by relabeling the explicit
derivative-only expression in (2.5). No explicit definition resolving
this point was found in the local primary passage.

This is a concrete obstruction to importing (2.4)-(2.5) literally into
the present graph calculation, not a claim that every subsequent
physical conclusion of the paper is wrong. In particular the normal
solution (1) must be checked with the full operator and consistently
transformed metric force, not used to erase the missing curvature term.

## Finite Physical Gap and Verification

This review closes the leading interior shape ledger, the finite area
pullback identity, and the actual-source geometric endpoint exhaustion,
conditional only on the previously stated matter-shape input. It does
not close the fixed-X physical generalized entropy or its modular
diagram representation. The second metric variation j, the same-order
fixed-X matter/state terms, and a common renormalized surface convention
are still needed to assemble the full result. Any use of the subregion
Berry construction still needs its independently identified regulator
and derivative-limit conditions.

The smallest next discriminant is the finite identity (19) combined
with the ONE matter pullback term in (21), with endpoint completion
specified. It tests whether a proposed charge/matter ledger counts the
same finite functional twice or drops its second-order metric part.
After that check, the unresolved physical quantity is the common fixed-X
remainder and its identification with the complete same-order matter
and gravitational calculation, not another refinement of the horizon
shape coefficient. No selected contribution is declared canceled here.

One single-process symbolic algebra check independently verified the
generic induced-length second-derivative expansion in (17) and the
local equality of (19)-(20). It was an algebra check, not source
quadrature or a full covariant operator test. No parent numerical test
was run.

During review the parent's
[finite-shape script](../scripts/holographic_bulk_finite_shape.py) and
[protocol](holographic_bulk_finite_shape_protocol_20261004.md) became
available and were read without execution. The following implementation
identifications agree with the independent derivation:

- `mixed_area_second` is 2M, not M.
- `background_area_second` is B and includes the ambient-curvature term.
- `endpoint` is `V^Y h_YY+(V.partial V)^Y`, with its derivative included
  in the pointwise area balance and its endpoint difference in the integral.
- `generalized_shape_second` is `(2M+B)/(4G)+2 integral s.v` in the
  script's G=1 normalization, and its finite stationarity target includes
  exactly the reflection-even endpoint correction given after (14).
- `second_metric_yy` is `2 Lie_V h+Lie_V^2 g0` in the YY component;
  its representation as `Lie_V h+Lie_V gamma` is equivalent.
- The flow ODE transports both the point and its tangent Jacobian and
  evaluates the auxiliary metric `g0+lambda h`. This tests the quadratic
  difference with common j=0, not a claim that the physical j vanishes.

No algebraic discrepancy was found in those targets. The source-jet
quadrature and flow convergence remain the parent's separate numerical
qualification; no pending report is described as passing here. The
[finite-shape plan](holographic_bulk_finite_shape_next_20261004.md)
also correctly retains the fixed-X and physical matching tasks.

Read-only source hashes used for this review:

```text
docs/holographic_bulk_entropy_shape_review_20261004.md
50e08cd6289bd8b1ab726956727f6ef7a16712714956859f55cf955b1dbff377
docs/holographic_bulk_gauge_source_review_20261004.md
34c5ff5e6376dd4c51f10196e24c3bcc483a78f91c7ae867cdda9705e139797f
docs/holographic_bulk_ward_argument_20261004.md
89b4a4cc8cbaa2362fa1b2706d24aa91f09f0ae7879ed47d5d5a7c5ad18ed2d7
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
docs/holographic_bulk_finite_shape_next_20261004.md
ae78edb77872f1e4702c8f63f3c7cfc149e23c1cdec2e81a6f41cbb9df409b5b
```
