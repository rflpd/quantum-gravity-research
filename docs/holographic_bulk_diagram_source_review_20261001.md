# Selected graviton diagram and Euclidean source review

2026-10-01. Independent bounded review under the authorized reconstruction
work. This document does not compute the selected diagram, establish a
primary-state dictionary, or evaluate the parent's mode-pair kernel, norm,
or range. Its deliverable is a source map and a reproducible equation setup,
with the normalization and AdS3 issues left visible.

## Evidence and conclusion

Primary source: Bhattacharya and Parrikar, *Modular Witten diagrams and
quantum extremality*, arXiv:2512.11754v2, 14 April 2026. All numbered paper
equations below refer to this version:

- [Archived text](../data/derived/holographic-model-audit-v1/2512.11754v2.txt),
  SHA256 `31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7`.
- [Archived PDF](../data/raw/holographic-model-audit-v1/2512.11754v2.pdf),
  SHA256 `169b4d656963817f26473702be368d96e807872d1c7a313aad1fd69f0d1d7d8a`.
- Read the [goal](holographic_bulk_reconstruction_goal_20261001.md),
  [bulk-state results](holographic_bulk_state_results_20261001.md), and the
  fixed theory in [forward synthesis](holographic_model_forward_synthesis_20261001.md).
  PDF text extraction independently checked footnote 8 and (4.66)-(4.73).
- Incorporated the parent's subsequent
  [source protocol](holographic_bulk_source_protocol_20261001.md),
  [source argument](holographic_bulk_source_argument_20261001.md), and
  normalization definitions in [source code](../scripts/holographic_bulk_source.py).
  Their mode/norm tests were not rerun or duplicated in this review.

The selected object is **Figure 4(a)**, the s-channel scalar-stress/graviton
exchange with one Euclidean and one Lorentzian vertex. It is not the full
s-channel, the full relative entropy, or the entropy coefficient. The paper
already permits one scalar. Large flavor number is an optional suppression
of other diagrams, not a hypothesis required to define Figure 4(a).

A smooth compactly supported cylinder source for a properly defined scalar
double-trace primary maps into the paper's half-plane preparation and
interval/ball class. The explicit weights are below. This establishes the
preparation class, not equality with a one-particle primary or affine
mixture. The parent's actual source is not compactly supported in the
Euclidean past: its mapped source is C2 but not C3 at the compactified past
point. It therefore does **not** satisfy a globally smooth plane-source
claim. The parent's subsequently proposed compact profile fixes this
regularity issue and maps explicitly to the paper's half-space source
class, as proved below. It is a changed source under testing, not an
automatic replacement for the frozen noncompact-source results.
A smooth past cap also gives an approximation in the same local
composite family; recovering the uncapped diagram needs a separate limit.
A normalized, evaluated AdS3 Figure 4(a), including its surface
term, remains missing. In particular, the printed derivation is not a
consistent numerical normalization specification without resolving the
issues recorded below.

## Exact paper conventions and scope

The state is the normalized version of the ket path integral (4.2), with
action insertion `+lambda J O^(2)` and consequently exponential
`exp(-lambda integral J O^(2))` on Euclidean time less than zero. The bra
uses the reflected complex-conjugate source. The ket source must turn off
smoothly at the preparation slice. Use compact support strictly away from
that slice for the proposed reproduction, which is stronger and simpler.
The state is pure globally, with generally noncoherent scalar matter.
`O^(2)=:OO:` in section 4.2; no `1/sqrt(2)` normalization is specified.

The source amplitude is small and order one in the large-N counting.
Background: vacuum CFT on a half-space or ball, pure AdS bulk, geometric
vacuum modular flow. Boundary dimension is `d`, bulk dimension `d+1`,
surface dimension `d-1`; the derivation specifies no scalar mass or Delta.
AdS radius is set to one. The approximation retains semiclassical
backreaction through `h=O(lambda G_N)`, ignores graviton loops/fluctuation
entropy, and studies a selected `O(lambda^2 G_N)` relative-entropy term
(sections 1.1, 3.3, 4.2). Those omissions cannot establish their cancellation
in the full single-scalar problem.

Crucial normalization: (4.8) explicitly defines

\[
S_{\rm CFT}^{(2)}=\left.\partial_\lambda^2
D(\rho_R(\lambda)\Vert\rho_R(0))\right|_0,
\qquad D(\lambda)=\tfrac12\lambda^2 S_{\rm CFT}^{(2)}+O(\lambda^3).
\]

The paper also uses superscripts as perturbative order labels in (3.36).
An implementation must consistently distinguish `h_1=partial_lambda g|0`
from the actual perturbation `lambda h_1`. Do not attach another factor
of two, or another lambda, to (4.55).

With boost angle `s`, not modular time measured in units of `K=-log rho`,
(4.9)-(4.13) give

\[
O^{(2)}(s)=e^{isK_0/(2\pi)}O^{(2)}(0)e^{-isK_0/(2\pi)},\quad
f(s)=4\sinh^2(s/2),\quad
S^{(2)}=-\int d\mu\int_{\mathbb R}\frac{ds}{f(s+i\tau_2)}
\langle O^{(2)}(\tau_1,Y_1)O^{(2)}(s,Y_2)\rangle.
\]

Here `dmu` includes both source insertions, both Euclidean time integrals
over a full circle of period `2pi`, both hyperbolic spatial volume measures,
and the conformal factors absorbed after (4.11). Connected/vacuum-subtracted
correlators are required if the chosen composite has nonzero vacuum mean.
There is no universal evaluated coefficient in the paper independent of J.

The vertex is printed literally as

\[
S_{\rm int}=\int d^{d+1}x\sqrt{-g}\,T^{ab}h_{ab}.\tag{4.24}
\]

There is **no displayed 1/2**. The gravitational symplectic current is
`omega_grav=(8 pi G_N)^(-1) P^(abcdef)
(delta g_bc wedge_field nabla_d delta g_ef) epsilon_a`, (3.12), with

