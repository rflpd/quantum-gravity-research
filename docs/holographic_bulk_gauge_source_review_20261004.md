# Sourced Gauge Identity and the Second Surface Charge

October 4, 2026. Completed bounded internal AI mathematical review, not
external peer review. Only this new document is written. No frozen files
or numerical reports are changed, and no parent numerical checks are run.

## Decision

The proposed TT-conformal contraction and its source coefficient are
correct in the explicitly fixed current convention. The general bare
Einstein-Hilbert identity on the AdS background is

```text
omega_P(h,Lie_zeta g) = -d chi_zeta(h) - zeta_b T_h^(ab) epsilon_a.
```

This identity supplies the source term missing from an argument based
only on the previously established descendant `omega=d chi`. It also
fixes the boundary orientation independently of names for conventions.

The additional proposed surface-charge warning is correct and material:
`Lie_xi(h+Lie_V g)|X=0` does NOT imply
`chi_V(Lie_xi(h+Lie_V g))|X=0`. For the gradient vector and regular
null chart specified below, this charge is
`-k^2 F_p F_m dY/(4G)`, generally nonzero. It is of the same order as
the other gravitational bilinears, not a higher-order remainder.

The full finite-region gauge identity retains this second charge and
two source contractions. It does not yield a selected-diagram value or
an entropy cancellation. In particular it does not repair the printed
sign change between (3.42) and (3.43) by dropping a term or relabeling
the inner-boundary orientation.

## Conventions Held Fixed

All calculations below are Lorentzian on unit-radius AdS3. Define

```text
L_EH=(R+2) epsilon/(16piG),
E_ab=R_ab-(R/2)g_ab-g_ab,                   E_ab[g0]=0,
delta_h L_EH=-E^(ab) h_ab epsilon/(16piG)+d theta(h),
theta(h)=epsilon_a [nabla_b h^(ab)-nabla^a tr(h)]/(16piG),
epsilon_a=i_(partial_a) epsilon,
omega_P(A,B)=delta_B theta(A)-delta_A theta(B),
(Q_zeta)_c=-epsilon_abc nabla^a zeta^b/(16piG),
chi_zeta(h)=delta_h Q_zeta-i_zeta theta(h).                       (1)
```

The potential variation includes the volume form, raising of indices,
and connection. Its other covariant perturbation is held fixed; TT
conditions are imposed only after variation. The spacetime vector
`zeta` is fixed during `delta_h`. For a field-dependent vector one must
subtract `Q_(delta_h zeta)` to reproduce this convention. A vector
computed from the background scalar below is thereafter held fixed for
this variation. No unannounced field-dependent charge prescription is used.

These are the conventions of the frozen
[Ward argument](holographic_bulk_ward_argument_20261004.md) and
[Ward review](holographic_bulk_ward_review_20261004.md). The latter
qualifies the descendant charge, but does not establish the new source
and second-charge identities derived here. No reliance on the name
"Iyer-Wald" or "Hollands-Wald" substitutes for the ordered definition (1).

Let `E^(1)[h]=8piG T_h`. This defines the conserved linear source, not
necessarily a classical scalar-background perturbation. In the actual
problem it is a leading fixed-background matter-state stress variation.
Write the source two-form as

```text
M_zeta[h]=zeta_b T_h^(ab) epsilon_a.                              (2)
```

The index placement agrees with `zeta^a T_ab epsilon^b`. Introducing
a Lorentzian unit normal in a slice integral must preserve this form
orientation; no extra normal sign is to be added afterwards.

## General Fixed-Vector Sourced HIW Identity

The off-shell gravitational Noether current and constraint term are

```text
J_zeta=theta(Lie_zeta g)-i_zeta L_EH=d Q_zeta+N_zeta,
N_zeta=zeta_b E^(ab) epsilon_a/(8piG).                            (3)
```

For example direct substitution of `Lie_zeta g=2nabla_(a zeta_b)`
gives the Komar derivative in `dQ` plus `2E^a_b zeta^b/(16piG)`.
This fixes the constraint sign and factor before linearizing.

