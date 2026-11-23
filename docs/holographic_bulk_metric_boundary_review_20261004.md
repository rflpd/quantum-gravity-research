# Particular metric leg: boundary and causal qualification

2026-10-04. Independent bounded challenge alongside the parent's canonical
tensor and compact-source horizon implementation. The full reconstruction
goal remains ACTIVE. This review establishes several necessary checks and
an analytic horizon endpoint result; it does not solve the complete mixed
Green problem or evaluate Figure 4(a).

## Assessment and evidence

The tensor `h_Q=3G(nabla nabla-g)u^3` has the correct canonical local
Einstein normalization. It is a credible particular metric response, but
the existing source/vacuum specification does not yet identify it with
the boundary-condition-fixed mixed correlator. In particular, the local
equation does not supply the renormalized boundary variational problem,
the treatment of residual diffeomorphisms, or the SK junction data. There
is no demonstrated nonzero extra physical mode for this compact source;
there is also no demonstrated theorem setting every completion to zero.
Absence of local vacuum gravitons proves neither conclusion.

Read for this assessment:

- [Source review and metric addendum](holographic_bulk_diagram_source_review_20261001.md),
  including its non-semicircle setup caution.
- [Active goal](holographic_bulk_reconstruction_goal_20261001.md) and the
  current opening block of [research state](RESEARCH_STATE.md).
- [Compact-source protocol](holographic_bulk_source_compact_protocol_20261001.md).
  Its half-space Cayley chart differs from the ball chart below; the
  parent's frozen metric protocol fixes the latter.
- Parent [metric protocol](holographic_bulk_metric_protocol_20261004.md)
  and [implementation](../scripts/holographic_bulk_metric.py), read during
  finalization for the reported sign conventions and prospective HW jet.
- [Archived 2512.11754v2 text](../data/derived/holographic-model-audit-v1/2512.11754v2.txt),
  especially (3.1), (4.24)-(4.38), (4.67)-(4.73), (A.1)-(A.9), and
  (D.2)-(D.8). Numbered paper equations here refer to this archive.

This child session's goal API returned no attached goal; the repository
records the full goal as active, and the parent confirms its own API goal
is active. No goal record was changed. No external contact
or new source retrieval was needed. Parent numerical checks were not rerun.

## Fixed conventions

Set the AdS radius to one, `R_ab=-2g_ab`, and use the physical metric
perturbation, with

\[
E_{ab}=R_{ab}-\tfrac12 Rg_{ab}-g_{ab},\qquad
E^{(1)}_{ab}(h)=-\tfrac12(\Box+2)h_{ab}\quad\hbox{on TT tensors}.
\]

For a Euclidean boundary point b and bulk point `(z,x)`, let

\[
f=u^3,\quad u=\frac{z}{z^2+|x-b|^2},\quad
H_{ab}=(\nabla_a\nabla_b-g_{ab})f,\quad
\mathsf K^Q_{ab}=\frac{3}{16\pi}H_{ab}.
\]

Here `Q=:OO:`, the canonical minimally coupled scalar has `m^2=-3/4`,
and its boundary operator has `Delta=3/2` and unit two-point normalization
as in the addendum. Its identities `Box f=3f`, `H^a_a=0`,
`nabla^a H_ab=0`, and `Box H=-3H` imply

\[
E^{(1)}(3GH)=\frac{3G}{2}H=8\pi G\mathsf K^Q.
\]

For `T2=Q/sqrt(2)` and ket/bra insertion `exp(-lambda integral J T2)`,
use the full reflected Euclidean source `J=J_unit` and define

\[
F_J=\int d^2b\,J(b)f(X|b),\qquad
h^{\rm part}_1=-\frac{3G}{\sqrt2}(\nabla\nabla-g)F_J.
\tag{1}
\]

The minus sign is the source insertion sign; `h_1=partial_lambda g|0`.
There is no extra lambda or second composite-normalization factor.
Equivalently use `J_Q=J_unit/sqrt(2)` and the undivided Q leg.

The present compact ket is `J_cyl=j/(2pi)`, where
`j=exp[-s-1/s-1/(2-s)]` for `0<s<2`, `s=-tau_c-1/2`, and zero otherwise.
Use

\[
z_c=e^{\tau_c+i\phi},\quad w=i\frac{z_c-1}{z_c+1},\quad
\Omega_c=\frac1{\cosh\tau_c+\cos\phi},\quad J_p=\Omega_c J_{\rm cyl}.
\]