\[
P^{abcdef}=g^{ae}g^{bf}g^{cd}-\tfrac12g^{ad}g^{be}g^{cf}
-\tfrac12g^{ab}g^{cd}g^{ef}-\tfrac12g^{ae}g^{bc}g^{fd}
+\tfrac12g^{ad}g^{bc}g^{ef}.\tag{3.13}
\]

Footnote 8 explicitly gives a factor `1/2` in the field-space wedge.
Thus on two variations p,q the coefficient of
`P (p_bc nabla_d q_ef-q_bc nabla_d p_ef) epsilon_a` is
`1/(16 pi G_N)`. The printed `1/(8 pi G_N)` is not itself a doubled
canonical energy. The linearized Einstein source convention is
`E^(1)(h)=8 pi G_N Delta<T>`, (2.1); (1.2) omits that factor.

## Diagram, contours, and surfaces

Use different symbols for the stress leg and the graviton leg; the paper's
typography is easy to conflate:

\[
\mathsf K_{ab}(x|b)=\langle T_{ab}(x)O^{(2)}(b)\rangle,\qquad
G_{abcd}(x,y)=\langle h_{ab}(x)h_{cd}(y)\rangle.\tag{4.25,4.27}
\]

Equations (4.26),(4.28) define causal legs by `i` times the difference of
the two `i epsilon` boundary values; (4.28) explicitly equals
`i<[h(x),h(y)]>`. The TT conditions (4.29) are
`g^(ab) h_ab=0`, `nabla^a h_ab=0`. The stated reason for this gauge is the
absence of spacelike gauge-artifact cuts. Bulk integrals below include the
invariant measure, which (4.30) abbreviates as `d tau d x-tilde`.

The selected SK graph before modular integration is exactly the topology

\[
\mathcal W_a(b_1;s,Y_2)=
\int_0^{2\pi}d\tau_x\int d\widetilde x
\int_0^s ds_y\int d\widetilde y\,
\mathsf K^{ab}(x|b_1)G_{abcd}(x,y)
\mathsf K_C^{cd}(y|s,Y_2).\tag{4.30}
\]

The Euclidean circle attaches to a single forward/backward Lorentzian
time fold. Euclidean-Euclidean and Euclidean-Lorentzian lines are analytic
Wightman/Schwinger functions; Lorentzian-Lorentzian lines are causal.
For positive s the Lorentzian vertex lies in the causal past of the second
boundary insertion, between 0 and s. Negative s needs the reversed
orientation and advanced continuation, not an integral over the same
positive-time domain. Figure 4(b) cancels between the two fold branches;
4(c),(d) do not generally vanish (section 4.2, Appendix E).

The cut on the complete time-reflection slice Sigma uses linearized
graviton solutions and their symplectic normalization (4.31)-(4.33).
It produces

\[
\mathcal W_a=\int_\Sigma\omega_{\rm grav}(\mathcal H_1,\mathcal H_{C,2}),
\quad
\mathcal H_{pq}(\sigma|b)=\int_E\mathsf K^{ab}(x|b)G_{abpq}(x,\sigma),
\quad
\mathcal H_{C,rs}(\sigma|s,Y)=\int_0^s\mathsf K_C^{cd}(y|s,Y)
G_{C,cdrs}(\sigma,y).\tag{4.34--4.36}
\]

The asserted identifications with `<h O^(2)>` and the commutator are
(4.37),(4.38). Completeness, constraints, boundary conditions, the factors
of i, and the gravitational inner product must be implemented, not assumed
from a symbolic cut identity.

Equations (4.39)-(4.44) justify this SK graph by a Euclidean geometry of
period `2pi alpha`, `alpha>1`. Split each vertex integral into regular
`(0,2pi)` and excess `(2pi,2pi alpha)` pieces. The resulting T2 is the
selected graph: split the excess vertex integral at the moving insertion
theta, continue theta to `2pi alpha+i s` or `2pi+i s` on its respective
side of the cut, deform both paths without crossing singularities, then
take `alpha -> 1`. The discontinuity is the causal leg. T1 corresponds
to both Euclidean vertices, T3 cancels, T4 has both Lorentzian vertices.
The more general replica prescription (4.45),(4.46) is not a proof for
nonlocal modular flow; the present reproduction uses local vacuum flow.

After (4.47), causal support restricts Sigma to the wedge homology surface
r. Equations (4.48)-(4.51) integrate the causal leg against the kernel,
express it as a discontinuity, and close a KMS strip of height `2pi i`.
Retain the vertical contours explicitly:

\[
\widehat I_{ab}(C_\pm)=\mp i\lim_{L\to\infty}
\int_{\pm L}^{\pm L+2\pi i}\frac{ds}{f(s+i\tau_2)}
\mathcal H_{ab}(\sigma|is,Y_2).\tag{4.51}
\]

The relevant double pole is `s=-i tau_2` modulo `2pi i`. For
`0<tau_2<2pi`, its representative inside the displayed upper strip is
`i(2pi-tau_2)`. The pole residue is converted to the Lie derivative along
`xi=2pi(x^+ partial_+ - x^- partial_-)`, yielding the claimed pole answer
`Omega_r^grav(h_1,L_xi h_1)`, (4.52)-(4.55).

Equations (4.56)-(4.64) boost both the location and the tensor indices.
The vertical integrals vanish pointwise away from the horizons under the
assumed decay, but have distributional horizon support. One must smear
before taking `L -> infinity`. The source-smeared formula to use as a
target is (4.67), not the malformed (4.65):

\[
I_{++}(C_-)=-2\pi\delta(x^+)\int_0^\infty du\,(h_1)_{++}(u,0,y).
\]

There is an analogous `I_--(C_+)`; its sign and index conventions need the
explicit reversed-contour derivation, which the paper does not show.
On `r: x^+=x^-`, these distributions localize at the bifurcation/QES
surface `X: x^+=x^-=0`. Appendix A, not the erroneous `rho=0` sentence
after (1.5), fixes the Rindler horizon at radial coordinate 1.

