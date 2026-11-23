# Independent Einstein Current and Descendant Ward Review

October 4, 2026. Bounded independent algebraic review. Sole write is this
document; no parent sources, protocols, scripts or tests were changed.
No numerical slab integral or continuation test was rerun here. The
parent-reported results are recorded below with their provenance; they
do not establish the selected diagram.

## Assessment

The proposed relation

```text
J^a(A,B) = A^bc nabla^a B_bc - B^bc nabla^a A_bc,
16piG omega_P^a(A,B) = nabla_d S^{da}(A,B) - J^a(A,B)/2,
S^{da} = A^{df} B^a_f - B^{df} A^a_f
```

is correct for TT tensors in the explicitly defined P-current convention
below. It has the opposite sign to Hollands-Wald 2012's ordered current.
Its exact-divergence term must be retained for an individual subregion
slice, even though it cancels over the whole closed slab boundary.

The special source contraction really is a boundary integral when the
contracted kernel is TT in the integration argument, with a common
regulator and all boundaries retained. This assertion does not require
the contracted kernel to obey the homogeneous Einstein equation.

There is a stronger simplification for TWO scalar descendants: their
Codazzi identity gives `nabla_d S^{da}=J^a`, hence
`omega_P^a=+J^a/(32piG)=nabla_d S^{da}/(32piG)`. Their Einstein current
is itself an exact divergence. Below this is turned into an explicit
local charge formula. Neither descendant is a vacuum Einstein mode in
general, so this does not validate the paper's uncontracted mode cut.

## Evidence and Conventions

Read the current [causal argument](holographic_bulk_causal_argument_20261004.md),
[causal review](holographic_bulk_causal_review_20261004.md),
[metric argument](holographic_bulk_metric_argument_20261004.md),
[metric boundary review](holographic_bulk_metric_boundary_review_20261004.md),
and relevant normalization/boundary formulas in the
[inverse argument](holographic_bulk_inverse_argument_20261004.md).
The main primary source is the local
[2512.11754v2 text](../data/derived/holographic-model-audit-v1/2512.11754v2.txt),
especially (3.12)-(3.13), footnote 8, (4.31)-(4.38), (4.68)-(4.73),
and Appendices D and E. New identities below are this review's derivations.

Use physical covariant metric perturbations `A_ab=delta_A g_ab`, radius
one, signature `(-,+,+)`, `R_ab=-2g_ab`, and

```text
E_ab = G_ab - g_ab,
L = -Box - 2,
E^(1)(A) = L A/2                         (A TT),
L_EH = (R+2) epsilon/(16piG),
theta(g;A) = epsilon_a theta^a(g;A),
16piG theta^a(g;A) = nabla_b A^{ab} - nabla^a tr(A).
```

Products are complex bilinear, not sesquilinear. External kernel indices
are spectators. Analytic continuations include tensor Wick factors.
Stokes orientations are fixed by one spacetime volume form; on a
non-null face `dSigma_a = epsilon_n n_a dS` with outward unit normal
and `epsilon_n=n.n`. In particular, a timelike unit normal requires its
signature factor. Coordinate directed measures avoid that ambiguity.

## Sign and Normalization Audit

Define the convention used in the proposed formula by

```text
omega_P(A,B) = delta_B theta(g;A) - delta_A theta(g;B),
16piG omega_P^a = P^{abcdef}(A_bc nabla_d B_ef - B_bc nabla_d A_ef),

P^{abcdef} = g^ae g^bf g^cd - (1/2)g^ad g^be g^cf
            - (1/2)g^ab g^cd g^ef - (1/2)g^ae g^bc g^fd
            + (1/2)g^ad g^bc g^ef.
```

The variation here acts on the complete potential form and on the
metric used for raising indices. The variations commute and hold the
other covariant perturbation fixed. One must vary before imposing TT:
although `theta(g;A)=theta(g;B)=0` at this background, their variations
do not vanish. Direct connection variation, with TT imposed afterwards,
gives

```text
16piG delta_A theta^a(g;B)
  = -A^{bc} nabla_b B^a_c
    + (1/2) B^{bc} nabla^a A_bc + A^{bc} nabla^a B_bc.
```

The volume-form variation contributes zero here because both traces
vanish. Antisymmetrizing in the declared order yields

```text
16piG omega_P^a
  = A^{df} nabla_d B^a_f - B^{df} nabla_d A^a_f - J^a/2.
```

Transversality converts the first two terms into `nabla_d S^{da}`.
Symmetry of A and B implies `S^{da}=-S^{ad}`. These steps require TT,
but not the linearized Einstein equations.

