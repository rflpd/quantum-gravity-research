# TT Inverse Versus Physical Covariance

October 4, 2026. Bounded internal AI challenge, not external peer review
or novelty certification. **Completed bounded review.** Only this new
document is written. Parent
numerical artifacts and frozen reviews were inspected read-only; no
parent calculation or test was executed. Standalone algebra used one
process with one BLAS/OpenMP thread, below the four-worker limit.

## Strongest Defensible Conclusion

The unchanged complete TT inverse U cannot equal, component by component
on the separated physical analytic domain, an unmodified covariance
built solely from homogeneous linearized Einstein modes with a valid
distributional sum. Its nonzero smooth projector source is an obstruction
to that LITERAL identification, not a defect of being a constrained
Euclidean inverse. The parent's full tensor residual supports this
statement; an independent analytic projector component below establishes
the obstruction under the frozen inverse equation.

Nonzero off-diagonal L U ALONE does not establish failure after projection
onto an allowed observable/source space. A spacetime TT projector can
have a nonlocal kernel while acting as the identity on its operator
domain. Gauge terms, constraints, equal-time terms and boundary charges
must be distinguished before transferring a component test to a physical
claim.

A stronger bounded diagnostic is available here. For the ordinary
linearized Einstein operator E on the local metric, the specified TT
sector satisfies, at separated points,

```text
E_X E_Y U = (1/8) H_X H_Y G3 != 0.                          (1)
```

Thus this particular defect is not removable by ordinary pure
diffeomorphism additions in either leg. But the archived inverse paper's
FULL Landau metric propagator is not U alone: it also has a trace term
`-(1/2)g_X g_Y G3` in three bulk dimensions. That term cancels (1).
This is a concrete distinction between a TT off-shell sector and a full
metric covariance, not a license to change our frozen kernel or model.
Nor does this cancellation establish the full Landau propagator's
physical-state cut, boundary realization or its identification with the
field in the modular-Witten paper.

The compact ordered bulk-only result D_0^LF=0 remains intact. A trace
term alone contracts to zero against either of its pointwise TT vertices
at finite cutoffs. It therefore cannot be invoked to manufacture a
nonzero value for that same functional. Whether the paper's physical
selected diagram is this functional remains unresolved.

## Inputs and What the Paper Claims

Read the current opening of [research state](RESEARCH_STATE.md), the
[zero decision](holographic_bulk_compact_zero_decision_20261004.md), the
[inverse argument](holographic_bulk_inverse_argument_20261004.md), and
the frozen [inverse review](holographic_bulk_inverse_projector_review_20261004.md),
[global review](holographic_bulk_global_review_20261004.md),
[causal review](holographic_bulk_causal_review_20261004.md), and
[scalar cancellation review](holographic_bulk_compact_scalar_review_20261004.md).
The following distinctions are based on the archived primary texts, not
on treating earlier review language as an operator-identification proof.

In [2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt):

* Equation (4.27) defines the Euclidean metric two-point function by its
  path-integral expectation. Equation (4.28) continues its two banks to
  the causal commutator. Equation (4.29) declares the TT gauge.
* Equation (4.30) is the selected placement with one Euclidean and one
  Lorentzian vertex. Its joining propagator is Wightman, not causal.
  Footnote 12 uses the name Wightman for the analytic Euclidean/complex
  correlator as well as its real-time boundary value.
* Equations (4.31)-(4.32) use a complete set of solutions of the
  homogeneous linearized Einstein equation, normalized by the Einstein
  symplectic form. Equation (4.33) inserts the corresponding single-graviton
  states to factor the same bulk propagator on the initial slice.

These are successively stronger identifications. Solving a Euclidean
constrained inverse problem is not by itself a proof of the specified
operator algebra, physical Hilbert space, symplectic completeness or
slice factorization. Conversely the paper's mode statement should not
be treated as an assertion about every covariant TT inverse one might
substitute. Its reference [52] is *Spinning AdS Propagators*; these
equations do not identify our trace-reconstructed kernel by formula.

The other primary input is
[hep-th/9902042v1](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt),
especially (5.1)-(5.13). It distinguishes the covariant TT sector from
the trace sector, fixes fastest scalar/vector inverses, and gives the
nonlocal TT projector as the source of the spin-two inverse. These
facts must not be replaced by an unrestricted tensor delta equation.

## Operator and Domain

