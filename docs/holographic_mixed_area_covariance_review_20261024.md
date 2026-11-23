# Fixed-surface mixed area covariance: independent scope and primary control

2026-10-24. Bounded analytic accounting review. Only this file is written.
No numerical integration, parent implementation, replay, or frozen-file
edit was performed. Standalone exact symbolic algebra checked the rational
identities below; no parent code or numerical results supplied the answer.

The proposed between-endpoint covariance term has the correct sign and
normalization under the stated common-observable assumptions. Its primary
control is exactly

```text
Gamma_primary = 639/10 + pi (324 - 459 sqrt(2))/16 > 0,
Delta_between [length/(4G)] = -G p(1-p) Gamma_primary + O(G^2).
```

The coefficient of `p^2 G` in this contribution is `+Gamma`, cancelling
the mean-metric quadratic term `-Gamma`. This is an independently derived
piece of the covariance decomposition, not a fluctuation assigned by
subtracting an entropy target. It does not compute full gravitational
fluctuations or resolve the missing physical entropy. Fixed areal-gauge
pullback identification supports this conclusion **conditionally**; it
does not itself construct the required physical area operator.

The four requested inputs were read: the [mixture energy constraint](holographic_mixture_energy_constraint_20261001.md),
the [bulk state argument](holographic_bulk_state_argument_20261001.md),
the [mixed metric/QES results](holographic_mixed_metric_qes_results_20261024.md),
and the [independent metric review](holographic_mixed_metric_review_20261024.md).
The [surface ledger](holographic_mixed_surface_orderG_20261024.md) and
[interacting mixed interface](holographic_mixed_wavepacket_orderG_20261024.md)
were also consulted. Probability `p` here is the earlier `epsilon`, not a
null-coordinate label. All geometric formulas use unit AdS radius and the
same reference curve, boundary clock, and diagonal areal gauge as those inputs.

At each fixed `G`, fix two normalized states, a common regulated algebra,
and the same metric observables in both endpoint expectations. For any
two regulated Hermitian components or smearings `g_A,g_B`, define

```text
rho_p = (1-p) rho_0 + p rho_1,
mu_i,A = Tr(rho_i g_A),       dmu_A = mu_1,A - mu_0,A,
M_i,AB = (1/2) Tr[rho_i {g_A,g_B}],
C_i,AB = M_i,AB - mu_i,A mu_i,B.
```

Raw first and second moments are affine. Subtracting the product of means
therefore gives the exact identity

```text
C_p,AB = (1-p) C_0,AB + p C_1,AB
                         + p(1-p) dmu_A dmu_B.             (1)
```

No commutation between `g_A` and `g_B`, orthogonality of the endpoint
states, or classical geometry interpretation is needed. Symmetrization
makes the tensor convention explicit; at coincident identical components
it is ordinary variance. For any real smearing the last term is a
nonnegative square. A common ordered-product convention would give the
same between-endpoint term.

The label "between-sector" must not be read as proof of gravitational
superselection sectors, a center of a subregion algebra, or a physical
branch projector. Equation (1) is valid for the specified convex
decomposition even when no such interpretation exists. It does not imply
a Shannon mixing term in the reduced entropy. Changing the endpoint
decomposition changes this accounting split; the full covariance remains
the covariance of the same state.

If the endpoint mean difference is

```text
dmu_munu(X) = G h1_munu(X) + O(G^2),
```

then its contribution to (1) is
`p(1-p) G^2 h1_munu(X) h1_rhosigma(X') + O(G^3)`. This expansion concerns
only the smooth difference of means. The two endpoint covariances in (1)
remain arbitrary. In particular it neither identifies the full metric
operator with a matter-induced `G h` nor assumes that all metric
fluctuations start at order `G`.

For the one-dimensional induced metric at a fixed curve `X`, let
`q = g_YY - 1` with background `g0_YY=1`. The regulated local length
expansion has the quadratic term