Reflection supplies the conjugate bra. The interval `|phi|<pi/4` maps to
`[-a,a]`, `a=tan(pi/8)`. Its change does not change the global source state.
The plane support is compact and satisfies `|Im b|>=tanh(1/4)>0`.
These statements use the leading dimension-three primary source scheme;
they do not define its interacting finite-lambda renormalization.

## Boundary expansion: an explicit diagnostic

Pointwise falloff at `x!=b` is insufficient for a source derivative of a
Green function. For any smooth compact plane J, the same scalar integral
in (1) has the local expansion

\[
F_J(z,x)=\frac{\pi}{2z}J(x)+\frac{\pi z}{8}\Delta_xJ(x)
-\frac{\pi z^3\log z}{32}\Delta_x^2J(x)+z^3 C_J(x)
+O(z^5\log z).
\tag{2}
\]

`C_J` includes a nonlocal finite part. The written log uses unit radius;
changing its reference scale shifts the definition of the local part of
`C_J`, while the exact integral is unchanged. The first two coefficients
follow from

\[
\int d^2r\frac{z^3}{(z^2+r^2)^3}=\frac\pi{2z},\qquad
\int d^2r\frac{z^3r_i r_j}{(z^2+r^2)^3}=\frac{\pi z}{4}\delta_{ij}.
\]

The fourth moment is logarithmic. Alternatively, insertion into
`[z^2(partial_z^2+Delta_x)-z partial_z-3]F=0` fixes its coefficient:
the `z^3 log z` term has indicial derivative 4 and cancels
`pi z^3 Delta_x^2 J/8`.

The leading `z^-3` terms in the tangential Hessian and `-gF` CANCEL.
Their difference, rather than either piece in isolation, gives

\[
\begin{aligned}
H_{ij}[F_J]&=\frac{\pi}{2z}
 (\partial_i\partial_j-\tfrac12\delta_{ij}\Delta_x)J
+O(z\log z),\\
H_{zi}[F_J]&=\frac\pi4\partial_i\Delta_xJ+O(z^2\log z),\\
H_{zz}[F_J]&=O(z\log z).
\end{aligned}
\tag{3}
\]

Thus the canonical sourced metric must obey, in this TT representative,

\[
\lim_{z\to0}\frac{z(h^{\rm part}_1)_{ij}}G
=-\frac{3\pi}{2\sqrt2}
(\partial_i\partial_j-\tfrac12\delta_{ij}\Delta_x)J.
\tag{4}
\]

This is a concrete falsifier of a claimed globally `O(z)` source-smeared
metric. Generic nonzero compact J has a nonzero traceless Hessian somewhere:
vanishing traceless Hessian everywhere would restrict J to a quadratic
polynomial plus linear and constant terms, incompatible with compact
support unless J is zero. Compact support therefore does not remove (4).

Equation (4) is a source-supported asymptotic coefficient, not evidence
for an additional propagating graviton. It still gives `z^2 h_ij -> 0`,
so it does not by itself change the leading conformal boundary metric.
It does violate the source-free Brown-Henneaux component bound
`h_ij=O(1)` on the Euclidean source support. One must specify the allowed
source-dependent asymptotic expansion and counterterms, or demonstrate a
compatible boundary/gauge completion. Merely imposing the source-free
bound everywhere without changing the sourced boundary problem is not a
justified rejection or acceptance of this particular solution.

In an open source-free collar of the preparation slice, all the local
coefficients in (2) vanish and `F_J=z^3 C_J+O(z^5)`. There
`H_ij=O(z)`, `H_zi=O(z^2)`, `H_zz=O(z)`. A boundary-trivial change to
Fefferman-Graham gauge in that collar has `v^z=O(z^4)`, `v^i=O(z^5)`
and introduces no `z^0` tangential metric coefficient. Accordingly this
particular leg has no separated linear Brown-York stress there. This is
consistent with, rather than a proof beyond, the primary Ward check
`<T_CFT Q>=0` at separated points in the vacuum. The cylinder vacuum
Casimir term is held fixed, and the vacuum one-point function of the
renormalized primary is zero.

Boundary stress contact terms and source-dependent finite counterterms
are a separate question. A separated Ward identity does not fix them.
Once a particular renormalized generating functional and primary scheme
are fixed, their values are constrained by that choice; they are not
arbitrary knobs for fitting an entropy coefficient. A boundary-local
change can also propagate into the interior through its boundary data.
It need not remain a delta function of the bulk observation point.