The local paper's (3.12) prints `1/(8piG)` multiplying a configuration
space wedge. Footnote 8 explicitly assigns a factor `1/2` to that wedge.
Evaluating its displayed P expression on `(A,B)` therefore gives the
`1/(16piG)` bilinear above, not twice this value. Conversely,
[Hollands-Wald 2012, (19), (21)-(23)](https://arxiv.org/pdf/1201.0463)
defines `omega_HW=delta_A theta(B)-delta_B theta(A)` and writes
`P(B nabla A-A nabla B)/(16piG)` after restoring G. Thus

```text
omega_HW(A,B) = -omega_P(A,B).
```

[Iyer-Wald 1994, (44)](https://arxiv.org/pdf/gr-qc/9403028)
prints the reversed-variation definition used for `omega_P`. Naming a
current "Iyer-Wald" or "canonical" alone is consequently insufficient
to fix an ordering sign. The operative definition for this review is
the explicit P formula, including its argument order. Do not combine
the paper's compact `delta theta` notation with another source's wedge
or charge convention without translating those definitions.

The raw Green identity and corresponding Einstein-current divergence
are then

```text
nabla_a J^a = B.(L A) - A.(L B),
nabla_a omega_P^a = [A.(L B) - B.(L A)]/(32piG)
                 = [A.E^(1)(B) - B.E^(1)(A)]/(16piG).
```

Here `nabla_a nabla_d S^{da}=0`: the curvature commutator contracts the
antisymmetric S with the symmetric Ricci tensor. This also independently
checks the relative sign and the factor of two between L and E.
For example, `L A=32piG P_W`, `L B=32piG C_P` gives
`div omega_P=A.C_P-B.P_W`, the negative of the normalized raw-current
volume defect. Reversing the current convention reverses this equation.

In three dimensions define the one-form

```text
beta(A,B)_c = -epsilon_ab c S^{ab}(A,B)/(32piG).
```

Then `d beta = epsilon_a nabla_d S^{da}/(16piG)` and

```text
Omega_P,Sigma(A,B)
  = - integral_Sigma epsilon_a J^a/(32piG)
    + integral_boundary(Sigma) beta(A,B).
```

The second term lives on the ends of a slice. It can include the
asymptotic boundary and the entangling surface. It is not legitimate to
drop it because the sum over all faces of a closed slab vanishes.
The comparison is with the bulk EH potential above. A change
`theta -> theta + dY` changes this corner expression. Adding a smooth
`d ell` to the Lagrangian changes theta by `delta ell`, whose commuting
antisymmetrized variation is zero; boundary counterterm symplectic
potentials and corner choices still require their own accounting.

## The Source Contraction

For any scalar f and any symmetric U, product differentiation gives

```text
U^{ab} H[f]_ab
  = nabla_a(U^{ab} nabla_b f)
    - (nabla_a U^{ab}) nabla_b f - tr(U) f,
H[f]_ab = nabla_a nabla_b f - g_ab f.
```

Thus for U TT in the integrated argument and
`K_ab=3 H[f]_ab/(16pi)`,

```text
integral_D dV U^{ab} K_ab
  = (3/(16pi)) integral_boundary(D) dSigma_a U^{ab} nabla_b f.
```

This is exact at finite smooth complex regulator; it also holds for
well-defined distributional pairings. The scalar equation is unnecessary
for this integration by parts, but is necessary for K itself to be TT.
If U is the complete G2, the canonical covariance and half-vertex give

```text
(1/2) integral_D (32piG G2).K
  = 3G integral_boundary(D) dSigma_a G2^{ab} nabla_b f.
```

This verifies the coefficient independently of any numerical integral.
An oriented causal fold has its additional Dyson/discontinuity signs;
the displayed normalization is not a replacement for that sign ledger.
Explicitly, if `C2=i Disc G2` and `c_f=i Disc f` have the parent's
fixed argument ordering, the formal canonical Dyson expression is

```text
-(1/2) integral_D (32piG C2).(3 H[c_f]/(16pi))
  = -3G integral_boundary(D) dSigma_a C2^{ab} nabla_b c_f.
```

This audits the proposed `-3G` coefficient. Neither the Ward identity nor
that coefficient establishes equality of this finite-fold expression
with `3G H[c_f]` at the external point.

For the finite rectangular Rindler domain, `sqrt(-g)=rho`. Setting
`F^a=U^{ab} nabla_b f`, the six-face identity is concretely

```text
integral_D rho U.H[f] dt drho dY
  = integral drho dY [rho F^t]_(t0)^(t1)
    + integral dt dY [rho F^rho]_(rho0)^(rho1)
    + integral dt drho [rho F^Y]_(Y0)^(Y1).
```

There is no additional minus sign on the upper time face in this
coordinate formula. Its signs already encode Lorentzian Stokes
orientation. A window multiplying U introduces `U^{ab} nabla_a window`
in its divergence; the resulting join terms are precisely the faces,
not a reason to set the contracted volume integral to zero.

Useful related check: if `B=H[f]`, `(Box-3)f=0`, and U and `L U` are
TT, the raw Green identity can itself be written

```text
div J(U,H[f]) = div {[(L U)^{ab}-U^{ab}] nabla_b f}.
```

For `L U=32piG P_W`, this is a local improvement by
`(32piG P_W-U) grad f`. It does not assert that a causal projector
contraction vanishes. It identifies exactly where its boundary flux
must be retained. Coincidence contacts or non-TT regulator residuals
must be included via the general formula above, or via excision faces.

## Descendants Are TT and Codazzi, but Not Vacuum Modes

For constant-curvature AdS3 the scalar Hessian obeys

```text
Box(nabla_a nabla_b f)
  = nabla_a nabla_b Box f - 6 nabla_a nabla_b f + 2 g_ab Box f,
nabla_a(nabla_b nabla_c f) - nabla_b(nabla_a nabla_c f)
  = g_bc nabla_a f - g_ac nabla_b f.
```

It follows, even before imposing the scalar equation, that

```text
tr H[f] = (Box-3)f,
nabla^a H[f]_ab = nabla_b (Box-3)f,
nabla_a H[f]_bc = nabla_b H[f]_ac.       (Codazzi)
```

On `(Box-3)f=0`, therefore,

```text
H[f] is TT,   Box H[f] = -3 H[f],
L H[f] = H[f],   E^(1)(H[f]) = H[f]/2.
```

A solution of the homogeneous SCALAR equation generally produces an
INHOMOGENEOUS Einstein perturbation. Writing
`H[f]=Lie_(grad f/2) g - f g` isolates a pure diffeomorphism and a
conformal piece, not a pure diffeomorphism alone. Indeed
`E^(1)(f g)=-H[f]/2`. This is consistent with
`h_Q=3G H[f]` and `E^(1)(h_Q)=8piG K`.

For two scalars f,q satisfying the scalar equation, set `A=H[f]`,
`B=H[q]`. Their first covariant derivatives are fully symmetric.
Consequently

```text
A^{df} nabla_d B^a_f = A^{df} nabla^a B_df,
B^{df} nabla_d A^a_f = B^{df} nabla^a A_df,
nabla_d S^{da}(A,B) = J^a(A,B),
omega_P^a(A,B) = J^a(A,B)/(32piG)
              = nabla_d S^{da}(A,B)/(32piG).
```

Define `beta_desc=beta/2`; then `omega_P=d beta_desc` as spacetime
forms. Conservation also follows from their common eigenvalue
`L A=A`, `L B=B`. This is a special bilinear conservation law, not a
statement that either argument belongs to the vacuum Einstein solution
space. With a general continued G2 leg, only the general TT formula
applies; G2 has not been shown to be a scalar descendant.

## Conformal Gauge and an Explicit Charge

Use a constant coefficient alpha and a background Killing field xi:

```text
h = alpha H[f],   q = Lie_xi f,
V = -(alpha/2) grad f,
h + Lie_V g = -alpha f g,
zeta = [xi,V] = -(alpha/2) grad q.
```

The metric argument's physical source has `alpha=-3G/sqrt(2)` and
`f=FJ`. Since a Killing derivative commutes with H and Box, q also
satisfies `(Box-3)q=0`. This V supplies the stated local HW jet where
xi vanishes, subject to the separate displacement/endpoint conditions.

For a concrete surface integrand fix the usual EH Noether charge and
potential, with zeta held fixed during variation:

```text
(Q_zeta)_c = -epsilon_ab c nabla^a zeta^b/(16piG),
chi_zeta(h) = delta_h Q_zeta - i_zeta theta(h).
```

If one treats zeta as field dependent instead, subtract
`Q_(delta_h zeta)` to obtain this fixed-vector variation. For TT h,
`theta(h)=0`, and variation of the connection and raised metric gives

```text
(chi_zeta(h))_c
  = epsilon_ab c [h^{ad} nabla_d zeta^b
                 - zeta^e nabla^a h^b_e]/(16piG).
```

The second term vanishes for Codazzi h by antisymmetry in a,b. Inserting
the descendant and gradient vector then gives the algebraic expression

```text
(chi_[xi,V](h))_c
  = -alpha^2 epsilon_ab c H[f]^{ad} H[q]_d^b/(32piG)
  = -alpha^2 epsilon_ab c S^{ab}(H[f],H[q])/(64piG).
```

The `q*g` part of the Hessian drops out against epsilon. In particular,
for this pure descendant pair and these explicit conventions,

```text
omega_P(h,Lie_xi h) = d chi_[xi,V](h).
```

For `omega_HW` the right side has a minus sign. These identities provide
a direct local surface integrand using only the scalar Hessians. They
do not prescribe the sign assigned to X as an inner boundary: always
integrate with the induced orientation on `boundary(Sigma)`. In
particular, no cancellation with a separately oriented printed HW term
is asserted here. Any boundary contribution at infinity remains until
its falloff is checked.

This formula is for the full smooth gradient V displayed above. A cutoff
equal to one near X leaves the charge at X unchanged, but produces
additional terms where the cutoff varies. Additional homogeneous metric
responses introduce cross terms not covered by this descendant formula.
The formula is a local bare EH charge, prior to source counterterms or
corner improvements.

The conformal representative offers a different computational shortcut.
Direct contraction of P gives in three dimensions

```text
omega_P^a(f g,q g) = (f nabla^a q - q nabla^a f)/(16piG),
omega_P^a(A,f g) = -A^{ab} nabla_b f/(32piG)     (A TT).
```

Thus the conformal current is generally nonzero, although it is just a
scalar current. It must be computed with the full Einstein P expression:
`f*g` is not TT, so the TT raw-current reduction does not apply to it.
The equality of gauge-related physical charges additionally requires the
constraint/matter term and boundary terms. The local paper's (4.68)
retains a stress-volume contribution, and its discussion after (4.73)
leaves cancellation by other matter diagrams unevaluated. Local
conformal gauge does not settle that issue.

### Explicit Pullback at the Bifurcation Curve

This specializes the charge just derived to the exact chart requested
by the parent. Write `h=k H[F]`, `V=-(k/2)grad F`, and

```text
xi = 2pi(p partial_p - m partial_m),
X: p=m=0,
g_pm=g_mp=1/2,   g_YY=1,
g^pm=g^mp=2,    g^YY=1.
```

Fix the spacetime orientation `epsilon_pmY=+1/2` on X. This agrees
with `epsilon_t,rho,Y=+rho` in the exterior chart
`p=sqrt(rho^2-1) exp(t)`, `m=sqrt(rho^2-1) exp(-t)`, whose Jacobian
`partial(p,m)/partial(t,rho)=2rho` is positive. The full regular metric
in the metric argument has all first coordinate derivatives zero at X,
so its Christoffel symbols vanish there.

Let `A_ab=H[F]_ab` and `B_ab=H[q]_ab`, `q=Lie_xi F`. At X, `q=0`,
and the Killing derivative gives

```text
B_pp = 4pi A_pp,      B_mm = -4pi A_mm,
B_pY = 2pi A_pY,      B_mY = -2pi A_mY,
B_pm = B_YY = 0.
```

Contracting the explicit charge, with every raised index included,

```text
epsilon_abY A^{ad} B_d^b
  = 32pi A_pp A_mm + 8pi A_pY A_mY,

i_X^* chi_[xi,V](h)
  = -(k^2/G) [A_pp A_mm + (1/4) A_pY A_mY] dY
  = -(k^2/G) [F_pp F_mm + (1/4) F_pY F_mY]_X dY.
```

The last equality uses `g_pp=g_mm=g_pY=g_mY=0` and `Gamma=0` at X.
The subscripts on F mean coordinate partial derivatives in this regular
chart, not radial derivatives at fixed Rindler time. In terms of the
physical metric components the same result is

```text
i_X^* chi_[xi,V](h)
  = -(1/G) [h_pp h_mm + (1/4) h_pY h_mY]_X dY.
```

For the actual unit-composite source normalization `k=-3G/sqrt(2)`,

```text
i_X^* chi_[xi,V](h)
  = -(9G/2) [F_pp F_mm + (1/4) F_pY F_mY]_X dY.
```

These are bilinear products, not absolute squares. For a real,
time-reflection-symmetric F, reflection exchanges p and m and the
bracket becomes `(F_pp)^2+(F_pY)^2/4` on X. This latter simplification
must not be applied to individual complex regulated Wightman legs.

On `Sigma: t=0`, choose the slice orientation `d rho wedge dY`.
The inner boundary has orientation `-dY`, while the formula above is
the pullback written with increasing Y. Thus the inner-boundary
contribution to Stokes' theorem is minus the increasing-Y integral of
the displayed coefficient. If the outer contribution vanishes,
`Omega_P(h,Lie_xi h)=-integral_(X,+dY) chi`; for the opposite
`omega_HW` convention this sign reverses. This fixes the finite local
charge and its orientation without assigning it a selected-diagram
interpretation. It also shows why an unsigned comparison with a printed
HW surface term would be inadequate.

The parent can now evaluate the charge directly from the existing
source F and these four derivatives. No horizon integral is required
to evaluate this local input. The full gradient V or any vector with
the same first jet at X gives this charge there; its continuation away
from X and the associated matter contribution remain separate data.

## Canonical, SK, and Horizon Data Still Needed

1. **Canonical domain and operator identification.** Derive the phase
   space, equal-time bracket and canonical source vertex from the same
   gauge-fixed or reduced action as the continued inverse. State how
   lapse/shift constraints, any auxiliary sector, boundary modes and
   the spacetime-nonlocal TT projection enter the canonical operator.
   An algebraic identity for the EH current does not show that this
   current alone inverts the covariant Landau TT kernel.
2. **Contour joins.** Specify induced fields and oriented momenta on
   every SK segment, including caps and the return fold. Derive their
   matching by varying `i S_L+ - i S_L- - S_E` with its boundary and
   corner actions. The general principle is field continuity plus
   stationarity of the combined action; the scalar illustration in
   [Skenderis-van Rees 0805.0150v2](https://arxiv.org/pdf/0805.0150v2)
   does not supply the present constrained tensor brackets. Window
   derivatives, contour i factors and time-index Wick factors all matter.
3. **Regulated products and limits.** Keep both complex boundary values,
   their branch choices and every slab face before taking their
   difference. Justify products and exchanges of source integration,
   null limits and cutoff removal. The gapped Euclidean source is not
   a compact bulk TT test tensor; the established finite Euclidean
   boundary pairing must survive this accounting.
4. **Surface and asymptotic prescription.** Fix the EH-potential
   improvement, renormalized boundary variation, allowed source falloff,
   any finite counterterms and the outward/inner-boundary orientation.
   Establish the actual full metric's HW vector and its charge, including
   possible non-descendant completions and residual boundary symmetries.
5. **Horizon and matter completion.** A finite inner face `rho0>1` is
   not yet a null horizon charge. Establish the regular null-coordinate
   limit, endpoint behavior and displacement data. Carry the stress
   contribution and the matter-state transformation with the same V.
   No vanishing of the full matter term follows from the descendant
   current's exactness or the local HW jet.

These are derived compatibility requirements, not invitations to fit an
independent state or add a homogeneous mode to erase the known projector
residual. The uncontracted homogeneous-Einstein-only representation
remains obstructed, while a completed source contraction remains open.

## Verification and Concrete Next Action

The derivations used product differentiation, connection variation and
constant-curvature commutators. An independent in-memory exact SymPy
calculation with Lorentzian metric `diag(-1,1,1)`, generic traceless
symmetric A,B and fully symmetric trace-free derivative jets verified
`div S=J` and `P(A nabla B-B nabla A)=J/2`. A separate symbolic
contraction verified `P^{abcdef}g_bc g_ef=g^{ad}` in three dimensions.
These algebraic checks passed. They are not numerical integrations,
tests of the parent's continuation, or a validation of singular products.
A further exact symbolic check in the null-coordinate metric with
`g_pm=1/2` verified the explicit `chi_Y` coefficient from the fixed-vector
Q variation and independently from the descendant improvement tensor.

During this review the parent reported the actual finite-slab contraction
of the complete C2 with `H[c_f]`. The external point is `(0,2.4,-.35)`,
the source is `(.8,.2)`, and the slab is
`t in [0,.8], rho in [1.2,1.9], Y in [-.6,.5]`. These are reported
values of the geometric Ward pairing before the `-3G` fold coefficient:

| Regulator pair | Bulk integral | Six-face flux | Reported relative error | Error omitting time faces |
| --- | ---: | ---: | ---: | ---: |
| (.4,.3) | -.3816278655654647 | -.3816278655654646 | Agreement at displayed precision | 39.33% |
| (.2,.15) | .5222144379773075 | .522214466065947 | 5.38e-8 | 88.01% |

The parent reports decreasing errors at orders 12,20,32; full continued
tensor agreement with an independently differentiated invariant/mpmath
calculation at about `1e-15`; finite-difference transversality residual
below `4.72e-9`; and trace residual below `1.2e-15`. An initial x=5
Euclidean coefficient comparison failed its frozen `1e-9` threshold
with error `1.782e-8`. The parent subsequently reports that an exact
Pfaff transformation reduced it to `2.318e-13`, retaining the original
branch and target. This records both the failure and the reported repair;
the implementation and runs were not independently reproduced here.

In a subsequent update the parent reports all 16 focused Ward tests
passing, with the repaired precision evaluation and original branch
preserved. The parent is adding a separately frozen comparison of the
full P contraction against the improved TT current for two continued
Euclidean descendants at two points with 50-digit arithmetic, and a
conformal-field comparison. Those additional comparisons are prospective
at this update; no result for them has yet been reported.

The precise normalization targets for that comparison are

```text
W^a(A,B) := P^{abcdef}(A_bc nabla_d B_ef - B_bc nabla_d A_ef),
omega_P^a = W^a/(16piG),
W_TT^a = nabla_d S^{da} - J^a/2,
W_desc^a = +J^a/2,
W_conf^a(f g_background,q g_background)
  = f nabla^a q - q nabla^a f                  (D=3).
```

There is no extra wedge half in the ordered bilinear W. The paper's
`1/(8piG)` times its wedge half is already `1/(16piG)`. The conformal
current is not `-J_tensor/2`: conformal tensors are not TT and the trace
terms in P are essential. All signs above reverse if the argument order
is reversed, or if the Hollands-Wald 2012 definition replaces omega_P.
For the proposed descendant examples, compute `nabla_d S^{da}` directly
in the improved-current implementation; substituting `div S=J` before
the comparison would not exercise that derivative term independently.
Even with direct differentiation, these examples test the Codazzi
subclass and do not numerically cover all TT tensors. This is a scope
qualification, not a request to broaden the parent's bounded tests.

These reports are consistent with the independently derived Ward
identity. The large omission errors confirm that time faces are material
in these regulated examples. They are not evidence for equality with
the external mixed response, nor for a physical canonical fold.

The concrete next independent use of this review is to evaluate the
explicit local `chi_Y` from the existing compact-source derivatives,
then compare its oriented integral with the pure-descendant EH current
using the beta improvement at the same cutoff. Keep that local charge
input distinct from the canonical/SK identification of the mixed legs.
The regulated slab contraction, its `-3G` formal fold coefficient and
this bare EH charge are useful separate inputs. They do not yet establish
an Einstein-only cut, a renormalized horizon limit or the full selected
diagram.

## Prospective Compact-Source Charge and Finite Shell

This addendum was recorded before the parent's results; the subsequent
assessment appears below. No source quadrature or shell integration was
performed here. The observable flag is **bare EH charge only**;
**selected diagram established: false**.

### Source Jets

Use the parent's analytic source representation

```text
F(p,m,Y) = 2 Re integral w a_ball^3 D(p,m,Y)^(-3),
D = sqrt(1+pm) A(Y) + p C + m conjugate(C).
```

The source weight w is real and includes the previously fixed source
measure and conformal factors. It, a_ball and C are independent of the
bulk coordinates; A is real. The current metric implementation's
`horizon_coefficients` has precisely this Y-independent C. At X,

```text
D=A, D_p=C, D_m=conjugate(C),
D_pp=D_mm=0, D_pY=D_mY=0, D_Y=A'.
```

The chain rule therefore gives

```text
F_pp|X = 24 a_ball^3 integral w Re(C^2)/A^5,
F_pY|X = 24 a_ball^3 integral w Re(C) A'/A^5,
F_mm|X = F_pp|X,   F_mY|X = F_pY|X.
```

Both proposed coefficients and signs are correct. In particular, the
last formula follows by differentiating
`F_p|X=-6 a_ball^3 integral w Re(C)/A^4`. The square-root denominator
has no pp contribution at X, although it does have a mixed pm
contribution. Differentiating it away from X and then restricting is
essential when forming other jets. For example,

```text
F_pm|X = integral w a_ball^3 [24 abs(C)^2/A^5 - 3/A^3].
```

This term is relevant if one constructs the full Hessian or a scalar
equation check. The reflection relations follow from
`D(m,p,Y)=conjugate(D(p,m,Y))` and the real weight, not from replacing
the complex source leg by its real part before nonlinear products.
The actual h is built from the source-summed F, so its charge contains
the SQUARES OF THE SOURCE INTEGRALS. Integrating the point-source charge
instead would omit the cross terms between different source points.

For increasing Y and `epsilon_pmY=+1/2`, the resulting charge input is

```text
(chi_Y/G)|X = -(9/2)[(F_pp|X)^2 + (F_pY|X)^2/4].
```

The parent has proposed Y quadrature orders `64,96,128`, ranges
`[-6,6],[-8,8],[-10,10]`, and source orders
`24x48,40x80,64x128`. These are recorded prospectively, without changing
their thresholds or interpreting them as completed runs. The compact
gapped source gives a useful analytic tail expectation: with
`A=(a_ball^2+b^2+eta^2)cosh(Y)-2 a_ball b sinh(Y)` and
`abs(eta)>=eta_min>0`,

```text
A >= [(abs(b)-a_ball)^2+eta^2] cosh(Y) >= eta_min^2 cosh(Y).
```

Since C and the source support are bounded, this implies uniform
`F_pp=O(exp(-5 abs(Y)))`, `F_pY=O(exp(-4 abs(Y)))`, and charge density
`O(exp(-8 abs(Y)))`. It supports tail convergence but is not an evaluated
numerical error bound for the proposed ranges.

### Finite-Shell Orientation and Current

Let `Sigma` be `t=0`, `rho in [rho0,rho1]`, `Y in [Y0,Y1]`, oriented
by `d rho wedge dY`, with spacetime orientation
`epsilon_t,rho,Y=+rho`. For the same full-gradient V as in the derivation,
write the pullback of the general charge as
`chi=chi_rho d rho+chi_Y dY`. Then

```text
Omega_P,Sigma = integral_Sigma rho omega_P^t d rho dY,

Omega_P,Sigma
  = integral_(Y0)^(Y1) [chi_Y(rho1,Y)-chi_Y(rho0,Y)] dY
    + integral_(rho0)^(rho1) [chi_rho(rho,Y0)-chi_rho(rho,Y1)] d rho.
```

Thus the lower-Y face is positive and the upper-Y face negative when
each is parameterized by increasing rho. There is no extra unit-normal
minus sign or induced-measure factor to append to `rho omega_P^t`.
The general charge on all four finite edges is

```text
chi_c = -k^2 epsilon_ab c H[F]^{ad} H[q]_d^b/(32piG),
q=Lie_xi F=2pi partial_t F,   k=-3G/sqrt(2).
```

The simplified `chi_Y|X` formula must not be used at a finite rho face:
there xi does not vanish, the Rindler connection is nonzero and the
bifurcation-curve component relations do not hold. Use the displayed
general covariant expression for `chi_rho` on the Y edges as well.

If the volume implementation uses the unscaled fields
`A=H[F]`, `B=H[q]`, and `W=P(A nabla B-B nabla A)`, its normalization is

```text
Omega_P,Sigma/G = (9/(32pi)) integral_Sigma rho W^t d rho dY.
```

The `2pi` in q is included exactly once. This supplies the target for
the proposed shell `rho in [1.05,2.5]`, `Y in [-2,2]`. Differentiating
the full P current independently is a meaningful comparison with the
algebraic charge: defining the volume integrand as `d chi` would only
reproduce Stokes' theorem by construction.

For the parent's time-reflection implementation, a bounded derivative
identity is available without numerical differentiation in time. At
fixed rho,Y set

```text
r=sqrt(rho^2-1),
d=rho A+2r Re(C),   u=r(C-conjugate(C)),   v=r(C+conjugate(C)).
```

For each source denominator, `D(0)=d`, `D_t(0)=D_ttt(0)=u` and
`D_tt(0)=D_tttt(0)=v`. Hence

```text
F0 = 2 Re integral w a_ball^3/d^3,
F_tt|0 = 2 Re integral w a_ball^3 [12u^2/d^5 - 3v/d^4],
F_tttt|0 = 2 Re integral w a_ball^3
  [360u^4/d^7 - 360u^2 v/d^6 + (36v^2+48u^2)/d^5 - 3v/d^4].
```

Odd time derivatives of the real source-summed F vanish at t=0.
The u terms above must still be retained: u is imaginary before taking
the real part, and `u^2` contributes with its algebraic negative sign.
Using F0 alone, or setting the point-source `D_t` to zero prematurely,
would not supply the requisite even time derivatives. Spatial and
covariant derivatives remain necessary for the full tensor current.
An in-memory exact symbolic differentiation of
`[d+u sinh(t)+v(cosh(t)-1)]^(-3)` verified both displayed even-time
derivative coefficients. No numerical source or shell test was duplicated.

Successful four-edge shell agreement would check this particular bare
EH descendant current and charge at finite cutoffs. It would not yet
justify a null-limit interchange, remove the matter/constraint term,
identify the covariant propagator with a canonical SK kernel, or prove
the selected diagram. The source-charge and shell numerical conclusions
will be assessed only after the parent reports their runs.

## Assessment After the Parent's Source and Shell Runs

The parent has now reported the source charge and finite-shell results.
Read the frozen source/shell section of the
[Ward protocol](holographic_bulk_ward_protocol_20261004.md) and inspected
[holographic_bulk_surface.py](../scripts/holographic_bulk_surface.py).
The following numerical values are parent-reported, not independent
reruns by this review. The source-jet formulas, current normalization,
charge formula and orientations were derived independently above.

### Source-Jet and Finite-Shell Approval

The implementation's `bifurcation_jets` has the audited factor
`24*a_ball^3` and both positive signs. `charge_density` squares the
source-integrated jets with coefficient `-9/2`, retaining cross-source
terms. The direct mpmath differentiation compares the regular source
kernel at the same 24x48 quadrature nodes. This independently checks
differentiation and reflection on that quadrature, not the continuum
source integral or the accuracy of its original double-precision nodes.
Separate source-grid refinement addresses the latter integration error.

The `field_and_current` implementation constructs H[F] and H[q] with
`q=2pi partial_t F`, evaluates all five P terms with covariant tensor
derivatives, and compares with the raw Green current. Its shell volume
is not defined by differentiating chi. The charge uses the antisymmetric
product S and the factors

```text
chi_Y/G   = -(9/2) rho S^{t rho}/(32pi),
chi_rho/G = +(9/2) rho S^{t Y}/(32pi),
(volume density)/G = (9/2) rho W^t/(16pi).
```

The two antisymmetric index orderings in `epsilon_ab c S^{ab}` are
already included in these component coefficients; no further factor of
two is needed. `shell_integral` uses outer minus inner and lower-Y
minus upper-Y. Its signs and factors match this review's derivation.

Reported results:

| Quantity | Parent-reported result |
| --- | ---: |
| Increasing-Y charge/G, source 64x128, Y order 128, limit 10 | -1.3557037226122422e-5 |
| Previous charge/G, source 40x80, limit 8 | -1.3557037183177167e-5 |
| Last relative charge change | 3.168e-9 |
| Tail-window agreement at limits 6,8,10 with finest source | 1.6e-14 relative |
| Finite-shell full-P volume/G | 7.360551382141437e-7 |
| Finite-shell four-edge flux/G | 7.360551382375249e-7 |
| Shell relative discrepancy, orders 16,24,36 | 1.259e-4, 2.767e-7, 3.177e-11 |
| Codazzi current residual, P contraction versus J/2 | below 1.84e-13 |
| F0 and Ftt scalar KG absolute residuals | below 1.31e-18 |
| Direct mpmath Fpp,FpY differentiation at Y=0,.5,1 | relative error below 5.38e-16 |
| Reflection comparison at those points | reported zero |

The reported charge refinement passes the frozen `1e-5` gate, the
source-jet comparison passes `1e-10`, and the final shell comparison
passes `1e-6` with decreasing errors. **Accept these as parent-reported
finite-cutoff checks of the bare descendant EH charge and current.**
The sign of the increasing-Y charge also follows analytically from its
negative sum-of-squares expression for this real reflection-symmetric
source, independent of the numerical agreement.

Tail-window agreement is a stability check, not a rigorously evaluated
tail bound. The analytic decay estimate above supplies the reason the
tail is small; it does not turn the reported `1.6e-14` into a certified
total error. Likewise the last source-grid change is an observed
convergence diagnostic, not an outward-rounded error certificate.

### Surface Orientation Versus Printed (3.44)

Define a quantity whose orientation cannot be mistaken:

```text
Q_plus := integral_(X, increasing Y) chi,
Q_inner := integral_(X, induced inner-boundary orientation) chi = -Q_plus.
```

The reported result is `Q_plus/G=-1.3557037226122422e-5`. Thus the
same one-form contributes `+1.3557037226122422e-5` to `Q_inner/G`.
This is an orientation change, not a new physical sign or a change of
the EH current convention. The finite shell already verifies

```text
Omega_P = Q_outer - Q_inner_face_plus + Q_lowerY - Q_upperY.
```

Here `Q_inner_face_plus` is the increasing-Y integral at the finite
inner radius, not the bifurcation-curve charge Q_plus. Only if the inner
limit is established and all outer/transverse terms vanish in the
specified limiting procedure does this become

```text
Omega_P = -Q_plus = Q_inner.
```

This conditional equality does NOT imply that the two terms printed in
(3.44) cancel. The paper's (3.33) writes its subregion boundary terms as
`integral_R chi - integral_X chi`; the natural translation uses a
separately oriented positive cross-section X, corresponding to Q_plus,
with the inner-boundary minus already explicit. With that translation,
literal (3.44) would contain `Omega_P-Q_plus`, which would be
`-2Q_plus` under the conditional limiting equality, not zero. Replacing
the printed `integral_X chi` by Q_inner would instead yield zero, but
that silently absorbs an additional inner-boundary sign and is not
licensed by (3.33). Neither expression is asserted to be the physical
selected answer: the remaining convention and matter issues must first
be reconciled. In particular, a change to omega_HW must be propagated
through the charge identity and the rest of the formula, not applied
only to its volume term.

There is a concrete printed sign problem as well. In the local primary
text and the retrieved
[2512.11754v2, page 20, (3.42)-(3.44)](https://arxiv.org/pdf/2512.11754v2),
(3.42) has `+integral_X chi_[xi,V](h)` and a second term
`-integral_X chi_V(...)`. The following sentence sets the second term
to zero, but (3.43) changes the surviving first term to a minus sign,
which (3.44) retains. A fixed common orientation does not explain a
sign change between those two adjacent equations. This is the same
printed issue previously flagged in the
[diagram source review](holographic_bulk_diagram_source_review_20261001.md).
It must be resolved from a consistently ordered symplectic/Noether
identity with the semiclassical matter sector; the successful bare EH
shell calculation does not select a correction to the printed paper.

### Remaining Scope and Next Action

The actual source jets and finite-shell implementation now have the
bounded approval stated above. The regular-coordinate inner-limit and
outer-decay tests were still awaiting a parent report at this stage;
the final update below records their reported success. Pointwise success
at Y=0,.5,1 does not alone prove uniform integrated convergence or
disappearance of the Y-edge terms as the shell is enlarged.

Next retain Q_plus, Q_inner and every finite face as separately named
outputs while checking those limits. Derive the sign map to the
printed (3.44) with the full fixed-vector charge convention, explicit
surface orientations, EH-potential improvements and the matter-state
transformation. The result established here is a particular smooth
source-descendant bare EH charge and its finite-shell current identity.
It is not the constrained canonical SK action, a singular causal-fold
limit, a renormalized surface observable, or the selected diagram.
**Bare EH only; selected diagram established: false.**

## Final Bounded Addendum

The parent has reported the remaining prospective smooth-descendant
limit checks. These are parent-reported numerical results; this review
did not rerun them or the source/shell calculations.

| Check at Y=0,.5,1 | Cutoff | Reported relative vector-norm error or ratio |
| --- | ---: | ---: |
| Inner chi versus the regular-coordinate X prediction | rho-1=.01 | .6534418974 |
| Inner chi versus the regular-coordinate X prediction | rho-1=.0001 | .08000264593 |
| Inner chi versus the regular-coordinate X prediction | rho-1=.000001 | .008126031222 |
| Outer chi norm divided by X norm | rho=8 | 1.12549e-5 |
| Outer chi norm divided by X norm | rho=16 | 1.79989e-7 |
| Outer chi norm divided by X norm | rho=32 | 2.82858e-9 |

The inner errors decrease and the final value is below the frozen
`5e-2` threshold. The final discrepancy is about 0.81%, not a
machine-precision endpoint evaluation. The approach is consistent with
the regular-coordinate relation `p=m=sqrt(rho^2-1)` on t=0: smooth
dependence on p,m can produce corrections of order `sqrt(rho-1)`, so
an order `rho-1` convergence rate should not be assumed. The outer norms
decrease below the frozen `1e-3` threshold and by approximately 1/64
per doubling of rho, consistent with the predicted `O(rho^-6)`.

**Accept the reported checks in their declared scope:** approach of
the complete compact-source descendant's bare charge to its local X
value, and decay of that charge at sampled outer points. These checks
do not concern removal of the singular causal-contour regulator. They
also do not establish uniform integrated convergence, simultaneous
radial/Y cutoff removal, or a renormalized horizon observable. The
finite-shell identity, full increasing-Y local charge and these sampled
limit checks remain separately identified results.

### Archived Primary Sign Evidence

Independently computed SHA-256 checksums of the four newly archived
files; all match the parent-supplied values:

```text
data/raw/holographic-bulk-ward-v1/1201.0463v4.pdf
8389c8b07a1a72d36349e34708d33f6361e2fca61c1d51f0229f85724227ad89

data/raw/holographic-bulk-ward-v1/gr-qc-9403028v1.pdf
eecd25f574d73e7db0e89961db003feccf8de4e413d715a0670f426d4b5b7e7c

data/derived/holographic-bulk-ward-v1/1201.0463v4.txt
2a2592b517844715529dc0beca12f8c15a283271e384e9b8b8d53577690704f0

data/derived/holographic-bulk-ward-v1/gr-qc-9403028v1.txt
f0d8579ac7d2d8bc5f3926777706ba706aab28d44b1a1b4a6331264d4b8f5b68
```

The archived [Hollands-Wald text](../data/derived/holographic-bulk-ward-v1/1201.0463v4.txt)
prints `delta_1 theta(delta_2)-delta_2 theta(delta_1)` in (19), and
`P(gamma_2 nabla gamma_1-gamma_1 nabla gamma_2)` in (22).
The archived [Iyer-Wald text](../data/derived/holographic-bulk-ward-v1/gr-qc-9403028v1.txt)
prints `delta_2 Theta(delta_1)-delta_1 Theta(delta_2)` in (44).
This independent local reading confirms the previously audited opposite
argument ordering. The physical ordered bilinear retains `1/(16piG)`;
the local paper's wedge half has already been accounted for. Neither
archive resolves the separate printed transition from (3.42) to (3.43)
in 2512.11754v2. No cancellation with its (3.44) is inferred.

### Final Decision and Next Bottleneck

This bounded review is complete. Its independently derived EH-current
improvement, source-jet identities and fixed-vector chi formula, together
with the parent's passing finite-cutoff and sampled-limit controls, are
qualified **bare EH inputs** for the actual smooth compact-source
descendant. Numerical provenance remains parent-reported; the independent
work consists of algebra, exact symbolic checks, code/protocol inspection
and primary-source sign/hash verification. No parent file was modified.

The next substantive bottleneck is the **source-contracted canonical SK
constraint and junction identity derived from the action**. Use the
qualified current and chi as fixed inputs. Derive the canonical bracket,
source vertex, constraints and any auxiliary/operator terms, then the
oriented cap/fold momentum matching and boundary/corner contributions,
for the same continued complete inverse. That derivation must establish
whether the source-contracted fold gives the external mixed response;
the Ward identity alone does not do so. Retain its matter-state terms
when translating to the HW charge and printed (3.44).

No additional local-current normalization fit or repetition of these
passed numerical controls is needed to state this bottleneck. The
selected diagram, its possible cancellation, and its renormalized
physical surface interpretation remain unproved.
**Final status: bare EH inputs qualified within the stated scope;
selected diagram established: false.**

## Uniform Smooth-Source Bare Limit

This further analytic assessment supersedes the earlier restriction to
sampled inner/outer limit checks for the smooth compact-source descendant.
It does not change any statement about singular causal-contour limits,
canonical SK identification, counterterms or the selected diagram.

### Denominator and Scalar Derivatives

The parent's proposed bound is valid. Put `a=a_ball>0`,
`M=a^2+b^2+eta^2`, `c=Re C=(b^2+eta^2-a^2)/2`, and
`r=sqrt(rho^2-1)`. At t=0 the source denominator is

```text
D=rho A(Y)+2r c,
D/(rho cosh Y)
  = M-2ab tanh Y+2c sqrt(1-rho^(-2)) sech Y.
```

The squared norm of
`(tanh Y, sqrt(1-rho^(-2)) sech Y)` is at most one. Cauchy-Schwarz
and `4a^2 b^2+4c^2=M^2-4a^2 eta^2` therefore give

```text
D/(rho cosh Y) >= M-sqrt(M^2-4a^2 eta^2)
              = 4a^2 eta^2/[M+sqrt(M^2-4a^2 eta^2)] >= delta > 0.
```

The last inequality is uniform over the fixed compact source because
`abs(eta)>=eta_min>0` and M is bounded above. For example,
`delta=2a^2 eta_min^2/M_max` is a valid positive lower bound.
This proves a real positive denominator at t=0 for all `rho>=1` and
all Y; it is stronger than a check at three transverse points.

For every fixed finite derivative order n,j,l required here, at t=0
and `rho>=2`,

```text
abs(partial_rho^n partial_t^j partial_Y^l D)
  <= C_njl rho^(1-n) cosh Y,
abs(partial_rho^n partial_t^j partial_Y^l F)
  <= C'_njl rho^(-3-n) sech^3 Y.
```

To obtain the first estimate use
`D(t)=rho A+r(C exp(t)+conjugate(C) exp(-t))`, bounded source C,
the cosh/sinh derivatives of A, and derivatives of r at `rho>=2`.
Every chain-rule term for `D^(-3)` then has the stated rho power:
each denominator derivative contributes its radial derivative count,
while its factor `rho cosh Y` is cancelled by one extra inverse D.
Source integration preserves the bound since `integral abs(w)` is
finite. Constants depend on the chosen derivative orders and fixed
source; there is no claim of one constant for arbitrarily high orders.
These are scalar coordinate-derivative estimates, not bounds with the
same radial power for every covariant tensor component.

### Tensor Factors and Uniform Y Edges

The scalar estimate does imply the required charge decay once the
Rindler metric factors are included. At t=0 set `N=rho^2-1`,
`A_ab=H[F]_ab` and `B_ab=H[2pi partial_t F]_ab`. Time reflection gives
`A_ti=0` for i=rho,Y, and B has only mixed t-rho and t-Y components.
The component bounds, each with an additional factor `sech^3 Y`, are

```text
A_tt=O(rho^-1),   A_rho,rho=O(rho^-5),
A_YY=O(rho^-1),   A_rho,Y=O(rho^-4),
B_t,rho=O(rho^-4),   B_tY=O(rho^-3).
```

For example `B_t,rho=2pi(F_tt,rho-rho F_tt/N)` and
`B_tY=2pi F_tt,Y`. Raising indices with
`g^tt=-1/N`, `g^rho,rho=N`, `g^YY=1/rho^2` gives

```text
S^{t rho}
  = B_t,rho (A_tt/N+N A_rho,rho) + B_tY A_rho,Y/rho^2,
S^{tY}
  = A_tt B_tY/(N^2 rho^2)
    + B_t,rho A_rho,Y/rho^2 + B_tY A_YY/(N rho^4).
```

Consequently, for this reflection-symmetric source,

```text
abs(chi_Y) <= C rho^-6 sech^6 Y,
abs(chi_rho) <= C rho^-9 sech^6 Y             (rho>=2).
```

The first is the proposed bound; the second supplies the missing
integrable control of the Y edges. Differentiating the same component
expressions gives `partial_rho chi_Y=O(rho^-7 sech^6 Y)` and
`partial_Y chi_rho=O(rho^-9 sech^6 Y)`. Thus the pulled-back bare current
`d chi` is absolutely integrable in this outer region. These estimates
use the already derived local EH-current identity, not a numerical
identification of a propagator with a canonical field.
Independent in-memory symbolic contraction verified both displayed S
components and the polynomial identity in the denominator bound; no
source or current numerical integration was repeated.

### Inner Region and Full Bare Integral

Near X work in the regular chart, on the slice `p=m=s>=0`,
`rho=sqrt(1+s^2)`. The fixed source has
`A>=eta_min^2 cosh Y` and bounded C. For a sufficiently small uniform
neighborhood in p,m, the analytic branch of
`A sqrt(1+pm)+pC+m conjugate(C)` stays bounded away from zero by a
positive constant times cosh Y. All needed fixed-order scalar
derivatives in this chart are bounded by `C sech^3 Y`. The regular
metric, its inverse and their required derivatives are bounded there,
and xi is linear in p,m. Hence the regular components of chi and of
the descendant current are bounded by `C sech^6 Y`.

In particular `chi_Y` tends pointwise to the audited X expression with
an integrable bound independent of s. On the slice, conversion of the
other component gives

```text
chi_rho = (rho/s)(chi_p+chi_m),
abs(chi_rho) <= C (rho/sqrt(rho^2-1)) sech^6 Y.
```

The apparent singularity is integrable in rho at one. The same
Jacobian controls the pulled-back current there. The intervening
compact radial region is covered by the positive denominator bound
and smoothness. Combining all three regions yields a nonnegative
integrable radial function b(rho) with

```text
abs(chi_rho(rho,Y)) <= b(rho) sech^6 Y,
integral_1^infinity b(rho) d rho < infinity.
```

The Y-edge integrals therefore vanish uniformly in both radial
cutoffs as `abs(Y)->infinity`. The integrated outer radial charge
vanishes as `O(rho^-6)`, and dominated convergence identifies the
inner radial integral with Q_plus. Applying the established finite-shell
Stokes identity now gives the full smooth-source bare result

```text
Omega_P,full-bare = -Q_plus,
Omega_P,full-bare/G = +1.3557037226122422e-5
                     (using the parent's charge quadrature).
```

The equality is an analytic consequence in the stated smooth-source
bare EH problem. The decimal inherits the parent's source quadrature
accuracy and convergence qualifications; it is not a new independent
full-volume numerical run or a certified error interval. It must not
be substituted for the selected diagram or identified with a
renormalized symplectic form. In particular, the oriented-sign analysis
of printed (3.44) above remains unchanged: no cancellation follows.

## Prospective Direct Euclidean Exchange Route

The parent's earlier direct-exchange proposal is a useful alternate
route to examine; it need not wait for a homogeneous Fock cut. There
is, however, a distinction between the scalar s-channel topology and
the particular contour contribution selected by the paper.

### Diagram Labels and What Continuation Selects

In the local primary text, (4.26) defines the causal stress/composite
leg, not the two-vertex diagram. Figure 4(a) and (4.30) select the
Euclidean/Lorentzian vertex placement. The full Euclidean two-vertex
exchange is (4.40). Section 4.3 splits it in (4.41) into regular/excess
pieces T1,T2,T3,T4 before continuation. The continued T2 is Figure 4(a),
T3 vanishes, T4 gives Figure 4(c), and the all-regular T1 gives the
Euclidean-vertex contribution Figure 4(d).

Thus `K_Q(b1) Gcan K_Q(b2)` with both scalar lines from b1 attached
to the first vertex and both from b2 to the second is the right
scalar-annihilation s-channel topology. Continuing its fully integrated,
unsplit Euclidean boundary answer does not by itself extract Figure
4(a). It continues the topology including its other contour placements.
To bypass the Fock cut for the SAME selected contribution, keep the
vertex-region split or equivalent contour labels before simplifying
the integral. At nonunit alpha the paper's kernels and geometry also
depend on alpha; the established pure-AdS inverse identity cannot be
silently applied unchanged to an excess-region integral.

### Separated Boundary Pairing and Its Domain

The proposed `4pi/abs(b12)^6` has an independent algebraic basis in a
specified radial-cutoff/distributional prescription. First take smooth
compact boundary sources J1,J2 with disjoint supports, and let
`Fi=integral Ji fi`, `Hi=H[Fi]`. At the support of J2, F1 is normalizable:

```text
F1=z^3 a1(x)+O(z^5),
H1_zz=8z a1(x)+O(z^3),
a1(x)=integral d^2b J1(b)/abs(x-b)^6.
```

Using `partial_z F2=-pi J2/(2z^2)+O(1)` there, the outward lower-boundary
pairing gives

```text
-z H1_zz partial_z F2 -> 4pi J2(x) a1(x).
```

The mixed term vanishes. At the support of J1 the smeared expansion
`H1_zz=O(z log z)`, `H1_zi=O(1)` pairs with normalizable derivatives
of F2 and contributes zero. Regions separated from both supports
also vanish. This recovers the off-diagonal distributional kernel

```text
integral H[F1].H[F2]
  = 4pi integral d^2b1 d^2b2 J1(b1)J2(b2)/abs(b1-b2)^6
```

in that prescription, with regularity and the outer-boundary limits
as in the Euclidean setup. It is not an absolutely convergent
point-source integral. The proposed near-b1 `O(z log z)` estimate
is a SMEARED distributional expansion and cannot be used as a
pointwise bound in a shrinking neighborhood of b1.

Indeed, set `x=b1+z y`. Direct differentiation gives

```text
H[f1]_zz = 8 z^-5 (abs(y)^4-4 abs(y)^2+1)/(1+abs(y)^2)^5.
```

For fixed distinct b2, the leading contracted volume density in this
region is

```text
dV H[f1].H[f2]
  = (96/abs(b12)^6) (dz/z) d^2y
    * (abs(y)^4-4 abs(y)^2+1)/(1+abs(y)^2)^5 + lower-order terms.
```

The profile has zero signed integral over y but nonzero absolute
integral. There is therefore a logarithmic absolute divergence; angular
and radial cancellations cannot be rearranged by an unqualified Fubini
argument. An in-memory exact symbolic calculation checked this Hzz
profile and its zero signed moment. This is a concrete reason to define
the exchange using disjoint smooth smearing and explicit cutoffs before
taking the separated-point distributional kernel. Coincident-source
extensions and contact counterterms remain separate.

### Conditional Coefficient and Its Meaning

With the canonical half-vertices, the proposed ordered s topology has
factor `1/4`: `1/2!` from the expansion, two factors `1/2` from the
vertices, and two assignments of the two external composites to the
vertices. The two scalar Wick contractions at each vertex are already
inside K_Q. Thus, conditional on using the qualified inverse extension
in this further iterated, non-L2 pairing,

```text
D_s,E = (1/4) integral K_Q(b1) (32piG G2) K_Q(b2)
      = (9G/(32pi)) integral H[f1].H[f2],
D_s,E(b1,b2) = 9G/(8 abs(b12)^6).
```

The prefactor was independently checked algebraically. This is a
conditional result for that topology in the declared bulk-only scheme,
not acceptance of a raw unregulated double integral or of Figure 4(a).
Extending the existing single-inverse proof to the double pairing,
including its integration-order and boundary prescriptions, is still
required. For `T2=Q/sqrt(2)` the candidate coefficient is halved to
`9G/16`; no additional Wick factor should be inserted.

A pure separated power is compatible with an order-G normalization
correction to this topology. If an eigenoperator has
`Delta=3+delta_Delta`, its two-point function expands as
`abs(b12)^(-6)[C0+delta_C-2 C0 delta_Delta log(abs(b12) mu)]`.
The candidate constant power coefficient is not the anomalous dimension
and cannot stand for the full gamma. Finite composite normalization or
mixing can change the power coefficient; other exchange contractions,
operator counterterms and the full eigenoperator definition must be
included before interpreting gamma. Extending the pure power through
coincidence can also introduce scale-dependent contact distributions;
those are not a separated anomalous-dimension logarithm.

The useful next direct route is therefore to qualify the disjoint-smeared
Euclidean exchange as a scheme-specific s-topology benchmark, while
retaining the T2 vertex-region label for a separate direct contour
calculation of Figure 4(a). The latter can use the source-contracted
Ward identities without an Einstein Fock factorization, provided its
contour deformation, discontinuity signs, joins and boundary terms are
derived explicitly. Continuing only the final unlabelled Euclidean
power law does not recover that information. This is a prospective
alternative to the canonical reconstruction route, not proof that
either route has already produced the selected diagram.