```text
<L_X>/(4G)
 = (1/(4G)) integral [1 + <q>/2 - <q^2>/8 + ...] dY,
<q^2> = <q>^2 + C_p,YYYY(Y,Y),
quadratic term = -(1/(32G)) integral [<q>^2 + C_p,YYYY] dY. (2)
```

This is the expansion of the specified metric-length functional, subject
to its operator and composite-product definition. It is not a construction
of that functional on the physical gravitational Hilbert space. If one
writes `q=G hhat`, its displayed quadratic term is precisely
`-G integral <hhat_YY^2>/32`; the notation does not assert that moments of
`hhat` stay finite as `G` tends to zero.

Put `h(Y)=h1_YY(Y)` and `Gamma=integral h^2 dY/32`. Since
`<q>_p=<q>_0+p G h+O(G^2)`, a common vacuum mean correction cannot change
the `p^2 G` coefficient. Equations (1)-(2) give

```text
mean-metric quadratic contribution at p^2 G:       -Gamma,
between-endpoint term at order G:                 -G p(1-p) Gamma,
between-endpoint contribution at p^2 G:            +Gamma. (3)
```

The second probability derivatives are twice these coefficients. Keeping
the full polynomial matters: the cancellation leaves the affine piece
`-G p Gamma` from these two terms when the reference mean is taken as the
background. The covariance contribution itself vanishes at both endpoints;
it cannot be kept as `+G p^2 Gamma` without its linear companion.

The exact reason behind the cancellation is that `<q^2>` is affine even
though its mean-square and centered-covariance parts separately are not.
If a fixed physical `A_X(G)` exists, with the same domain and prescription
in the endpoint states, then `Tr(rho_p A_X(G))` is likewise affine exactly
at fixed `G`. There is no new law here. A common expansion in `G` preserves
this affinity coefficient by coefficient when that expansion is justified.
This algebra does not supply the endpoint values of the linear second-metric
term. A nonlinear metric obtained by separately solving a mean-stress
Einstein saddle at each `p` is not automatically the true affine metric
expectation. Its second-order coefficient must not be inserted as that
expectation without an operator/state identification.

For the exact primary control, the reviewed first metric gives

```text
D=3/2,   alpha=pi/4,   C=sqrt(2),   Q=C cosh(Y),
r^2=Q^2-1,   a=-12+12/Q,
h(Y)=-a tanh(Y)^2/r^2
    =12 (Q^2-C^2)/[Q^3(Q+1)].                            (4)
```

The factor 12 is for `h_YY`, twice the reviewed `L1` density. Squaring
the latter without restoring this factor would underestimate `Gamma` by
four. All integrals below run over the full real `Y` line. Equation (4)
implies

```text
Gamma(C) = (9/2) integral
                   (Q^2-C^2)^2/[Q^6(Q+1)^2] dY.
```

At `C^2=2`, exact rational partial fractions give

```text
(Q^2-2)^2/[Q^6(Q+1)^2]
 = 10/(Q+1) + 1/(Q+1)^2
   -10/Q + 9/Q^2 - 8/Q^3 + 8/Q^4 - 8/Q^5 + 4/Q^6.       (5)
```

For `C>1`, the substitution `t=tanh(Y/2)` evaluates the only
non-sech integral:

```text
I(C) = integral dY/[C cosh(Y)+1]
     = 4 integral_0^1 dt/[(C+1)+(C-1)t^2]
     = 4 arctan sqrt((C-1)/(C+1))/sqrt(C^2-1)
     = 2 arctan sqrt(C^2-1)/sqrt(C^2-1).

J(C) = integral dY/[C cosh(Y)+1]^2
     = I(C) + C I'(C)
     = [2-I(C)]/(C^2-1).                                (6)
```

Differentiation under the integral is justified in a neighborhood of any
fixed `C>1` by exponential decay. Thus
`I(sqrt(2))=pi/2` and `J(sqrt(2))=2-pi/2`. The sech integrals follow by
`u=tanh(Y)` and the beta integral:

```text
S_n(C) = integral Q^(-n) dY
       = sqrt(pi) GammaEuler(n/2)/[C^n GammaEuler((n+1)/2)].
```

| n | S_n(sqrt(2)) |
| --- | --- |
| 1 | pi/sqrt(2) |
| 2 | 1 |
| 3 | pi/(4sqrt(2)) |
| 4 | 1/3 |
| 5 | 3pi/(32sqrt(2)) |
| 6 | 2/15 |

Substituting into (5) yields, before the overall factor `9/2`,

```text
10 I + J - 10 S_1 + 9 S_2 - 8 S_3 + 8 S_4 - 8 S_5 + 4 S_6
 = 71/5 + pi (36-51 sqrt(2))/8.

Gamma_primary = 639/10 + pi (324-459 sqrt(2))/16.           (7)
```

The rational decomposition, identity `J=I+C I'`, and final exact
simplification were checked with standalone symbolic algebra. No quadrature
or decimal fit was used. The closed form involves cancellation between
larger constants; it is an exact comparison target, not a reason to use
rounded intermediate constants in the parent's numerical comparison.

A separately derived positive representation checks the sign and the
full-line normalization. With `u=tanh(Y)`, (4) becomes
`h=12 u^2(1-u^2)/[C(C+sqrt(1-u^2))]`, hence

```text
Gamma(C) = (9/C^2) integral_0^1
             u^4(1-u^2)/[C+sqrt(1-u^2)]^2 du,

9/[35(3+2sqrt(2))] < Gamma_primary < 9/70.                 (8)
```

The bounds use `integral_0^1 u^4(1-u^2) du=2/35` and the strict interior
bounds on the denominator. They establish positivity without evaluating a
small difference of constants. The primary tail is
`h=12/Q^2+O(Q^-3)=24 exp(-2|Y|)+O(exp(-3|Y|))`, so

```text
integral_(|Y|>L) h^2 dY/32
 = 9 exp(-4L) + O(exp(-5L)).                              (9)
```

This is a leading asymptotic tail, not a certified finite-`L` error bound.
The general reviewed finite-gap falloff `h=O(exp(-2|Y|))` likewise makes
its smooth squared profile integrable. Neither statement controls the
coincident singularities of the endpoint quantum covariances.

The parent's finite-branch diagnostic has a precise limited meaning.
For two positive induced metric functions on the same curve at a common
finite endpoint cutoff, pointwise concavity of the square root implies

```text
(1-p) L[g0] + p L[g1] - L[(1-p)g0+p g1] <= 0.             (10)
```

If `g1_YY-g0_YY=G h+O(G^2)` and their common leading metric is one,
the difference in (10), divided by `4G`, is
`-G p(1-p) Gamma+O(G^2)`. This also follows by exact symbolic expansion
allowing a nonzero common order-`G` mean. The smooth coefficient has the
convergent endpoint limit established above. The diagnostic tests length
concavity and the displayed between-endpoint coefficient. Treating both
branches as deterministic metrics sets their internal metric variance to
zero by construction; it cannot test the missing endpoint fluctuations,
the Einstein equations at finite `G`, or the existence of a physical area
operator. No finite-branch numerical calculation was performed here.