## What can be added, and what would exclude it

Write a possible complete leg as `h_part+h_hom` in the interior, allowing
separate boundary distributions. Its difference obeys `E^(1)h_hom=0`
only when the bulk source and operator definitions have been matched.

1. **Brown-Henneaux modes.** In a flat complex boundary chart `(w,bar w)`,
   the local vacuum perturbations `h_ww=L(w)`,
   `h_barw barw=bar L(bar w)`, `h_z*=h_w barw=0` are TT solutions of
   the homogeneous Einstein equation. They preserve the leading boundary
   metric and carry normalizable boundary stress. With these coefficients,
   `delta<T_ww>=L/(8pi G)` in the flat FG convention. They are locally
   diffeomorphic to AdS but are not thereby proper gauge. Their boundary
   charges can change the mixed response and surface calculation.
2. **Proper residual gauge.** For a TT-preserving infinitesimal
   diffeomorphism `delta h_ab=2nabla_(a v_b)`, one needs
   `nabla_a v^a=0` and `(Box-2)v_b=0`. Boundary falloff, vanishing
   renormalized charges, regularity and the specified gauge fixing must
   also hold. A coordinate metric correlator can change under such a
   transformation even when the physical state does not. The Hessian
   piece `nabla_a nabla_b f=L_(grad f/2)g` alone is NOT a TT residual:
   its generator has divergence `3f/2`. Dropping it changes the chosen
   gauge and can change boundary and subregion charges.
3. **Boundary source/contact terms.** These are fixed by variations of
   the renormalized action and composite definition, not by the separated
   bulk TT equation. The distributional completion of (2)-(4), the metric
   dependence of the composite/source measure, and the corresponding
   boundary canonical momentum must be stated. Their existence is not
   equivalent to an arbitrary Brown-Henneaux excitation.

The zero separated `<T Q>` Ward identity excludes a freely added nonzero
L at separated points in a primary vacuum scheme. A useful conditional
global argument is stronger: if a remaining Euclidean stress difference
is a holomorphic quadratic differential on the compactified plane, has
no source singularities or contact residues, and is regular at infinity,
it vanishes on the sphere. This follows from holomorphy and the required
`L(w)=O(w^-4)` behavior at infinity. Lorentzian chiral functions are not
excluded by local TT equations, and Euclidean meromorphic solutions with
unmatched source singularities do not satisfy this argument's hypotheses.

After boundary stress and source data are fixed, a smooth homogeneous
solution on the simply connected global AdS filling is locally a
diffeomorphism. To conclude equality one must additionally exclude global
holonomy/topology changes and show that the remaining diffeomorphism is
proper and fixed by the chosen gauge, or explicitly compare equivalence
classes. This is a conditional route to uniqueness, not a completed
uniqueness proof for the present renormalized distributional problem.

## Euclidean inverse and normalization falsifiers

The particular kernel is smooth at every interior point of Euclidean
AdS. It can be written as a scalar Poisson kernel of dimension three and
covariantly differentiated, so a Rindler coordinate degeneration is not
an interior singularity of this tensor. Compact smearing preserves this
property. Regularity of a Green solution additionally requires matching
the allowed boundary singularities, global vacuum caps and topology.
Local smoothness at finite z does not fix those data or every homogeneous
solution.

There is a direct way to expose the missing boundary test. For canonical
Euclidean actions in the physical-metric convention,

\[
S^{(2)}_{g,E}=\frac1{32\pi G}\int h^{ab}E^{(1)}_{ab}(h),\qquad
\delta S_{m,E}=-\frac12\int h^{ab}T_{ab}.
\]

With the gauge, projector and boundary domain fixed, the TT covariance
`G_E=<hh>` therefore obeys `E^(1)G_E=16pi G Pi_TT`. The bulk mixed
response from that vertex is

\[
h^{\rm mix}_Q=\frac12\int_M G_E\mathsf K^Q
+\hbox{required boundary/constraint contributions}.
\tag{5}
\]

If `Pi_TT K=K` on the relevant domain and no boundary term changes the
interior source, its Einstein equation is `8pi G K`, as required.
Using a UNIT convolution `integral G_E K` with this same canonical
covariance and canonical K instead yields `16pi G K`: its particular
coefficient would be `6GH`, not `3GH`. This factor-of-two mismatch is a
normalization falsifier independent of all horizon numerics. The paper's
unit vertex (4.24) and schematic convolution (4.35) cannot be combined
literally with these canonical definitions without explaining the
vertex/propagator conventions. This does not assert that the paper intended
these exact definitions for every suppressed factor and Euclidean sign.