Use radius one, Ric=-2g, and the same Euclidean or continued Lorentzian
covariant derivatives as the frozen work. On TT rank-two tensors,

```text
L=-Box-2,  E=L/2,
L_X U(X,Y)=P2(X,Y),  G_E,TT=32pi G U,
H_ab[F]=nabla_a nabla_b F-g_ab F.                            (2)
```

E on arbitrary metric perturbations below means the FULL linearization
of G_ab+Lambda g_ab, Lambda=-1, not the TT restriction L/2 applied to
non-TT tensors. That distinction matters for the trace calculation.

The inverse equation holds on a chosen constrained domain, with its
scalar/vector inverse boundary conditions and distributional extension.
Three spaces must remain distinct: off-shell spacetime-TT tensors;
solutions of the homogeneous Einstein equation with prescribed boundary
data; and the physical solution space modulo allowed gauge directions,
including whatever boundary charges survive that quotient. Pointwise
trace/divergence equations do not identify those spaces.

For example, if compact interior TT t belongs to the projector domain,
P2 t=t. Hence for disjoint compact tests a,t,

```text
<a,L U t>=<a,P2 t>=<a,t>=0.                                 (3)
```

No contradiction arises if P2(X,Y) is nonzero for X!=Y as a tensor
kernel. Its tails impose the differential constraint on unrestricted
tensor inputs. A test consisting of one coordinate component at a point
is not generally a conserved tensor observable.

The actual preparation H[F] is boundary-sourced, not compact in the
bulk and not in the ordinary tensor L2 domain. Its finite boundary
pairing is retained in the inverse review. Moreover a time window w
changes conservation by
`nabla_a(w T^ab)=(partial_a w)T^ab` even if T was conserved.
Thus (3) is not a reason to discard the actual cap or initial-slice
terms. Spacetime TT projection and canonical constraint reduction on a
time slice are also different operations; their contact prescriptions
and boundary domains have to be derived, not equated by their names.

## Independent Projector Target

Let d>0 be the Euclidean geodesic distance and n,n' its unit radial
directions. The scalar inverses in the three-dimensional construction are

```text
G0(d)=(coth d-1)/(4pi),
G3(d)=exp(-2d)/(4pi sinh d),
D_ab=nabla_a nabla_b-(1/3)g_ab Box.
```

Away from the diagonal, the projector in primary equation (5.6) is the
sum of a symmetrized gradient in each leg built from the vector inverse
Q, and `(1/2)D_X D_Y(G3-G0)`. The identity/trace-delta terms are local.
For n=3 the vector scalar coefficient is gamma=G0. Contracting along
the same geodesic gives directly

```text
S(d):=n^a n^b n'^c n'^d P2_ab,cd
 =2 G0'' +(1/2)[(partial_d^2-1)^2 G3-partial_d^4 G0]
 =[2cosh^2 d-3cosh d+1]/[pi sinh^5 d]
 =(4v-3)/[16pi v^(5/2)(v-1)^(3/2)],
v=cosh^2(d/2)>1.                                           (4)
```

Both vector and scalar contributions are included. The factors in the
numerator are `(2cosh d-1)(cosh d-1)`, so S(d)>0 for every d>0.
This is not the scalar Laplacian of a tensor component; it is an
independent contraction of the full projector equation.

For aligned Poincare points X=(Z,0,0), Y=(z,0,0), Z>z,
`d=log(Z/z)` and the coordinate component is S(d)/(Z^2 z^2).
At the parent's first test point Z=1,z=3/5 this predicts

```text
(L_X U)_ZZ,zz=178125/(16384pi)
             =3.460629179473127036600637... .                (5)
```

The saved full-tensor report gives 3.460629179473127 for that component.
The target was obtained from (4), not from differentiating the parent's
kernel or fitting its output. Standalone exact rational algebra with
exp(d) as variable verified (4)-(5).
The subsequently supplied
[parent analytic argument](holographic_bulk_covariance_argument_20261004.md)
has the same factorization, x=16/15 and coordinate conversion; those
steps are correct. Its numerical report remains a separated Euclidean
test, independently of the analytic continuation examined next.

There is also a local source identity independent of the Green kernel.
On constant curvature -1 in three dimensions,

```text
Box(nabla_a nabla_b F)
 =nabla_a nabla_b Box F-6 nabla_a nabla_b F+2g_ab Box F.
```

Therefore `(Box-3)F=0` implies trace H=div H=0 and