The claimed surface comparison (4.66)-(4.73) uses

\[
\Omega_r^{\rm grav}(h_1,\mathcal L_\zeta g_0)
=-\int_X\chi_\zeta(h_1)-\int_r\zeta^a\langle T_{ab}\rangle_1\epsilon^b,
\quad \chi_\zeta=\delta Q_\zeta-i_\zeta\theta,\quad\zeta=[\xi,V].
\tag{4.68;3.7}
\]

The intended gravitational target is
`Omega_r^grav(h_1,L_xi h_1) - integral_X chi_[xi,V](h_1)`, (3.44).
Generalized Hollands-Wald gauge holds the QES at its background coordinate
location and imposes the Killing equation at X. Write
`gamma=h_1+L_V g_0`; Appendix D requires both the value and first derivatives
of V at X, not only its normal displacement. Its independently stated
normal component is

\[
(V_+)_X=(v_+)_X=\tfrac12\int_0^\infty du\,(h_1)_{++}(u,0,y).
\tag{2.24;4.72;D.5}
\]

Indices here are **lowered** normal indices. In Appendix A at X,
`g_+-=1/2`, so raising one exchanges normal directions and supplies a
factor of two. A reproduction must not identify `V_+` with `V^+`.
The remaining first-derivative conditions are (D.6)-(D.8).

The stress term in (4.68) is of the same required order. The paper expects
its dependence on the extension of V into r to cancel against the other
matter diagrams and explicitly does not compute that cancellation (end
of section 4.4). It cannot simply be discarded in a full bulk sum.
Likewise, the parent comparison target is (3.40):

\[
S_{\rm CFT}^{(2)}=
\Omega_r^{\rm grav}(g_1,\mathcal L_\xi g_1)
+\left[\int_r\xi^a(\langle T_{ab}\rangle\epsilon^b)^{(2)}
-S_{\rm bulk}^{(2)}\right].
\]

The bracket includes backreaction of both stress and volume form; it is
not automatically free-matter relative entropy on a fixed metric.

## Boundary conditions and hypotheses

The setup assumes Dirichlet asymptotic data and an Einstein-Hilbert plus
matter action with Gibbons-Hawking-York and holographic counterterms,
(3.1). Renormalized Brown-York charges are used at the conformal boundary,
(3.10). V must decay there so that the omitted asymptotic charge vanishes;
the paper permits V supported near X. Decay of `x^+ partial_+ V_+` is also
needed for the integration by parts in (4.71). Normalizable metric data
must not be confused with setting all boundary charges to zero.

The QES displacement argument additionally uses vacuum ANEC annihilation
at linear order in lambda, (2.22), decay/uniqueness of the transverse
harmonic problem, and absence of Lorentzian stress-tensor sources.
The subregion semiclassical symplectic construction assumes the late
modular-time vacuum limit (3.25) and the Connes-cocycle purification
properties (3.27),(3.28). Smooth preparation alone does not prove those
limits for an implemented source. KMS analyticity, causal support,
decay at the large-real-s ends of the strip, and justified exchanges of
smearing, discontinuities, and limits are separate contour requirements.

No explicit common UV regulator, finite composite subtraction scheme,
corner prescription, or complete graviton entropy/dressing prescription
is supplied by (4.24)-(4.73). For reproduction introduce a common radial
cutoff, boundary point splitting, finite modular cutoff L, and regulated
horizon distributions. Match the corresponding local counterterms and
corner contributions before removing cutoffs. A symmetric delta-function
convention can incorrectly introduce 1/2: footnote 14 specifies the
one-sided horizon smearing and discusses why the opposite wedge does not
contribute. The source support condition does not remove coincident
two-source UV singularities of an irrelevant composite.

## Cylinder-to-paper source map

This subsection is an explicit derivation, not a formula quoted from the
paper. Set boundary radius one, `v=tau_c+i phi`, `z=exp(v)` and choose

\[
w=x+i t_E=i\frac{z-1}{z+1},\qquad
\Omega_c=\left|\frac{dw}{dv}\right|
=\frac{1}{\cosh\tau_c+\cos\phi},\qquad
ds_{\rm plane}^2=\Omega_c^2 ds_{\rm cyl}^2.
\]

The ket half-cylinder `tau_c<0` maps to `Im w<0`; its preparation circle
maps to the real line with `x=-tan(phi/2)`. Reflection satisfies
`w(-tau_c,phi)=conjugate(w(tau_c,phi))`. An interval
`-a_c<phi<a_c`, with opening angle `2a_c<2pi`, maps to the ball/interval
`-a<x<a`, `a=tan(a_c/2)`. Place the coordinate pole outside the interval.

For a scalar primary Q of dimension delta,
`Q_plane(w)=Omega_c^(-delta) Q_cyl(v)`. Equality of source actions gives

\[
\int d\tau_c d\phi\,J_c Q_c
=\int d^2w\,J_p Q_p,\qquad
\boxed{J_p(w)=\Omega_c^{\delta-2}J_c(v(w)).}
\]

The boundary source has mass dimension `2-delta`. The weight is for the
**composite**, not for a single O. At leading generalized-free order,
`delta=2Delta=3` for the fixed `Delta=3/2` scalar, so `J_p=Omega_c J_c`.
Support `-T<tau_c<-eta<0` gives compact plane support a positive distance
from the real preparation line, with no cylinder-map pole on the support.
This is an actual member of the paper's (4.2) class. Noncompact tails need
their own transformed falloff estimates.

For the final hyperbolic thermal coordinates in (4.13), use

\[
w=a\tanh[(u+i\vartheta)/2],\quad
\Omega_h=\frac{a}{\cosh u+\cos\vartheta},\quad
ds_{\rm plane}^2=\Omega_h^2(du^2+d\vartheta^2),\quad
J_H=\Omega_h^{2-\delta}J_p
=(\Omega_c/\Omega_h)^{\delta-2}J_c.
\]