Even with the factor fixed, an integration by parts must be checked.
For the rough TT operator, on a regulated Euclidean domain M, its Green
identity gives schematically, with indices contracted by the background,

\[
\frac12\int_M G_E\mathsf K^Q
=h^{\rm part}_Q-
\frac1{32\pi G}\int_{\partial M}\!d\Sigma\,
\left[G_E\nabla_n h^{\rm part}_Q
 -(\nabla_nG_E)h^{\rm part}_Q\right].
\tag{6}
\]

Here the observation point is in M, the TT projector is assumed to act
as the identity on the tested field, and derivatives act on the integrated
tensor argument. The minus sign follows from
`E^(1)=-(Box+2)/2` and the outward normal. Boundary counterterms, gauge
constraints and any nontrivial projector action must be restored in the
actual renormalized formula. Equation (6) exhibits the precise boundary
bilinear whose omission needs justification. Since (3) is nonuniform at
the source, neither pointwise falloff away from b nor interior regularity
sets its renormalized limit to zero. Conversely, this review has not
computed that limit and does not claim it is nonzero. Evaluation of this
term, or an equivalent well-posed inverse argument, is a bounded next
qualification gate.

## Causal response and SK junctions

Analytically continuing the complete Euclidean correlator with its vacuum
prescription can determine the corresponding Wightman functions. The
particular rational kernel supplies a candidate continuation only. For
example, with `D=z^2+(x-b_x)^2-t^2` and a declared relative-time ordering,

\[
i\left[\frac{z^3}{(D+i0\,\mathrm{sgn}\,t)^3}
-\frac{z^3}{(D-i0\,\mathrm{sgn}\,t)^3}\right]
=\pi z^3\mathrm{sgn}(t)\delta''(D).
\tag{7}
\]

Its null-supported discontinuity is not zero. Continue tensor indices
and derivatives too, and differentiate the entire distribution. The
paper's causal convention includes i in (4.26),(4.28); its bare
commutator notation in (4.38) needs reconciliation with that convention.

Equality to the folded composition (4.36) requires more than (7): the
induced fields and the oriented canonical momenta must match at each
Euclidean/Lorentzian join (with the Wick-rotation factors), both
Lorentzian branches must obey their final matching condition, and the
Hamiltonian/momentum constraints and boundary sources must match. These
conditions fix otherwise possible initial-data terms. At a finite join,
the response generally contains propagation of the prepared Euclidean
data as well as the inhomogeneous Lorentzian integral. Which terms the
specific mixed/causal leg contains must follow from its contour derivation.
It is not valid to delete such data by calling a kernel retarded.

In particular, multiplying (7) by a step function and applying the
Einstein operator differentiates that step function. The resulting
equal-time distributions test the canonical normalization and constraint
data. Check them, the Ward identities, and boundary flux before equating
the result to the finite-fold convolution. Modular time is a boost
parameter; positive and negative s have different oriented integration
domains. The present calculation proves neither the full causal inverse
nor the KMS/vertical-contour limiting manipulations.

## Horizon identity and endpoint proof

Use exactly the paper's coordinates
`p=x^+=sqrt(rho^2-1) exp(t)`, `m=x^-=sqrt(rho^2-1) exp(-t)` and
the AdS3 transverse coordinate y, with `ds_H1^2=dy^2`. Its metric is

\[
g_{pp}=-\frac{m^2}{4(1+pm)},\quad
g_{mm}=-\frac{p^2}{4(1+pm)},\quad
g_{pm}=\frac{2+pm}{4(1+pm)},\quad g_{yy}=1+pm.
\]

On `m=0`, `g_pp=0` and ALL `Gamma^a_pp=0`. Thus p is affine along
each generator at fixed y, and (1) gives exactly

\[
\frac{(h^{\rm part}_1)_{++}}G
=-\frac3{\sqrt2}\partial_p^2F_J(p,0,y),\qquad
\frac{(V^{\rm part}_+)_X}G
=\frac3{2\sqrt2}\left[\partial_pF_J(0,0,y)
-\lim_{p\to\infty}\partial_pF_J(p,0,y)\right].
\tag{8}
\]