Vary (3) about AdS. Covariance of the potential, including the variation
of its argument, gives

```text
delta_h J_zeta = -omega_P(h,Lie_zeta g)+d(i_zeta theta(h)),
delta_h N_zeta = M_zeta[h].                                     (4)
```

To check the first sign explicitly, the first term in the variation is
`delta_h^g theta(Lie_zeta g)+theta(Lie_zeta h)`. Covariance writes
`Lie_zeta theta(h)=delta_(Lie_zeta g)^g theta(h)+theta(Lie_zeta h)`.
Their difference is `-omega_P(h,Lie_zeta g)` with (1). The background
equation removes the term proportional to `i_zeta(E.h epsilon)`.
Combining the two ways to vary `J_zeta` proves

```text
omega_P(h,Lie_zeta g)=-d chi_zeta(h)-M_zeta[h].                    (5)
```

No Killing assumption on `zeta`, TT assumption on `h`, or homogeneous
linearized equation is needed. This is an on-background-AdS identity;
away from a vacuum background the unvaried constraint/Euler terms in
(3)-(4) must be retained. It is a local bare-EH identity, before boundary
counterterm or corner-potential improvements.

On any finite oriented slice `Sigma`, Stokes gives

```text
Omega_P(h,Lie_zeta g)
   =-integral_(boundary Sigma) chi_zeta(h)-integral_Sigma M_zeta[h].
                                                                    (6)
```

If the convention is `boundary Sigma=R-X`, with `X` given its separate
positive cross-section orientation, the right side is
`-Q_R+Q_X-M_Sigma`. With vanishing outer charge it is `+Q_X-M_Sigma`.
For the opposite ordered current `omega_HW=-omega_P`, it is instead
`-Q_X+M_Sigma`, keeping the same `chi` and oriented source integral.
Both terms change sign when the current is reversed.

## Descendant and TT-Conformal Check

Now specialize, without rederiving the old descendant charge:

```text
(Box-3)F=0,       H_ab[F]=nabla_a nabla_b F-g_ab F,
h=k H[F],        E^(1)[h]=k H[F]/2,
T_h=k H[F]/(16piG),
xi Killing,      q=Lie_xi F,
V=-(k/2)grad F,  zeta=[xi,V]=-(k/2)grad q,
gamma=h+Lie_V g=-k F g,
B'=Lie_xi gamma=-k q g=Lie_xi h+Lie_zeta g.                       (7)
```

Here `k` includes the physical metric normalization; for the prepared
leg it is `-3G/sqrt(2)`. It is not a canonically normalized graviton
coupling. Real source fields can be used; the algebra is also bilinear
over complex fields without replacing products by conjugate norms.

Varying the full potential in three dimensions, with `A` TT, gives

```text
omega_P^a(A,s g)=-A^(ab) partial_b s/(32piG),
omega_P^a(f g,s g)=(f nabla^a s-s nabla^a f)/(16piG).              (8)
```

For the first formula, the two varied potential coefficients are
`delta_(s g) theta^a(A)=A^(ab)s_b/(32piG)` and
`delta_A theta^a(s g)=A^(ab)s_b/(16piG)`; the relevant volume
variations vanish by TT. These explicitly check the relative sign.
For the second formula the volume variations do contribute and cannot
be discarded using a TT formula outside its domain.

Consequently the parent's candidate contraction is

```text
omega_P(h,B')=k^2 H[F]^(ab) q_b epsilon_a/(32piG)=-M_zeta[h].     (9)
```

The established descendant identity is
`omega_P(h,Lie_xi h)=d chi_zeta(h)`. Since
`Lie_zeta g=B'-Lie_xi h`, (9) implies

```text
omega_P(h,Lie_zeta g)=-d chi_zeta(h)-M_zeta[h],                    (10)
```

independently checking the general sourced identity (5). It is important
that (9) is generally not zero: a conformal second leg is not TT, and
source stress has not disappeared through the scalar KG equation.

## The Second Charge Does Not Vanish

For any fixed vector `V` and any conformal perturbation `B=s g`, direct
variation of the same Komar charge gives