Here `vartheta` is periodic with period `2pi`, `H^1` has coordinate u,
and it is this source, reflected on the bra, that enters dmu. Cylinder
Euclidean time is not the paper's modular angular coordinate. The Weyl
anomaly of the vacuum partition function cancels in normalized states;
source-dependent local terms and operator mixing still require matching.

### Actual parent profile and the compactified origin

The parent's operator is `T2=:O^2:/sqrt(2)`, and its actual cylinder source
is `J_c=j/(2pi)` with

\[
j=e^{-a s-1/s},\qquad s=-\tau_c-g>0,\qquad a=1,\quad g=\tfrac12,
\]

and zero for `tau_c>=-g`. Its smooth support edge and finite leading ket
norm are established in the parent argument. They do not imply smoothness
at a point added by conformal compactification.

First use the exponential chart `z=exp(tau_c+i phi)`, `r=|z|`. Here
`ds_z^2=r^2 ds_cyl^2`, so the unit-composite source of dimension 3 is

\[
J_z(r)=r J_c(\log r)
=\frac{e^{ag}}{2\pi}r^{a+1}
\exp\left[-\frac1{-\log r-g}\right],\qquad 0<r<e^{-g}.
\]

At the outer support circle the source extends by zero smoothly. At the
origin let `L=-log r-g` and `C=e^g/(2pi)`. For a=1,

\[
J_z(r)=Cr^2\left(1-\frac1L+O(L^{-2})\right),\qquad
\frac{d^3J_z}{dr^3}\sim-\frac{2C}{rL^2}.
\]

Extending `J_z(0)=0` gives a C2 function in Cartesian coordinates with
Hessian `2C delta_ij` at the origin, but the third derivative on the
positive real axis diverges. The inverse-log correction prevents C3 and
therefore C-infinity, despite the leading `r^2` being a polynomial. A
small anomalous composite dimension would further modify the radial
power; it cannot simply be omitted in a full order-G source dictionary.

The subsequent Mobius map `w=i(z-1)/(z+1)` is a nonsingular coordinate
change at z=0, with nonzero smooth Weyl factor `2/|1+z|^2`. It moves this
same regularity defect to `w=-i`, inside the ket half-plane; it does not
repair it. The reflected bra has the corresponding defect at `w=+i`.
This explains why smoothness on the cylinder is insufficient even though
the half-plane source remains separated from its preparation line.

Equation (4.2) explicitly requires smooth turnoff at the preparation slice;
it does not explicitly impose global C-infinity at every interior point.
Thus this finding is not a proof that the parent source is excluded by
the paper. It is a boundary on what is established: the formal source
transformation and leading finite-norm tangent are valid, while extension
of the diagram/contour manipulations to this C2 source must be checked.
In particular, the regulator removal, source-coincidence subtraction and
large-modular-time limits need estimates for this profile.

A concrete admissible approximation is
`j_S(s)=j(s) chi(s-S)`, where chi is smooth, equals one for its argument
at most zero, and equals zero for its argument at least one. For example,
with `b(t)=exp(-1/t)` for t>0 and zero otherwise, use
`chi(t)=b(1-t)/(b(t)+b(1-t))`. Then `j_S` vanishes for `s>=S+1`,
so its plane source is identically zero near the origin and is globally
smooth. Every finite S preserves the pure local-double-trace preparation,
the gap, the angular normalization, and the same theory, but changes the
source. The parent's positive tail estimates give a route to convergence
of leading ket tangents. They are not bounds on the order-G diagram or
its surface contribution. Establish those bounds before identifying a
limit of capped diagrams with the actual uncapped source.

### Parent's compact-profile proposal: conformal audit

The parent's subsequent candidate, to be tested before any migration, is

\[
j_{\rm c}(s)=\exp[-a s-1/s-1/(L-s)]\quad(0<s<L),\qquad
j_{\rm c}=0\quad\hbox{otherwise},\qquad
a=1,\ L=2,\ g=\tfrac12,
\]

with `s=-tau_c-g` and `J_cyl=j_c/(2pi)` still coupling to the unit T2.
It and all derivatives vanish at both support edges. Its exponential-chart
support is the closed annulus `e^(-g-L)<=|z|<=e^(-g)`, strictly away from
z=0 and the preparation circle. Consequently multiplying by any smooth
conformal weight on this annulus and extending by zero is C-infinity;
there is no inverse-log defect at a compactification point.

For the parent's particular half-space chart use

\[
w=-i\frac{1+z}{1-z},\qquad
\Omega=\left|\frac{dw}{d(\tau_c+i\phi)}\right|
=\frac{2r}{|1-z|^2},\qquad
J_w=\Omega^{\Delta_{T2}-2}J_{\rm cyl}=\Omega J_{\rm cyl}
\quad(\Delta_{T2}=3).
\]

Direct computation gives

\[
\operatorname{Im}w=-\frac{1-r^2}{|1-z|^2}<0,\quad
|\operatorname{Im}w|\ge\frac{1-r}{1+r}\ge\tanh(g/2),\quad
|w|\le\frac{1+r}{1-r}\le\coth(g/2).
\]

These are uniform bounds on the support, so its image is compact and a
positive distance from the real preparation cut. On the preparation
circle `w=cot(phi/2)`, hence `R=(0,infinity)` has preimage
`0<phi<pi`. Reflection of cylinder time is complex conjugation of w,
which gives the required bra source with the same gap. Thus both the
claimed region map and the sign of the source Weyl weight are correct.
The Jacobian factor belongs to the action measure: there is no extra
unabsorbed `r`, `Omega`, or `2pi` after using `J_w=Omega J_cyl` with
the plane measure `d^2w`.

If the calculation instead retains the paper's Q=:OO:, use
`J_w,paper=Omega j_c/(2pi sqrt(2))`. If it retains unit T2, use
`J_w,unit=Omega j_c/(2pi)` and divide each unnormalized-Q boundary leg
by sqrt(2). These give the identical physical source action. At finite
G replace dimension 3 by the renormalized composite dimension and match
the mixing/counterterms described below. Compact support makes this
weight smooth even if that dimension is nonintegral; it does not remove
the interacting-composite normalization problem.