The second equality uses the independently stated lowered-index
`V_+=1/2 integral_0^infinity h_++ dp` of (2.24),(4.72),(D.5).
It does not rely on the inconsistent intermediate normalization in
printed (4.71). At X, `g_+-=1/2`, hence `V^-=2V_+` and `V^+=2V_-`.
Raising the index does not preserve the plus label.

For this compact source the endpoint in (8) can be proved to vanish,
not merely assumed. A ball-to-Poincare isometry is

\[
z=\frac a{\mathcal D},\quad
x=\frac{a\sqrt{1+pm}\sinh y}{\mathcal D},\quad
t_P=\frac{a(p-m)}{2\mathcal D},\quad
\mathcal D=\sqrt{1+pm}\cosh y+\frac{p+m}2.
\]

Choose Euclidean continuation `tau_P=i t_P`; reversing it conjugates
the following B. On `m=0`, for `b=(b_x,b_tau)` real Euclidean data,

\[
u(X|b)=\frac a{A+pB},\quad
A=\cosh y(a^2+b_x^2+b_\tau^2)-2a\sinh y\,b_x,\quad
B=\frac{b_x^2+b_\tau^2-a^2}{2}-ia b_\tau.
\tag{9}
\]

Indeed `A=cosh y[(b_x-a tanh y)^2+b_tau^2]+a^2/cosh y>0`.
The compact support gap `|b_tau|>=delta>0` gives `|B|>=a delta`.
There are no zeros of `A+pB` for real `p>=0`. For each fixed finite y,
A is bounded on the source support, so for all sufficiently large p,
`|A+pB|>=p a delta/2`. Differentiation and integration over the compact
source therefore give

\[
F_J=O(p^{-3}),\quad \partial_p F_J=O(p^{-4}),\quad
\partial_p^2 F_J=O(p^{-5}).
\]

The horizon integral is absolutely convergent at that y, and its result is

\[
\boxed{\frac{(V^{\rm part}_+)_X}G
=\frac3{2\sqrt2}\partial_pF_J(0,0,y)},\qquad
\partial_pF_J(0,0,y)=-3a^3\int d^2b\,J(b)\frac B{A^4}.
\tag{10}
\]

Reflected conjugate sources pair B with its complex conjugate, giving a
real result. This derivation establishes the sign and coefficient for
the particular leg without evaluating a source quadrature. It does not
establish a nonzero value for every y or a uniform bound as `|y|->infinity`.
An integrated QES charge requires its own transverse endpoint control.

For an actual completion `delta h`, the displacement changes by
`delta V_+=1/2 integral delta h_++ dp`, if that integral exists. Moreover,
a proper gauge change `delta h=L_v g` changes it by
`v_+(infinity)-v_+(0)`, equal to `-v_+(0)` when the endpoint vanishes.
This is consistent with `V -> V-v` in the fixed-surface metric
`gamma=h+L_V g`. The coordinate displacement is therefore not a
gauge-invariant uniqueness test, even for boundary-trivial v. TT
representatives restrict v by the residual equations stated above.

The paper additionally uses ANEC/vacuum and transverse boundary
conditions to identify the horizon functional with the QES displacement.
The normal value (10) alone does not supply the first derivatives of V.
The parent's subsequent explicit vector does supply them for this
particular tensor, as follows. The surface charge and matter cancellation
left open after (4.73) remain unevaluated.

### Explicit local HW one-jet

The following parent-proposed construction is independently confirmed
algebraically. Put `C=3G/sqrt(2)` and

\[
V^a=\frac C2\nabla^aF_J,\qquad V_a=\frac C2\partial_aF_J.
\]

Then throughout any smooth neighborhood where this vector is used,

\[
\mathcal L_Vg=C\nabla\nabla F_J,\qquad
\gamma=h^{\rm part}_1+\mathcal L_Vg=CF_Jg.
\tag{11}
\]

The background boost is Killing, so
`L_xi gamma=C(xi^a partial_a F_J)g`. At X, `xi=0`; therefore
`L_xi gamma|X=0`, precisely (D.6). In these coordinates all background
Christoffel symbols vanish at X. Also `g^{-+}=2` there, and the first
coordinate derivatives of the inverse metric vanish there. Consequently

\[
\begin{aligned}
(\partial_+V^-)_X&=C(\partial_+^2 F_J)_X
=-(h^{\rm part}_1)_{++}|_X,\\
(\partial_-V^+)_X&=C(\partial_-^2 F_J)_X
=-(h^{\rm part}_1)_{--}|_X,\\
(\partial_\pm V_y+\partial_yV_\pm)_X
&=C(\partial_\pm\partial_y F_J)_X
=-(h^{\rm part}_1)_{\pm y}|_X.
\end{aligned}
\tag{12}
\]