```text
Box H[F]=-3H[F],  L H[F]=H[F],  E H[F]=H[F]/2.               (6)
```

For F=z^3 this is H=diag(8z,-4z,-4z). Being a descendant of a
homogeneous SCALAR solution is not being a homogeneous Einstein mode.
For nonzero H, (6) also precludes identifying H itself with an ordinary
pure diffeomorphism of the background metric.

## What the Numerical Report Establishes

Read-only inspection covered the
[protocol](holographic_bulk_covariance_protocol_20261004.md),
[implementation](../scripts/holographic_bulk_covariance.py),
[seven tests](../tests/test_holographic_bulk_covariance.py), and
[saved v1 report](../data/derived/holographic-bulk-covariance-v1/report.json).
The report contains all six gates passing and 18 cases: six source legs
at three observation points with source depth .6, checked at 55/80 digits.
Its nonzero residual ratios range from about 1.438 to 11.146. The maximum
precision comparison is about 2.99e-55; operator-form, trace and divergence
comparisons are about 1e-80. These are saved numerical comparisons, not
interval-certified error bounds or a new execution by this reviewer.

The connection implementation includes the connection acting on the
derivative index in the second covariant derivative, as well as both
tensor indices. The reduced Poincare formula is checked on a generic
non-TT tensor, not only fields already constrained by the desired result.
The metric, homogeneous TT and two H-field controls distinguish zero,
Box=-2 and Box=-3. Together with (5), no missing scalar-versus-tensor
Laplacian term is apparent in this bounded inspection.

The report's claim ceiling is appropriate: separated Euclidean residual,
not a physical quotient, commutator, completed cut or selected diagram.
All saved provenance hashes were checked without replaying its numerical
functions. The analytic nonzero statement uses the frozen inverse
equation and (4), not numerical precision as a substitute for proof.

## Literal Mode-Sum No-Go and Continuation

Suppose W were the unmodified covariance of homogeneous TT modes in
(4.31)-(4.33), with a sum/integral defining a distribution and the stated
Einstein symplectic normalization. Local differential operators are
continuous on distributions, so `L_X W=L_Y W=0`. Changing occupations,
adding homogeneous boundary gravitons or adding more homogeneous modes
does not change that identity. The modes' values alone on Sigma_0 would
not suffice: the homogeneous evolution and normal derivative data are
part of the asserted covariance and cut.

To compare Euclidean functions, state the analytic assumption explicitly:
the vacuum/thermal Wightman distribution is the boundary value of the
same connected physical holomorphic domain as the proposed continuation
of U, in a class with unique distributional boundary values. The field
equation then holds holomorphically; equivalently one may continue its
zero analytic germ. A holomorphic differential operator cannot give
zero for that W while giving the nonzero analytic germ (4) for U if
they are the same componentwise function. The identity theorem forbids
that literal equality. Arbitrary formal mode sums without this convergence
or analytic identification are not a counterexample; they do not supply
the claimed Wightman reconstruction.

Time ordering must be separated from this statement. Euclidean/time-
ordered kernels can have contacts where times coincide; canonical
constraint brackets may even have spatially nonlocal equal-time support.
A smooth nonzero residual on a separated OPEN region of unequal times
is not such a contact. The invariant analytic expression (4) supplies
that open-region witness, even though one convenient numerical pair was
chosen on an aligned radial axis. Coincident or equal-time contacts
alone cannot cancel it.

Nonzero Euclidean residuals do not, in general, determine a discontinuity:
a single-valued analytic extra term can have zero jump. For this kernel
a separate analytic check is available, already recorded in the causal
review. Before the first global caustic, continue d=epsilon+i theta,
0<theta<pi, and use the conjugate bank. With
N(theta)=2cos^2 theta-3cos theta+1, (4) gives

```text
S^>=-i N(theta)/(pi sin^5 theta),
S^<=+i N(theta)/(pi sin^5 theta),
i(S^>-S^<)=2 N(theta)/(pi sin^5 theta),
i Disc S at theta=pi/2 =2/pi.                               (7)
```

This is not merely a branch choice for a geodesic frame. Write
Z=cosh d. The product of four raised geodesic normals is the product
of four raised derivatives of Z divided by (Z^2-1)^2, a single-valued
factor away from the null/caustic endpoints. More explicitly, on the
global-center temporal geodesic with t_X-t_Y=theta, the chosen bank has
n_X^t=-i, n_Y^t=+i; their squared product is one. Both signs reverse
on the other bank and the product is still one. Thus (7) is the actual
continued temporal tensor component, with its index Wick conversion,
not a spurious discontinuity of an unpaired square root.