This is a defensible source-chart adaptation to the actual paper's
half-space **preparation class**. It is not the old source at finite L,
nor the primary/affine mixture, nor a calculation for a small interval.
The stated positive bound `j_c<=j` permits reuse of appropriate upper
bounds for positive moment/norm tails; their numerical tests are the
parent's work and are not claimed as performed here. It does not itself
bound a signed gravitational contour integral or prove the full
interacting finite-lambda path integral exists.

## Composite and single-real-scalar normalization

Choose unit `<O(x)O(0)>=|x|^(-2Delta)` and define Q by a fixed vacuum
point-split/OPE subtraction. At generalized-free order
`Q=:OO:` is a scalar primary of dimension `2Delta`, with
`<Q(x)Q(0)>=2|x|^(-4Delta)`. A unit composite is `Q/sqrt(2)`;
to represent the same deformation its source is `sqrt(2) J`.
Both Wick contractions at a stress leg must be retained for one real
scalar. Large-N_F removal of crossed channels changes the full model.

For the parent's actual `T2` and J_c, the source in the paper's unnormalized
Q convention is `J_Q=J_c/sqrt(2)` in every chart. Equivalently retain J_c
and divide each stress or graviton boundary leg below by sqrt(2). At fixed
numerical J this divides a two-leg diagram by two; converting the source
and operator together leaves the physical deformation unchanged. Do not
use both conversions at once. The parent's `1/(2pi)` angular measure
factor belongs to J_c and survives the conformal source transformation.

Vacuum normal ordering on the cylinder uses the corresponding contraction
`[2(cosh(tau_1-tau_2)-cos(phi_1-phi_2))]^(-Delta)`, with point splitting
transformed consistently from the plane. Subtracting just a flat leading
power and ignoring finite or curvature-dependent terms does not establish
the primary transformation law used above. In the interacting theory
renormalize the full singular OPE, including allowed operator/descendant
mixing, fix vacuum mean and normalization, and project onto the desired
double-trace primary (usually `[OO]_(0,0)`). If Q is not that primary, use
its full transformation law and the induced extra sources.

At order G its dimension can be `delta=3+gamma_Q(G)` even while the
physical single-trace Delta stays fixed. The transformed source then
contains `gamma_Q log Omega`. This correction affects the full order-G
relative entropy through the leading matter contribution. It changes an
already order-G selected graph only at the next order, provided the
perturbative expansion and counterterms are consistently fixed. Local
source-squared counterterms and reflection-compatible state normalization
must also be included when defining the full source family.

For a concrete canonical convention, take

\[
S=\frac1{16\pi G}\int\sqrt{-g}(R+2)
-\frac12\int\sqrt{-g}\big((\nabla\varphi)^2+m^2\varphi^2\big)
+S_{\rm GHY}+S_{\rm ct},\qquad m^2=\Delta(\Delta-2)=-\tfrac34.
\]

Use standard reflecting quantization, renormalized `c=3/(2G)`, no
independent finite scalar quartic, and the fixed physical mass. With this
canonical bulk scalar and unit boundary O, the separated Poincare mixed
kernel is

\[
k(X;b)=\langle\varphi(z,x)O(b)\rangle
=\frac1{\sqrt{2\pi}}
\left[\frac{z}{z^2+|x-b|^2}\right]^{3/2}.
\]

This follows from `C_Delta=Gamma(Delta)/(pi Gamma(Delta-1))=1/(2pi)`
and boundary two-point coefficient `(2Delta-2)C_Delta=1/(2pi)` before
rescaling O. With the canonical physical stress tensor, Wick contraction
gives a concrete non-mode starting point for (4.25):

\[
\mathsf K_{ab}(X|b)=2\nabla_a k\nabla_b k
-g_{ab}\big((\nabla k)^2+m^2 k^2\big),
\quad
\langle T_{ab}\rangle_1=-\int_E d^2b\,\widetilde J(b)\mathsf K_{ab}(X|b).
\]

The minus sign follows from (4.2); use connected correlators and the full
ket-plus-bra source. This formula is for separated points at leading G,
not a renormalization prescription at coincident points. In this canonical
metric convention `g=g_0+h`, the physical vertex is
`(1/2) integral sqrt(-g) T^(ab) h_ab`. Accordingly a selected exchange has
two such factors, before the Wick contractions already included in
`mathsf K`. Reconciling this with the literal (4.24) is mandatory; silently
using its unit vertex with a canonical metric propagator would give a
factor-four error. The paper does not explicitly supply the rescaling
dictionary that resolves this difference.

## Printed issues and the AdS3 gate

These are unresolved reproducibility issues, not a claim that the paper's
physical conclusion is false:

1. The source sign in (4.3) is opposite to expanding (4.2) unless J has
   implicitly been redefined. Its displayed (4.4) angular domains and
   arguments also need a consistent periodic/reflection convention.
   Define the bra by reflection of the actual ket action.
2. Equation (4.32) writes a real unit symplectic mode norm, whereas (4.33)
   inserts an additional i in the completeness step. Equations
   (4.26),(4.28),(4.49) use `i Disc`, while (4.38) calls a bare commutator
   causal. Fix a single Pauli-Jordan and complex mode convention from
   canonical commutation relations and derive all fold signs from it.
3. The overall minus in (4.47), the plus Lie derivative in (4.53), and
   the positive pole result (4.54) do not follow by literal substitution.
   Equation (4.48) replaces tau_2 by epsilon without explaining the shift;
   (4.53) changes the boundary argument to zero; (4.56)-(4.58) omit the
   `1/(2pi)` in modular evolution used in (4.9). Use boost angle throughout
   and redo the residue with a fixed strip orientation.
4. Equation (4.65) lacks the delta distribution and has mismatched horizon
   arguments/integration variables; (4.67) is the meaningful stated
   distribution. The signs between (4.63),(4.64) also require checking.
   Equation (4.44)'s last line writes a graviton argument `is` where the
   vertex variable should be `is_y`.