```text
(chi_V(s g))_c = epsilon_abc
          [V^b nabla^a s-(s/2)nabla^a V^b]/(16piG).              (11)
```

In detail `delta epsilon=(3s/2)epsilon`,
`delta nabla^a V^b=-s nabla^a V^b
 +(g^ab V.s+V^b s^a-V^a s^b)/2`, and
`theta^a(s g)=-2s^a/(16piG)`. Varying `Q` and subtracting
`i_V theta` then produces (11). Dropping the potential term or varying
only the connection would give the wrong sign or coefficient.

For (7), the term proportional to `q nabla^a nabla^b F` is symmetric
and drops out of the epsilon contraction even away from the surface:

```text
(chi_V(B'))_c=k^2 epsilon_abc (nabla^b F)(nabla^a q)/(32piG).      (12)
```

At the bifurcation curve use the regular chart

```text
p=m=0,  g_pm=1/2,  g_YY=1,  epsilon_pmY=+1/2,
xi=2pi(p partial_p-m partial_m).
```

Then `q|X=0`, but `q_p=2pi F_p`, `q_m=-2pi F_m`, and `q_Y=0`.
Raising the exchanged null indices in (12) yields exactly

```text
chi_V(B')|X = -k^2 F_p F_m dY/(4G).                              (13)
```

For the real time-reflection-symmetric source `F_p=F_m` on this slice,
so this is nonpositive and need not vanish. No numerical nonzero value
is inferred here. The formula itself refutes a general inference from
`B'|X=0` to vanishing `chi_V(B')`: the charge contains derivatives of
`B'`, and its normal derivatives need not vanish.

A local counterexample is particularly transparent. At a point of `X`
choose smooth KG Cauchy data with `F=0`, covariant Hessian zero, and
`F_p=F_m!=0`. These jets obey the scalar equation and admit a local
smooth solution. The old descendant charge at that point is zero,
whereas (13) is nonzero. Thus there is no identity making this new
charge equal to twice the old charge, as would be needed to turn the
printed surviving plus into a minus by retaining just this term.
This is a local counterexample to the asserted algebraic simplification,
not a replacement for the actual compact preparation or its state map.

## Complete Finite Gauge-Transformation Identity

Apply (5) separately to the two cross terms in the bilinear expansion.
Antisymmetry gives

```text
omega_P(gamma,Lie_xi gamma)
 =omega_P(h,Lie_xi h)
  -d chi_zeta(h)+d chi_V(B')-M_zeta[h]+M_V[B'],
T_(B')=Lie_xi T_h.                                               (14)
```

The last equality follows because the linearized Einstein operator
commutes with a background Killing Lie derivative and annihilates
`Lie_zeta g`. In particular both source terms are fixed by the same
linearized equations, not independent adjustable corrections.

The finite integral form is

```text
Omega_P(gamma,Lie_xi gamma)-Omega_P(h,Lie_xi h)
 =-integral_(boundary Sigma) chi_zeta(h)
  +integral_(boundary Sigma) chi_V(B')
  -integral_Sigma M_zeta[h]+integral_Sigma M_V[B'].                (15)
```

With outer terms absent and the convention `boundary Sigma=R-X`,
the two surface terms are `+Q_zeta,X-Q_V,X`, not their negatives.
All other finite faces are retained until their fluxes have actually
been controlled. No exhaustion or cap/fold limit is assumed in (15).

For this descendant the identity has a completely explicit local check.
Set `c=k^2/(32piG)`. Equations (7)-(12) give

```text
M_zeta^a=-c H[F]^(ab) q_b,        M_V[B']^a=-c H[q]^(ab) F_b,
(d chi_V(B'))^a
 =c [2(F q^a-q F^a)+H[q]^(ab) F_b-H[F]^(ab) q_b],
omega_P^a(gamma,Lie_xi gamma)=2c(F q^a-q F^a).                   (16)
```

The superscript on `d chi` denotes its vector coefficient relative to
`epsilon_a`. Substituting (16) into (14), using only the already frozen
descendant identity, proves equality of all components. This is the new
full gauge/source identity; the conformal current is not inferred to
vanish and neither source term nor the second charge is omitted.