In terms of v=(1+cos theta)/2, the first timelike interval is 0<v<1;
the interior zero is v=3/4, not the entire interval. Reversing the
ordering reverses the overall causal sign, not generic nonvanishing.
This qualifies the proposed local timelike witness on the stated
physical first branch. It says nothing about additional caustic sheets.
It is a separate analytic result, not a Lorentzian computation performed
by the new Euclidean numerical report or a physical quotient test.

## Gauge Quotients and a Stronger Diagnostic

A simple counterexample to an OVERSTRONG inference from L U is the flat
Euclidean transverse-vector inverse

```text
D_mu nu(k)=(delta_mu nu-k_mu k_nu/k^2)/k^2.
```

Its Laplacian source contains a nonlocal gradient term at separated
points. Compact conserved currents annihilate that term by integration
by parts. Thus an off-diagonal projector residual by itself is not a
proof of disagreement on physical probes. Likewise compact TT probes
annihilate the nonlocal scalar/vector pieces in (3). Conservation without
tracelessness does not suffice to annihilate every scalar projector term.

For the present metric problem one can say more without asserting an
unspecified quotient. The full Einstein operator is gauge invariant on
the Einstein background:

```text
E[2nabla_(a xi_b)]=0,
E[g f]=(1/2)[g Box f-nabla nabla f-2g f].                   (8)
```

For `(Box-3)f=0`, the latter equals `-H[f]/2`. In the separated projector
P2, its vector term is a symmetrized gradient in Y and is killed by E_Y.
The G0 scalar term is also killed, since Box_Y G0=0 there and
D_Y G0=nabla_Y nabla_Y G0 is pure gauge. The G3 scalar term is different:
D_Y G3=H_Y G3 and (6) applies. Consequently

```text
E_Y P2=(1/4)H_X H_Y G3,
E_X E_Y U=(1/2)E_Y P2=(1/8)H_X H_Y G3.                     (9)
```

Local delta terms and their derivatives are excluded only because the
points are separated. No claim is made about their full distributional
extension from (9). A useful exact nonzero component, for Z>z on the
aligned axis, is

```text
(E_X E_Y U)_ZZ,zz
 =4Zz(Z^4+4Z^2z^2+z^4)/[pi (Z^2-z^2)^5] >0.               (10)
```

To derive it, restrict G3 to the axis,
`G3=z^3/[2pi Z(Z^2-z^2)]`, and apply
`H_ZZ=partial_Z^2+Z^-1 partial_Z-Z^-2` and its z counterpart,
then divide by eight. These radial derivatives can be taken along the
axis; no transverse differentiation was silently dropped. Independent
symbolic differentiation verified (10).

If U-W were a sum of ordinary pure-gauge terms in either leg, (9)
would vanish for homogeneous metric W. Therefore U is not even that
kind of gauge-equivalent representative of a homogeneous covariance on
unrestricted local conserved metric probes. Smearing E[h] with a compact
test is gauge invariant by the linearized Bianchi identity. Such probes
need not be traceless, however; the TT-only test class in (3) is smaller.
One must not declare a physical quotient to be that smaller class
without deriving the field and observable map. This is precisely why
the stronger test does not settle the paper's physical identification.

## The Trace Sector Is a Concrete Control

Primary equations (5.8)-(5.13) of hep-th/9902042 distinguish Landau gauge
`div h=(1/3)d tr h` from imposing div h=tr h=0 on every off-shell
metric fluctuation. They give the full normalized Landau inverse as

```text
G_Landau=U+g_X g_Y T,
(Box-3)T=delta/2,  T=-G3/2.                                (11)
```

Using the FULL E in (8), rather than incorrectly applying L/2 to the
trace term, yields at separated points

```text
E_X E_Y[-(1/2)g_X g_Y G3]=-(1/8)H_X H_Y G3,
E_X E_Y G_Landau=0.                                        (12)
```

This exact cancellation explains how a full metric inverse can pass
the two-leg Einstein diagnostic while its TT sector alone fails it.
It does not prove `E_X G_Landau=0` as an unrestricted tensor: gauge
terms in the other leg can remain. It also does not prove positivity,
the correct spectral measure, the canonical commutator, or physical
completeness. The trace sector is a constrained/off-shell part of this
decomposition, not evidence for a new physical scalar graviton.