5. Literal integration by parts of the printed last line of (4.71) gives
   `integral h_++ = -pi V_+(0)`, assuming the stated endpoint decay. It
   does not give (4.72). Both extractions from the archived PDF confirm
   the printed formula. Equations (2.24),(D.3)-(D.5) independently state
   the intended `V_+=integral h_++/2`; derive the distributional charge
   comparison anew instead of treating (4.71) as a verified intermediate.
6. Equations (3.42),(3.43) also change the sign of the surviving surface
   term in the displayed algebra. Fix orientations of X and r directly
   with (3.33)/(4.68); do not infer a numerical surface sign from this
   displayed transition alone.

In three bulk dimensions a complete basis of local propagating graviton
polarizations is empty, but boundary metric degrees of freedom and matter
constraints remain. Thus neither a zero result obtained by dropping the
graviton sector nor a higher-dimensional polarization sum transplanted to
d=2 implements (4.31)-(4.33). Specify Brown-Henneaux/Dirichlet boundary
conditions, retain the boundary sector in the symplectic form, and construct
the appropriate Green function or solve the constrained metric problem.

There is a useful special simplification at the fixed dimension. For the
separated-point Poincare kernel above,
`(nabla k)^2=Delta^2 k^2`. Thus in three bulk dimensions

\[
\mathsf K^a{}_a=-\big[\Delta^2+3\Delta(\Delta-2)\big]k^2
=-2\Delta(2\Delta-3)k^2=0\quad(\Delta=3/2).
\]

The scalar equation also gives `nabla^a mathsf K_ab=0`. These are direct
checks for this local double-trace stress leg, not an assumption that the
minimal scalar stress operator is traceless. The sourced trace equation
`-delta R/2=8pi G Delta<T^a_a>` consequently presents no separated-point
obstruction to TT gauge for this first-order source. A generic massive
scalar source would present such an obstruction, since a TT perturbation
on an Einstein background has `delta R=0`. Contact terms, higher-order
state corrections, and the metric boundary sector still require their
own treatment. Do not extend this special cancellation to the full
backreacted state or drop the matter term in (4.68).

## Smallest concrete reproduction and remaining work

The smallest proposed setup with the source-chart issue removed is the
canonical single-real-scalar theory above, unit T2, the parent's compact
`L=2` profile, and cylinder semicircle `0<phi<pi`. Use the parent's
half-space map just derived and reflect the ket source onto the bra.
There is one small amplitude lambda. Evaluate Figure 4(a) for this
specific compact source once the parent's source tests pass; preserve the
source change explicitly. This requires no large-flavor limit and no
primary/mixture transplantation.

The original uncapped `j=exp(-a s-1/s)` is still a legitimate finite-norm
cylinder tangent, but its direct diagram reproduction would need a
justification that the mapped C2 regularity suffices for the regulated
diagram and all its limiting steps.

For the smallest globally smooth alternative, fix the explicit cap above
at `S=1`: the source is then supported in `-5/2<tau_c<-1/2` and agrees
with the parent profile for `0<s<=1`. Report its Figure 4(a) as a
**capped-source** result. It stays in the same local-composite pure-state
class and changes no field content, but is not the parent's exact source.
An S sequence with a controlled diagram limit is needed to recover that
source. Neither choice constructs the fully interacting finite-lambda
irrelevant deformation without composite-source counterterms.

The bounded reproduction can now be specified without computing the
parent's mode-pair data:

1. Fix the metric-vertex normalization, boost/commutator convention and
   boundary composite scheme. Obtain the metric Green function from the
   quadratic canonical action with the AdS3 boundary/constraint sector.
   Check its normalization against `E^(1)h_1=8pi G<T>_1` and the boundary
   stress-tensor Ward identity. Do not fit to an entropy coefficient.
2. Insert the explicit k and stress leg above into the two-vertex SK
   integral (4.30), then the source/modular integral (4.47), with common
   cutoffs and both signs of s. Evaluate this route independently of a
   canonical-energy identity. Establish convergence or isolate its local
   subtraction terms.
3. Independently obtain h_1, evaluate the pole symplectic integral on r,
   extract both regulated horizon distributions, and compute V and
   `-integral_X chi_[xi,V](h_1)` with the same action and orientations.
   Check the generalized Hollands-Wald derivative conditions, not just
   the value of V. Track the stress term in (4.68) separately.
4. Compare the evaluated graph with its pole-plus-vertical decomposition,
   including signs, 2pi factors and the factor 1/2 converting S^(2) to a
   lambda-squared coefficient. Vary cutoffs and horizon smearing. Report
   any residual or finite counterterm dependence. Only then call the
   selected source-specific diagram reproduced.

None of those evaluations has been performed in this review. No numerical
diagram value or full order-G bulk sum is reported. The other s-channel,
crossed-channel, interacting-state, reference, counterterm and gravitational
entropy contributions remain outside this selected-diagram result; in the
single-real-scalar theory they cannot be removed by invoking large flavor
number. The surface formula by itself does not supply the missing matter
cancellation or a map to the primary/affine target.

Verification in this review: primary text and relevant PDF equations read,
archive hashes computed, explicit source Jacobian and conformal weights
derived, and the literal (4.71) endpoint inconsistency checked analytically.
Symbolic checks gave zero cylinder-Jacobian residual, the normalization
`C_(3/2)=1/(2pi)`, and the endpoint integral `-1` for `V_+=exp(-x^+)`
in the last line of (4.71), whose claimed endpoint value would be `+1`.
The stress-leg trace vanishes at Delta=3/2, and the original compactified
profile obeys `r L^2 (J_z/C)''' -> -2`, by symbolic checks. The compact
proposal's half-space image, derivative weight and support bounds were
checked directly above; no compact-profile norm or diagram test is
claimed in this review.
No numerical baseline, goal/status record, script or data file was edited.

## Addendum: separated particular metric leg at Delta=3/2