## What Matter Can Cancel

At leading fixed-background order the source term has the expected
matter-generator interpretation. For a normalized state, let
`a=-i<psi|delta psi>` and use the *same reversed variation order*
`f_P(A,B)=delta_B a(A)-delta_A a(B)`. For a fixed Hermitian generator

```text
K_zeta=integral_Sigma epsilon_a zeta_b T^(ab),
delta_zeta |psi>=-i K_zeta |psi>,
f_P(delta psi,delta_zeta psi)
 =2 Re <delta psi|K_zeta|psi>
 =delta_state <K_zeta>=integral_Sigma M_zeta[h].                  (17)
```

The last equality requires `T_h` to be the corresponding fixed-background
state stress variation, as in the leading source problem. Varying the
metric dependence of `K_zeta`, counterterms, or the physical dressing
requires those extra terms explicitly; they are not included by notation.
Subregion generators and the special purified state used in section 3.2
also require that construction's assumptions. Equation (17) is not a
calculation of all matter diagrams or the full renormalized Berry form.

Where that matching is valid, matter cancels the bulk `-M` in (6).
The compatible total form obeys `F_P(h,delta_zeta)=-integral_boundary chi`.
Its finite gauge law has the two surface terms of (15), with the bulk
source contractions canceled by the matched state variations. It still
has the `chi_V(B')` term. Canceling a volume constraint contribution is
not a proof that a separate finite-surface charge vanishes.

## Classical Versus Quantum HW Conditions

There is a geometric characterization of the omitted charge. Choose
parallel orthonormal normals `(t,x)` and unit tangent `Y` along a
background bifurcation geodesic. Let the boost be
`xi=kappa_B(x partial_t+t partial_x)` and define the mean-curvature
vector by `K^a=(nabla_e e)^a_perp`. Suppose
`B'=Lie_xi gamma=0` along `X`. Boost invariance then sets
`gamma_tY=gamma_xY=gamma_tx=0` and `gamma_tt+gamma_xx=0` on `X`.
For fixed coordinate location of this curve,

```text
delta K_a = partial_Y gamma_Ya-(1/2)partial_a gamma_YY
          =-(1/2)partial_a gamma_YY,             a normal,
chi_V(Lie_xi gamma)|X
          =kappa_B V^a delta K_a dY/(8piG).                      (18)
```

One direct derivation uses `B'|X=0` in the fixed-vector charge. Its
derivative terms reduce to
`-[V^t partial_x B'_YY+V^x partial_t B'_YY]dY/(16piG)`;
`partial_x B'_YY=kappa_B partial_t gamma_YY` and
`partial_t B'_YY=kappa_B partial_x gamma_YY` give (18).
Tangential terms cancel. This calculation fixes the sign using the
same spacetime orientation as (13).

For `gamma=-kF g`, `delta K_a=(k/2)partial_a F` in the normal
directions. With `kappa_B=2pi` and `V=-(k/2)grad F`, (18) reproduces
(13). **Classical extremality**, `delta K_a=0`, would make the charge
vanish. Boost invariance alone does not.

Quantum extremality is instead stationarity of `A/(4G)+S_bulk`.
With the convention `delta_X A=-integral K_a delta X^a dY`, a
linearized, fixed-location QES obeys

```text
-delta K_a/(4G)+delta s_a=0,
s_a=(1/sqrt(gamma_X)) delta S_bulk/dX^a.                         (19)
```

Thus, if the actual state and metric satisfy that generalized condition,
(18) with boost normalization `2pi` becomes
`chi_V(B')|X=V^a delta s_a dY`. This need not vanish. It identifies a
possible entropy-shape contribution of the correct order, not a proved
cancellation by a specific omitted diagram. With `k=O(G)`, both (13)
and the old descendant charge are `O(k^2/G)=O(G)`.