In particular, deleting a trace sector in an off-shell decomposition
is not automatically an ordinary gauge transformation of a complete
metric covariance. TT gauge for homogeneous physical solutions and
covariant York TT projection of arbitrary histories have different
content. Formula (12) is a diagnostic of that difference, not a proposal
to change the frozen TT kernel. The paper's precise h operator and the
renormalized source/boundary scheme must decide the appropriate map.

At any finite separated regulator, both actual descendant vertices
H[F] and H[q_A] are tracefree. A direct addition of the term in (11)
therefore makes ZERO change to their bulk double contraction. It does
not undo the finalized ordered cancellation. Any asserted physical
change must instead identify its operator, contour, boundary or contact
contribution explicitly; neither a trace-sector name nor a gauge label
supplies a missing nonzero answer.

## Cut, Boundary and Minimal Next Discriminant

The immediate raw-kernel question is settled under the frozen inputs:
do not put U unchanged into the bare homogeneous-mode equality (4.33).
The next discriminant should be an operator-domain test, not a precision
increase on (5). A minimal, concrete choice is the separated two-leg
Einstein test (9)-(12) for the candidate field actually intended in
(4.27). Specify whether it is the full metric, its covariant off-shell
TT projection, or a canonically reduced physical field, and whether its
observable domain includes the compact conserved probes generated by E.
The TT-only prediction is (10); the archived full-Landau completion
predicts cancellation (12). This test isolates the scalar constraint
sector without a six-dimensional or modular integration. Passing it is
necessary on that metric observable domain, not sufficient for the cut.

If the intended comparison is only AFTER coupling the actual vertices,
the minimal next statement must instead exhibit the finite-regulator
Ward/Green defect with the same source and boundary prescription. The
existing global identity already identifies what must be tracked:

```text
A(y)=integral_cap U(y,x):H[F](x),  Q=L A,
div W(A,V)=A:L V-V:Q,
integral_D A:H[c]
 =integral_boundary(D) [W(A,H[c])+Q^{ab}partial_b c] dSigma_a.
                                                               (13)
```

Here L H[c]=H[c] and the current improvement/orientation is the one
defined in the frozen global review. The Q term is not optional merely
because the bulk tensors are TT. For a source window, cap endface or
subregion boundary it can become a genuine constraint or surface flux.
The exact ordered compact cancellation is already a null result for
one such contraction; repeating that null test cannot establish the
uncontracted mode identity or identify the physical completion.

Boundary gravitons and large diffeomorphisms in AdS3 must be retained
when their charges are nonzero. Their absence cannot be inferred from
the lack of local bulk graviton polarizations, nor can their presence
cancel a nonzero LOCAL Einstein residual by adding only homogeneous
modes. The relevant symplectic quotient requires its boundary conditions
and edge terms. A nonlocal dressing or constraint-solved field can have
a different covariance, but it must be derived along with its vertices
and boundary observables; it is not the unchanged componentwise U.

The six-dimensional common-limit issue and the infinite modular/state
map gates are separate. Nothing in the Euclidean residual decides the
eta/spatial limit order, all vertex placements, matter contributions,
the physical surface term, or the full entropy result. No subsequent
task is started by this review.

## Provenance and Completion

The inspected covariance report has SHA-256
`82448563939ed1363b4b48aa325416f0f78f7f2fd1b5cf40a3b189f6eefc0e61`.
Every file in its saved provenance map matched its recorded hash.
The archived primary text hashes are
`31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7`
for 2512.11754v2 and
`4692cfce252e0cfe204851f2d507a6cc38ac22c1280d1fcc3ae43420412d65de`
for hep-th/9902042v1. No external retrieval, paid service, new agent,
parent report replay or numerical test execution was used.

Verified here: the projector target (4)-(5), descendant identity (6),
the logical analytic no-go under its stated reconstruction assumptions,
the first-branch causal projector witness (7) with its tensor factors,
and the separated two-leg/trace-sector identities (8)-(12). Inputs
retained: the frozen complete inverse equation, its domain and physical
sheet, and the declared bulk-only source convention. Unresolved: the
paper's precise physical field/domain identification, its completed
source-contracted cut and boundary terms, and all original common-limit
and modular completion gates. This is the end of the bounded audit.