Follow-up independent challenge, 2026-10-01. The proposed tensor does solve
the separated canonical linearized Einstein equation, with the coefficient
given below. This is a local differential-equation result. It is not yet
the boundary-condition-fixed mixed graviton correlator in (4.37), the
causal composition in (4.36), a full metric propagator, or Figure 4(a).

### Derivation and normalization

Use Euclidean Poincare AdS3, `g_ab=delta_ab/z^2`, radius one, with
`R_ab=-2g_ab`. The boundary insertion b is fixed, z>0, and

\[
u=\frac{z}{z^2+|x-b|^2},\quad n_a=\nabla_a\log u,\quad
f=u^3,\quad k=\frac{u^{3/2}}{\sqrt{2\pi}},\quad
H_{ab}=\nabla_a\nabla_b f-g_{ab}f.
\]

Explicit differentiation of u gives

\[
n^a n_a=1,\qquad \nabla_a n_b=-g_{ab}+n_an_b,
\qquad \nabla_a f=3fn_a,
\qquad \nabla_a\nabla_b f=-3fg_{ab}+12fn_an_b.
\]

Consequently `Box f=3f` and `H_ab=4f(3n_a n_b-g_ab)`, which is
traceless. The divergence follows independently from the covector
commutation identity on this background:

\[
\nabla^a\nabla_a\nabla_b f
=\nabla_b\Box f+R_b{}^c\nabla_c f
=\nabla_b f,\qquad \nabla^a H_{ab}=0.
\]

For the canonical minimally coupled scalar with `m^2=-3/4` and the
unnormalized Q=:OO:, the previously derived Wick stress leg becomes

\[
\begin{aligned}
\mathsf K_{ab}
&=2\nabla_a k\nabla_b k
-g_{ab}\big((\nabla k)^2-\tfrac34 k^2\big)\\
&=\tfrac32 k^2(3n_an_b-g_{ab})
=\frac{3}{16\pi}H_{ab}.
\end{aligned}
\]

Both identical-scalar contractions are included here. There is no extra
factor of two to add at the metric equation. The unit T2 leg is
`mathsf K_ab/sqrt(2)`.

For completeness, the needed tensor Laplacian is the rough Laplacian
`Box H_ab=nabla^c nabla_c H_ab`, not a scalar Laplacian applied separately
to coordinate components. On curvature-minus-one AdS in dimension D,
commuting derivatives gives

\[
\Box(\nabla_a\nabla_b f)
=\nabla_a\nabla_b\Box f
-2D\nabla_a\nabla_b f+2g_{ab}\Box f.
\]

Setting D=3 and `Box f=3f` therefore yields

\[
\Box H_{ab}
=-3\nabla_a\nabla_b f+3g_{ab}f=-3H_{ab}.
\]

Define the canonical gravitational equation as
`E_ab=R_ab-(1/2)R g_ab-g_ab=8pi G T_ab`. On TT perturbations of this
background its linearization is

\[
E^{(1)}_{ab}(h)=-\tfrac12(\Box+2)h_{ab}.
\]

For example, `delta R_ab=-Box h_ab/2-3h_ab` and `delta R=0` in TT
gauge give this sign directly. It follows that

\[
E^{(1)}(H)=\tfrac12 H,\qquad
\boxed{h_{ab}^{\rm part}(X|b)=3G H_{ab}(X|b)
=16\pi G\,\mathsf K_{ab}(X|b)},\qquad
E^{(1)}(h^{\rm part})=8\pi G\,\mathsf K.
\]

Thus the proposed coefficient and sign are correct in the canonical
metric convention fixed in this review. This uses the physical Einstein
equation, independently of the unexplained unit vertex in printed
(4.24). For unit T2 divide the entire particular leg by sqrt(2).

There is a second derivation of `E^(1)(H)=H/2` that does not use the
tensor-Laplacian commutation formula. Set `v_a=(1/2)nabla_a f`; then
`nabla_a nabla_b f=(L_v g)_ab`. Diffeomorphism covariance on the vacuum
background gives `E^(1)(L_v g)=L_v E(g)=0`. For the separate conformal
variation `h_ab=f g_ab` in D=3, direct variation gives

\[
\delta R_{ab}=-\tfrac12\nabla_a\nabla_b f
-\tfrac12 g_{ab}\Box f
=-\tfrac12\nabla_a\nabla_b f-\tfrac32g_{ab}f,
\qquad \delta R=6f-2\Box f=0.
\]

Since `R=-6` and `Lambda=-1`,

\[
E^{(1)}(fg)=\delta R_{ab}+2fg_{ab}=-\tfrac12H_{ab},\qquad
E^{(1)}(\nabla\nabla f-fg)=0-(-H/2)=H/2.
\]

This independently fixes the local sign and coefficient. The word
pure gauge here describes a local differential identity: v can have
nontrivial boundary behavior at the source. It does not license removing
its boundary charge, discarding it from the symplectic/surface integral,
or identifying the complete sourced H with a pure-gauge perturbation.

For a compact smooth unit-T2 source on the full ket-plus-bra Euclidean
boundary, define

\[
F_J(X)=\int d^2b\,\widetilde J_{\rm unit}(b)f(X|b),\qquad
(h_1^{\rm part})_{ab}
=-\frac{3G}{\sqrt2}(\nabla_a\nabla_b-g_{ab})F_J.
\]

At any fixed interior Euclidean point these integrals and their
derivatives are well defined; differentiation commutes with the compact
source integral. The minus sign is from the ket/bra action insertion
`exp(-lambda integral J T2)`, not from the Einstein Green function.
It gives `E^(1)(h_1^part)=8pi G<T>_1` with the sign already used above.
This is a usable candidate for the next metric-leg calculation. With a
paper-normalized source use instead `-3G integral J_Q H`; applying both
the source conversion and a second leg division would be incorrect.

### Causal continuation is still a separate prescription

Tensor components, their time indices and covariant derivatives must all
be analytically continued, not just the denominator u. The differential
identities then continue away from singularities. To exhibit the missing
distributional information, take ordinary Poincare relative time t and
set `D=z^2+|x-b|^2-t^2`. With the explicit Wightman boundary-value choice