The candidate gradient vector does meet the previously checked local
boost/Killing conditions (D.6)-(D.8). Subject to the stated horizon
endpoint decay, its value also agrees with
`V_+|X=(1/2)integral_0^infinity h_++ dp=-k F_p|X/2` and the other
normal counterpart. In its conformal representative the null-null
metric on each horizon is zero, so the metric condition (D.2) holds
under the assumptions used to derive that condition. These facts are
already qualified in the
[metric-boundary review](holographic_bulk_metric_boundary_review_20261004.md).

They do not independently compute `delta s_a`, establish the full
renormalized preparation/state map, or verify the paper's infinite-boost
purification assumptions. Accordingly the gradient vector is a qualified
local particular-solution HW candidate, not an unconditionally established
physical QES shift. Its nonzero bare charge is not, by itself, proof that
it fails the *quantum* HW conditions. It does show that a classical
extremality-based vanishing argument needs an additional hypothesis here.

A smooth multiplier identically one in a neighborhood of `X` preserves
all these local jets and the nonzero charge (13). It introduces new
terms where it varies; the global representative is then not simply
`-kFg`, and only the general identity (14)-(15) applies there. Localization
cannot be used to keep the conformal bulk formula while deleting the
transition current. Nor does boundary-triviality imply triviality at the
QES. Transverse endpoints and source-supported Euclidean falloffs remain
separate global questions.

## Ref. [16]: The Missing Transfer Hypothesis

The parent has now archived the actual reference,
[1705.03026v1](../data/derived/holographic-bulk-gauge-source-v1/1705.03026v1.txt),
*Nonlinear Gravity from Entanglement in Conformal Field Theories*.
Section 2.1 explicitly uses a classically extremal HRRT surface. Its
first linear HW condition is
`nabla_alpha gamma^alpha_a-(1/2)nabla_a gamma^alpha_alpha=0`,
where `alpha` is tangent and `a` normal. This is precisely the
classical mean-curvature condition distinguished in (18), not just
boost invariance of the metric value.

Appendix C writes `dot gamma=Lie_xi gamma` and initially uses
`dot gamma|X=0` to remove the undifferentiated terms in its charge.
The subsequent cancellation explicitly also uses (C.3):

```text
nabla_alpha dot gamma^alpha_+/- = 0,
nabla_+/- dot gamma^alpha_alpha = 0.                             (20)
```

For our three-dimensional conformal representative `dot gamma=-kq g`,
the first expression vanishes at `X`, but the second is

```text
nabla_p dot gamma^Y_Y=-k q_p=-2pi k F_p,
nabla_m dot gamma^Y_Y=-k q_m=+2pi k F_m.                          (21)
```

These derivatives do not vanish for generic prepared-source jets. Thus
the exact hypothesis used in the penultimate step of Appendix C is
missing, and its conclusion cannot be transferred on the strength of
`dot gamma|X=0` alone. The nonzero charge (13) is the explicit retained
term, not a counterexample to that reference's theorem under its actual
classical hypotheses.

Appendix C also chooses `V` normal at the surface. Our gradient may have
a tangential component; that is an additional convention to match, not
the reason for (21). The direct derivation (18) permits a tangential
component and shows that it does not contribute to this charge under
the stated boost condition. Tangential reparametrization does not by
itself restore the missing classical mean-curvature hypothesis.

There is a second, independent transfer qualification: (2.19) of that
reference reduces the gauge current to `d chi` when the other leg solves
the *homogeneous* linearized equation. Our leg satisfies
`E^(1)[h]=8piG T_h`, not zero. Its replacement is the sourced identity
(5), with current-order signs translated consistently. A full matched
semiclassical state form may cancel its bulk source term as in (17),
but that does not restore (20) or establish that the second bare
gravitational surface charge is zero.

## Printed Signs and the Limit of This Audit