The physical interpretation requires more than the coordinate choice.
A fixed areal chart, regulator, background embedding, and pullback give a
well-specified geometric expression. They do not prove that it is one
state-independent observable on a common physical algebra. Gauge-invariant
operator constructions require a gravitational dressing; explicit
perturbative examples contain a gravitational field and have nonlocal
algebras. These are established issues, not a new objection inferred from
the present cancellation. See [Donnelly and Giddings](https://arxiv.org/abs/1507.07921).

A **fixed field-dependent prescription** can still define a single
state-independent relational operator. Its metric dependence does not
invalidate trace linearity. However, its perturbative expansion must include
the reference-system, embedding, and dressing terms generated by that same
prescription. Identifying it with a coordinate-fixed pullback requires
showing that these terms are represented in the chosen gauge. Choosing a
new dressing, coordinate identification, cutoff, or surface from the mean
state separately at each `p` instead gives a family `A_p`, not the fixed
operator in (1)-(3). For a twice differentiable such family,

```text
d^2/dp^2 Tr(rho_p A_p)
 = 2 Tr[(rho_1-rho_0) partial_p A_p]
                         + Tr[rho_p partial_p^2 A_p].     (11)
```

Equation (11) exhibits the terms that the fixed-observable cancellation
cannot remove. A state-dependent change of representation is harmless if
it transforms the same physical operator and state consistently; it is
the unaccounted change in the observable that breaks the inference.

A common coordinate transformation of both endpoint fields and the same
geometric curve does not invalidate the result. In particular, a common
order-`G` background gauge shift cancels out of the difference of endpoint
means. The separate square `integral h1_YY^2`, however, must not be promoted
to an invariant under changes of the physical cut or of the relative
endpoint identification. In a background geodesic chart a perturbative
metric gauge shift at held-fixed coordinates includes
`delta h_YY=2 partial_Y xi_Y`; its square need not integrate to zero even
for compact `xi`. Transforming the curve and the second-order terms restores
the geometric accounting. This illustrates the missing matching step;
it is not permission to apply different endpoint gauge shifts while still
claiming the same fixed metric observable.

The common regulator is also substantive. Local metric products need a
defined smearing or composite renormalization. A common state-independent
operator subtraction preserves raw-moment affinity. Separate normal
ordering around each state's own mean cannot silently replace it. The
between-endpoint product is smooth and finite here, but its finiteness
does not determine endpoint renormalization, boundary/edge contributions,
or the finite completion of the gravitational entropy functional. No
scheme-independent isolated entropy observable is established by (7).

Independent quantum fluctuations are fully compatible with (1). For
example, a perturbative normalization `delta g=sqrt(G) gamma+...` permits
endpoint covariance of order `G`, while the specified mean difference
still gives the exact order-`G^2` between-endpoint product. Cubic moments
involving a mean and a covariance, and quartic quantum moments, can then
contribute at order `G` after dividing the length by `G`. This is a
power-counting observation, not an assertion of local propagating
gravitons in this three-dimensional model or a computed boundary-graviton
term. It prevents using (2) as a truncation of the entire quantum answer
merely because the classical mean perturbation is order `G`. Unknown
endpoint covariances do not obstruct the particular derivation (3).

Finally, entropy is not a fixed linear observable, and a QES selects a
state-dependent surface. Its shape contribution can therefore remain
nonlinear in `p` even when a properly defined fixed-`X` area expectation
is affine. The [QES proposal](https://arxiv.org/abs/1408.3203) extremizes
generalized entropy; it does not supply the missing operator matching
in this calculation. [JLMS](https://arxiv.org/abs/1512.06431) states its
bulk/boundary relative-entropy result at leading order in the bulk
gravitational coupling, so it cannot be used here as an automatic
all-orders finite-`G` identification. These limitations are consistent
with the existing mixed metric/QES report.

The known resolvent expression in the bulk state argument already
identifies the interacting reference and state-tangent corrections needed
for the order-`G` relative-entropy coefficient. Knowing `h1` and (7) does
not determine those corrections or the interacting four-leg kernel. The
selected published pure-source gravitational contribution is likewise
uncomputed by this review. Adding `+Gamma` to an otherwise complete
boundary entropy answer would double count rather than complete it.

The feasibility decision is **GO for the bounded covariance, primary,
and finite-branch controls with these assumptions retained**. No sign or
factor correction is needed to the proposed cancellation. The necessary
scope correction is to describe fixed areal-gauge pullback as a
conditional identification and the evaluated term as only the smooth
between-endpoint part of the quadratic metric-length expansion. There
is no basis here to mark the full gravitational fluctuation term, the
physical fixed-surface entropy ledger, or the full order-`G` entropy
resolved. No finite-`G` gravitational existence theorem is claimed.