These are (D.7),(D.8), including the exchanged raised normal index and
their minus signs. The lowered values are exactly (10) and its minus
counterpart, with the analogous endpoint decay on the other generator.
Thus the candidate meets the paper's horizon-value and local Killing
conditions for the particular solution. Time-reflection symmetry is not
needed for (11),(12); it is useful for the real source values.

A smooth multiplier equal to one in a neighborhood of X preserves the
value and first jet and permits localization in the normal directions.
For the noncompact surface X its boundary endpoints and any charge
integral still require falloff control. This vector is a transformation
to HW gauge, not a TT residual: the conformal representative generally
has nonzero trace. On the Euclidean source support the gradient of (2)
is not automatically a proper boundary-trivial vector, so this local HW
construction must not be silently promoted to a globally admissible
Euclidean gauge choice.

Neither (11) nor boost invariance at X implies a zero HW surface charge.
The commutator `[xi,V]` can be nonzero at X through `-V^a partial_a xi`,
and its first derivatives can also contribute. No calculation of
`chi_[xi,V]`, physical metric completion, or matter cancellation is
contained in this local one-jet result.

The parent's reported lowered shifts `V_+/G` at `y=0,0.5,1` are,
respectively, `-0.0007017649073058312`, `-0.000572227646199945`, and
`-0.00027391344867005855`. Their negative sign is consistent with (8),
(10) and the parent's negative endpoint derivatives; there is no extra
minus sign from this positive `g_+-=1/2` convention. The parent reports
direct/endpoint differences below `1e-17`, source-grid differences below
`4e-13`, and a semicircle value of order `1e-17`. At finalization the
parent reports 17 passing local tests including the global-coordinate
angular-integral and generic HW-jet controls, with its full regression
still running. These are parent reports, not sidecar numerical
verifications; none was rerun here.

## Bounded acceptance gates

| Gate | Concrete evidence still needed | Status here |
| --- | --- | --- |
| Local canonical leg | TT identities and `E h=8pi G K`, including Q/T2 and insertion sign | Qualified analytically by the addendum and (1) |
| Canonical inverse normalization | Match quadratic-action covariance and the half-vertex in (5) to the paper's suppressed conventions | Explicit factor-of-two falsifier supplied; full matching open |
| Renormalized boundary domain | Source expansion (2)-(4), composite/metric counterterms, boundary momentum and the boundary form (6) | Necessary coefficients derived; renormalized completion open |
| Homogeneous/gauge selection | Global vacuum regularity, stress/contact Ward data, proper residual gauge and topology fixed | Conditional exclusion argument; no completed uniqueness proof |
| SK composition | Wick-rotated field/momentum joins, fold matching, distributional equal-time normalization, constraints and both signs of s | Candidate discontinuity only; composition open |
| Particular horizon value | Affine generator, lowered index, integrability and endpoint derivative | Proved at each fixed finite y for the specified compact source |
| Particular local HW jet | A vector with the horizon values and all (D.6)-(D.8) conditions | Qualified analytically by (11),(12); parent reports runnable check passed |
| Full surface/diagram | Completion contribution, transverse limits, evaluated HW charge, symplectic normalization and remaining matter term | Open; outside this bounded assessment |

The **canonical particular tensor, compact-source horizon functional and
local HW one-jet** are qualified within their stated scope. Controls should be labelled
accordingly. Promotion to the mixed Green response requires the boundary,
homogeneous/gauge and SK gates above; promotion to the selected diagram
requires the further surface/contour work. No gate requires this sidecar
to solve the entire completion before returning its findings.

Verification performed in this review: direct derivation of the moments,
indicial log coefficient, canonical half-vertex and Green boundary form;
an in-memory SymPy check of all three `Gamma^a_pp|m=0`, the isometry/kernel
identity (9), the scalar asymptotic equation through `z^3`, the component
expansions (3), and the zeroth radial moment. All returned the stated
identities. The HW one-jet was independently checked by (11),(12).
No parent tensor/source numerical suite was duplicated and no independently
evaluated numerical metric, displacement, diagram or entropy coefficient
is reported.
Only this document was written. All sidecar commands are terminal; the
full goal remains active and incomplete.