\[
f^>=\frac{z^3}{(D+i0\,\operatorname{sgn}t)^3},\qquad
f^<=\frac{z^3}{(D-i0\,\operatorname{sgn}t)^3},
\]

the identity `(D+i0)^(-3)-(D-i0)^(-3)=-i pi delta''(D)` gives

\[
i(f^>-f^<)=\pi z^3\operatorname{sgn}t\,\delta''(D).
\]

For this rational particular solution the discontinuity is supported on
the null locus. Absence of a noninteger branch power does not mean its
commutator vanishes. A candidate causal leg in the convention
`i<h Q-Q h>` is `3G(nabla_a nabla_b-g_ab)` applied to this distribution,
with the unit-composite division when needed. Derivatives must act on
the entire distribution, including its prescription. Reversing the
Wightman ordering reverses the sign, and a bare commutator differs by i.
This explicitly preserves the distinction between the paper's
(4.28)/(4.49) convention and its printed (4.38).

The actual diagram flows a boundary insertion along an AdS-Rindler
modular orbit. Transform the tensor and continue along that orbit before
using the s-integral; Poincare time t is not its boost parameter s.
No equality with the retarded/advanced fold composition (4.36) is proved
by this local discontinuity example. Initial/final gluing conditions,
boundary terms, homogeneous solutions and distributions at boundary
coincidence must be matched to that composition.

### Boundary and uniqueness limits

The complete mixed metric response can be
`h_leg=h_part+h_hom`, where `E^(1)h_hom=0`, with residual gauge freedom
and possible boundary-supported terms. TT gauge and the sourced equation
do not fix this addition. Require the same boundary data, Euclidean
regularity/state preparation, SK gluing and renormalization scheme as
the target correlator. In AdS3 the boundary graviton sector still matters
even though there are no local vacuum graviton polarizations.

At a fixed boundary point distinct from b, f is O(z^3). Near a source
point, smearing changes that behavior. Indeed the elementary integral is

\[
\int_{\mathbb R^2}d^2r\,
\frac{z^3}{(z^2+r^2)^3}=\frac{\pi}{2z},\qquad
F_J(z,x)=\frac{\pi}{2z}\widetilde J_{\rm unit}(x)+O(z)
\]

for a smooth Euclidean source, with further derivative/contact terms in
the expansion. The Hessian and metric term in h_part therefore produce
stronger boundary behavior on the source support. Compact support does
not remove these local irrelevant-source terms. A pointwise normalizable
falloff argument away from b cannot justify commuting the boundary limit
with source smearing. Boundary conditions and composite/source
counterterms must accommodate or subtract the local terms consistently.

At boundary points in an open neighborhood of the preparation cut the
gapped compact source is zero; the separated expansion is instead
`F_J=O(z^3)`. Its continuation to finite real Lorentzian points is separated
from the Euclidean insertions, but this does not settle null-distribution
or large-modular-time limits. In particular, the horizon integrals and
the limit to X in the surface term still need their own control.

A useful further boundary check is the separated CFT Ward identity:
for a properly renormalized scalar primary Q of dimension 3,
`<T_CFT Q>=0` away from contacts in the vacuum. Thus any candidate mixed
metric response must yield the corresponding vanishing separated
linear Brown-York stress response, allowing prescribed contact terms.
This constrains possible boundary additions; it does not, by itself,
prove uniqueness of the mixed response or cancellation of surface charges.

Verification: an independent symbolic coordinate calculation with b=0,
general interior coordinates `(z,x,y)` and the Poincare Christoffel symbols
checked `H=4f(3nn-g)`, zero trace, all three divergences, and
`Box H+3H=0` in all six independent tensor components. The rough
Laplacian differentiated both tensor indices and the derivative index.
The curvature-commutator derivation above explains those checks; the
stress coefficient and Einstein equation then follow algebraically.
No file other than this review was written. No metric boundary problem,
modular diagram, horizon integral or entropy coefficient was evaluated.

Final bounded-review provenance update: the parent subsequently reports
that the compact-source batch passed its gates and replay, with norm
`1.79529538815689e-6`, two-route relative discrepancy `1.23e-14`, and
345 passing tests (268 holographic, 67 entropy, 10 citation). These are
parent-reported results, not tests rerun in this independent review.
They supersede the earlier pending-source-test description for that batch
only. The canonical metric-leg checks are the parent's next step; no
full Green-function choice or selected-diagram reproduction follows from
the source tests or this particular-solution derivation. This finalizes
the bounded source/diagram challenge without extending its scope.

### Next-setup caution: avoid a symmetry-trivial displacement test

For the angularly uniform compact source with its time-reflected bra,
the cylinder semicircle used above is a potentially degenerate choice
for testing QES displacement. Rotational and time-reflection symmetry
suggest that F_J is radial and time even; on the corresponding diameter
X its spatial and temporal normal derivatives can then vanish. This
could protect the normal displacement and make a zero-displacement
comparison a weak test. This observation is a setup caution, not an
evaluation of the horizon integral or a proof about all HW charges.

For the next nontrivial displacement calculation, prefer the **same
compact source** and the smaller interval `|phi|<pi/4`, whose opening
angle is pi/2. In the earlier ball chart `w=i(z-1)/(z+1)` it maps to
`[-a,a]` with `a=tan(pi/8)`. This removes the diameter's specific
reflection protection; nonzero displacement still needs to be computed.
The global source state and norm do not depend on the chosen interval,
so this region change requires no source-norm or baseline modification.
An angularly nonuniform source is another possible test, but changes the
source and would require its own normalization checks.

Even if the normal displacement vanishes in the semicircle setup, do
not conclude that every Hollands-Wald boundary contribution vanishes.
The derivative conditions on V, the metric perturbation at X, and the
charge `chi_[xi,V]` must be evaluated with the fixed gauge and regulator.
No such vanishing, nor a nonzero smaller-interval result, is claimed here.