The archived [2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
has the following distinct issues; they must not be combined into a
single inferred entropy result.

1. Equation (3.33) explicitly uses `integral_R chi-integral_X chi`.
   This fixes the natural separately oriented `X` convention. With (1),
   the bare sourced identity gives `+Q_X-M` after the outer term
   vanishes. The printed (4.68) is `-Q_X-M`. Switching only `omega`
   gives `-Q_X+M`, not the printed pair of signs. Thus (4.68) cannot
   be imported unchanged into these fixed bare conventions without a
   demonstrated convention/source translation.
2. The boundary algebra in (15), or the matched total-form version
   following (17), gives `+Q_zeta,X-Q_V,X`. This is the boundary
   pattern printed in (3.42) under the stated current order. For the
   opposite total-current order both signs reverse. The same reversal
   must propagate through its HIW identity and state form.
3. The sentence after (3.42) sets `chi_V(B')|X` to zero. Equations
   (11)-(19) show that this is an additional restriction, not a consequence
   of the stated local boost condition for the sourced conformal metric.
   The quantum-extremal case needs its matter/entropy-shape qualification.
4. Even if that extra vanishing condition were supplied, removing the
   second term in the printed (3.42) leaves a plus first term. Equation
   (3.43) changes it to minus, retained by (3.44), with no displayed
   change of orientation or current order. The new source identity does
   not turn that adjacent algebraic sign change into a justified step.

These are precise obstacles to a literal use of the printed chain with
the frozen bare inputs. They do not establish which fully renormalized,
state-completed equation the authors intended. Section 4 explicitly
leaves the matter cancellation after (4.68) unevaluated. One cannot
select an entropy coefficient by taking whichever orientation of `X`
makes a preferred pair of terms cancel.

The parent now reports independent exact checks of (5) for a general
non-gradient vector with both TT-descendant and conformal legs, plus
the separate regular-point charge variation. The read-only
[gauge-source report](../data/derived/holographic-bulk-gauge-source-v1/report.json)
records, in increasing `Y` orientation,
`Q_V/G=-6.544271953977179e-7`, with source refinement about `3.03e-10`
and independently differentiated source jets agreeing at about `1e-15`.
This review read those results but did not rerun them. The parent also
reports its separate finite all-four-face transformation check passed;
that is implementation evidence, not a proof of physical state matching.

The next conceptual decision should therefore not be another precision
test of the same bare identity. The concrete remaining check is whether
the *same renormalized state and surface prescription* in the conformal
representative supply
`delta s_a=k partial_a F/(8G)` in the normal directions, as required
by (19), together with the consistently ordered matter/surface form.
If so, the nonzero second charge has a generalized-extremality
interpretation that must be retained or explicitly matched in the
complete formula. If not, the gradient vector has not been established
as that physical QES displacement. Either outcome is narrower than a
refutation of the paper or a completed entropy answer.

Until that mapping exists, retain both `Q_zeta` and `Q_V` and the source
integrals. No selected-diagram, full SK, modular, or entropy cancellation
is concluded here. No further task is started by this sidecar.

## Read-Only Provenance

Already archived primary material and frozen local arguments were used.
No new external source or numerical computation was required. Input hashes:

```text
docs/holographic_bulk_ward_argument_20261004.md
89b4a4cc8cbaa2362fa1b2706d24aa91f09f0ae7879ed47d5d5a7c5ad18ed2d7
docs/holographic_bulk_ward_review_20261004.md
2e7a164d2ef67ed9b6192bb16aebbfe42fffe210206193c8d93089940acb305f
docs/holographic_bulk_metric_boundary_review_20261004.md
359f01791fa8ed074a48408e2851a945b1f0d6a50c90f94cf25f0c3f0af0f487
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
data/derived/holographic-bulk-gauge-source-v1/1705.03026v1.txt
3224d3c14d5d51006e86cda0cfc4500430aa0135a89574e2f2e2ef69b6ac6292
data/raw/holographic-bulk-gauge-source-v1/1705.03026v1.pdf
ed4e37a5390d2f99b995b62bb8254740d508b5969f9efd99e398b5acbde6e6ca
data/derived/holographic-bulk-gauge-source-v1/report.json
4b7a7c173e2b7f8bc7b5a3a1c5db79821c0b9a9fd586b6d3c4cca940574cd5c3
```

This is a finite identity and domain audit. It makes no expert-validation
or novelty claim for the standard Noether and gauge machinery used.
