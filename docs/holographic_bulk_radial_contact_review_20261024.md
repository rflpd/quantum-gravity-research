# Independent review: radial contacts and the regular free boundary sector

2026-10-24. Bounded follow-up to the source-vertex review. Only this new
review is written; the candidate, source review, scripts, failed report,
correction and other frozen inputs are not edited. No agents, numerical
campaign or further research programme was launched. This is internal
analytic review, not external peer review.

**Disposition of the four requested questions.**

1. **Accept the Euclidean algebra, including candidate equations (5)–(7),
   with a necessary representation qualification.** They specify a local
   FG presentation of the sourced Euclidean inverse. The conserved-source
   pairing does not identify its pointwise value or Cauchy jets with those
   of the selected Hilbert-gauge inverse, or with a physical Wightman leg.
2. **Accept the canonical half-factor and the separate correction.** The
   old literal current is twice the canonical bilinear in the declared
   ordering. Its same-chirality zero survives; its opposite-chirality
   prefactor must be halved. The failed current-v1 processing stays failed.
3. **Accept the spatial-frequency cutoff as a free Poincare boundary-mode
   candidate with integrable interior point kernels.** Its normalization
   is fixed by the action, with no change to kappa. This is neither a
   continuation of the Euclidean cutoff nor the full interacting kernel.
4. **Accept completion equation (7) as a finite free-mode wedge-current
   identity.** Its inner-face term is essential. It is not the actual
   source-contracted E/L remainder, the published QES charge, or its
   missing matter cancellation.

The [radial candidate](holographic_bulk_radial_contact_candidate_20261024.md)
read here has SHA256
`d7e55c07bf51309d877104dfd0e1483a29d8be9a0cc15905dd3888356d97db09`.
Its lines 143–186 contain equations (5)–(7). The subsequent inputs are the
[current correction](holographic_bulk_boundary_mode_current_correction_20261024.md),
[direct-action script](../scripts/holographic_bulk_boundary_mode_current.py),
[failed current-v1 report](../data/derived/holographic-bulk-boundary-mode-current-v1/report.json),
[passing postprocess and its script](../data/derived/holographic-bulk-boundary-mode-current-postprocess-v1/report.json),
and [free-sector completion](holographic_bulk_boundary_mode_completion_20261024.md)
with [mode-check script](../scripts/holographic_bulk_boundary_mode_kernel.py).
The conclusions below distinguish the scopes of these records.

At closeout the [kernel report](../data/derived/holographic-bulk-boundary-mode-kernel-v1/report.json)
was present with all six checks passing and every recorded input hash
matching the current files. Its completion input has SHA256
`c2e203bcab0ac1189681f52af2f2c935fa460e576e4deab07fa7624bae2c28be`.
The report covers both chiralities' metric components and infrared
coefficients, the separated boundary tt covariance, and input integrity;
it explicitly leaves the selected source residual uncomputed. The original
source-review hash remains
`dfebd02b870ecf93adecaa7bbadae43897b89cc97b1013c47f1d91cde6c13691`.

## 1. Euclidean radial form, pole, and source signs

Keep `kappa=8piG`, `P(A)=delta tr(A)-A`, and
`M=integral dz z A`. In two Euclidean boundary dimensions,

```text
p^2 tr(PM)-p_i p_j(PM)_ij = p_i p_j M_ij.
```

Thus `p^2 Q_perp=kappa p_i p_j M_ij` for `Q=kappa P(M)`.
Substitution in the accepted boundary term
`integral p^2 conjugate(Q1_perp) Q2_perp/(2kappa)` gives exactly
`(kappa/2)<j1,(-partial^2)^-1 j2>`, with
`j=-partial_i partial_j M_ij`. The sign of this term is positive and
the coefficient is `kappa/2`, as in candidate (1). This uses the weighted
Fourier form; it introduces no independent zero-mode constant. See the
[symmetric form, lines 35–62](holographic_bulk_radial_symmetric_form_20261024.md).

The covariant tangential pairing has measure `z dz d^2X A_ij h_ij`.
Contracting `D_rad/2` with the source therefore gives

```text
h_rad,ij(z,X) = -kappa integral dr r/max(z,r)^2 P(A(r,X))_ij
 = -kappa [z^-2 integral_0^z dr r P(A(r,X))_ij
                  +integral_z^infinity dr P(A(r,X))_ij/r].    (R1)
```

Pairing a second source supplies the factor `zr/max(z,r)^2=min/max`.
The pole kernel has two derivatives on each argument; their Fourier
signs multiply to positive. Its half-source contraction is

```text
h_pole,ij(p)=(kappa/2) p_i p_j[p_k p_l M_kl]/p^2.             (R2)
```

These checks establish the factors in candidate (2)–(3). They do not
extend that kernel to arbitrary unconserved tensor sources. With
`R_tail` the old rescaled radial solution, the rescaled total field is
`H_FG=R_tail-Q+z^2 p_i p_j sigma`, `sigma=Q_perp/2`.
There is also a direct full-equation check: subtracting `Q` adds
`D[Q]/2` to the `zz` Einstein equation, where
`D[Q]=p^2 Q_perp`. The last term adds `-p^2 sigma`, canceling it.
Its momentum-constraint residual is zero. The original full conserved
source and upper-end conditions remain necessary for the radial tail
itself to satisfy the normal equations. These facts follow from the
[FG reduction, lines 174–239 and 267–286](holographic_bulk_fg_einstein_reduction_20261024.md).

For the actual probe the [source-vertex review](holographic_bulk_source_vertex_review_20261024.md)
gives, without an additional reference derivative,

```text
delta_g <Q_b> = -<T_bb,h>/2,
Kfull_b=-T_bb=Kbulk_b-Pprep_bb,
Kbulk_b=sqrt(2) S(L_b,L_b),
<h Q_b>_connected,leading = R_E[Kfull_b].                    (R3)
```

The response to adding `+lambda Q_b` to the action has the opposite
sign. Since `Pprep_ij=0`, the **tangential block of the full conserved
insertion source** is indeed `A_b,ij=+sqrt(2) S_ij`. Using it in (R1)
gives precisely candidate (6), including its minus sign. The normal
preparation components remain in the full constraints and the derivation
of this representation. This is not permission to replace the full
source by the nonconserved bulk stress. Adding a second explicit
preparation variation to (R3) would double count it.

For the pole polynomial, all nine entries satisfy

```text
v v^T = (omega_E^2+k^2) P_ord + N,
v=(k^2,k omega_E,omega_E^2).
```

The mixed source column is `(M_xx,2M_x_tau,M_tau_tau)`.
With Fourier convention `exp(i omega_E tau)`, multiplication by
`omega_E` is `-i partial_tau`. Candidate (7) therefore means explicitly

```text
C_ord,xx = (kappa/2) k^2 M_tau_tau,
C_ord,x_tau = (kappa/2)[2k^2 M_x_tau-i k partial_tau M_tau_tau],
C_ord,tau_tau = (kappa/2)[k^2 M_xx-2i k partial_tau M_x_tau
                              -partial_tau^2 M_tau_tau-k^2 M_tau_tau],
```

evaluated at `tau=0`. There is no further half factor or Wick-rotation
factor at this Euclidean step. Lorentzian tensor continuation is a
separate operation. This confirms candidate equations (5)–(7).

The polynomial contacts have the displayed signs. For example,
`partial_tau^2 G_k=k^2 G_k-delta(tau)` for
`G_k=exp(-|k||tau|)/(2|k|)`, so the `omega_E^4` term is
`k^4 G_k-k^2 delta-delta''`. The `k omega_E` contact is
`-i k delta'`. These are derivatives of the *ordered scalar inverse*.
They are not automatically present in the ordinary time-ordered product
of already differentiated metric operators. That distinction is exactly
why a separated Wightman mode sum alone does not fix these action/source
contacts. `D_rad` and `P_ord` are local in the boundary plane but not
radially local; their modular-angle support still needs transport.

Independent in-memory symbolic checks verified the moment identity,
all nine polynomial entries, mixed multiplicity, both radial triangles
and the constraint cancellation. An initial direct matrix-equality
assertion needed simplification of its zero residual; the simplified
identity passed. No candidate coefficient was changed.

## 2. What the pairing establishes about an initial-slice leg

The accepted Hilbert result concerns
`h_new=h_R+Lie_(chi(pz) xi0)g`, with

```text
xi0^z=z sigma,
xi0^i=epsilon_i-z^2 partial_i sigma/2.
```

It proves `h_new-R_op[T]=Lie_v g` for a proper H2 vector `v`; see
[Hilbert review, lines 587–621](holographic_bulk_radial_hilbert_review_20261024.md).
The uncut FG field is instead `h_FG=h_R+Lie_xi0 g`. Thus locally

```text
h_FG = R_op[T]+Lie_(v+(1-chi(pz))xi0)g.                     (R4)
```

The last vector is smooth on finite interior regions for the actual
source class, but is not asserted to be a proper H2 vector globally.
The `z^2 p_i p_j sigma` term in `H_FG` generically makes its upper-end
metric L2 norm diverge. One must not apply the Hilbert uniqueness theorem
to `h_FG` itself as though it were in the admitted H1 metric domain.

For the actual sources one can nevertheless justify its **pairing**
equivalence. Set `delta xi=(1-chi)xi0`. Near zero, the known momentum
estimates give `delta xi^z=O(z^4)`, `delta xi^i=O(z^3)` in sup norm.
At infinity `delta xi^z=O(z)`, `delta xi^i=O(1+z^2)`. The source has
`||T_ab||_1=O(z^-3)` there. The flux

```text
F_delta(z)=2 integral d^2X z^-1 conjugate(T_zb) delta xi^b
```

therefore vanishes at both ends, with upper bound `O(z^-2)`. The planar
exhaustion error also vanishes: its bound is `C/L` times
`integral dz z^-1 ||T_ib||_1 ||delta xi^b||_infinity`, finite at both
ends. The lower normal limits and the integrability statements are those
in [boundary review, lines 105–226](holographic_bulk_radial_boundary_review_20261024.md).
This proves `<T1,Lie_delta xi2 g>=0` for this decay class without falsely
declaring the uncut vector proper. It independently explains why the
FG presentation has the same full-source pairing as the admitted metric.

It does not prove that the gauge term in (R4) vanishes on `Sigma`.
A component evaluation on the slice is not a conserved full-spacetime
test functional; neither are its Cauchy jets. Hence candidate (6)–(7)
are legitimate local **FG inverse-response components**, once that
presentation is declared, not a gauge-independent extraction of
`R_op[Kfull]` at a point from `B` alone. A physical mixed leg requires
the actual operator/gauge map and the source transport. Wedge pairings
retain the conversion's currents, normal components and charges.

## 3. Canonical current correction and the regular-mode repair

The primary paper's [equations 3.12–3.13 and footnote 8, text lines
666–684](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt)
include the compensating factor for its configuration-space wedge.
For the explicit two-term antisymmetrization and the already adopted
ordering, the canonical vector current is

```text
omega_P^a(h1,h2)
 = P^{abcdef}(h1_bc nabla_d h2_ef-h2_bc nabla_d h1_ef)/(2kappa),
omega_P=delta_2 theta(h1)-delta_1 theta(h2),
epsilon=z^-3 dt wedge dz wedge dx.                          (R5)
```

This agrees with the [old Ward review, lines 68–124](holographic_bulk_ward_review_20261004.md).
The old radial-contact algebra used the same numerator divided by
`kappa`; it is twice (R5). Its raw same-chirality zero is unchanged.
For `h1=F(t+x)(dt+dx)^2`, `h2=J(t-x)(dt-dx)^2`, the corrected vector is

```text
omega_P = z^6/kappa (partial_x(FJ), 0, -partial_t(FJ))        (R6)
```

in `(t,z,x)` order. Interchanging the two arguments reverses it.
I independently checked (R6) with the TT reduction of the current,
after verifying each field's zero trace and divergence, rather than
reusing the five-term contraction. The same-chirality result is zero
also when one amplitude is conjugated. A plane-wave density is not a
normalizable global graviton mode.

The correction's direct-action script correctly varies the full potential:
the inverse-metric coefficients, the volume variation and both connection
terms are present at its lines 58–77. Its comparison with the P tensor
at lines 78–97 fixes the factor to **positive one half**. The frozen v1
report's failed gates concern its proposed primitive and sign predictions,
not a successful canonical norm. The separate postprocess correctly
retains that failed report and derives the extra derivative terms.
Its eight passing checks have the stated bounded meaning; no v1 failure
has been overwritten or reclassified as a full physical success.

For `u=t+x`, the PBH vector in completion (1) gives, by full Lie
differentiation,

```text
h_tt=h_tx=h_xx=-chi f'''/2,
h_zz=chi' f'/z,
h_tz=-chi'[f/(2z^2)+f''/4],
h_xz= chi'[f/(2z^2)-f''/4].                                 (R7)
```

This is a vacuum linearized Einstein solution, including the normal
components. Multiplying the raw tangential metric by `chi` would be a
different field and would not have this guarantee. The boundary vector
is nontrivial, so this is not a proper gauge transformation to discard.

An independent full-P contraction for two general same-chirality
profiles `f1,f2`, with a common radial `chi`, supplies a useful check
of the corrected action result. After spatial integration by parts,
the slice current has only two remaining bilinears:

```text
I1=integral dx f2 f1',       I3=integral dx f2 f1''',
Omega_P = integral dz [a1(z) I1+a3(z) I3],
a1=chi' chi''/(2kappa)
  =partial_z[(chi')^2/(4kappa)],
a3=(z^2 chi''+z chi'-4chi)chi'/(4kappa)
  =partial_z[(z^2(chi')^2/2-2chi^2)/(4kappa)].                (R8)
```

For smooth packets with the required decay and endpoint profiles,
`chi(0)=1`, `chi'(0)=0`, and sufficient upper decay, this gives

```text
Omega_P(h1,h2)=+I3/(2kappa).                                (R9)
```

For `f1=exp(iku)`, `f2=exp(-iku)`, the density `I3=-ik^3` yields
`-ik^3/(2kappa)`, exactly the corrected parent result. Equations (R8)
also expose the additional `(chi')^2` derivative missed by v1 processing.
This independent calculation was in memory before the parent's request
to close the bounded review; it is not a new numerical programme.

The Brown-York sign needs an explicit charge convention. With
`gamma=z^-2 eta+h2`, `n=-z partial_z`, and
`K=(1/2)Lie_n gamma`, the radius-one AdS subtraction gives

```text
T_ren,ij=-(K_ij-K gamma_ij+gamma_ij)/kappa=h2_ij/kappa
```

at linear order for this tracefree mode. The positive-energy boundary
charge has `delta_1 Q[f2]=-I3/(2kappa)`. The ordered current (R5) is
minus this charge variation, so it is (R9). This is consistent with
the explicit sourced HIW sign in
[gauge/source review, lines 90–127](holographic_bulk_gauge_source_review_20261004.md).

The canonical boundary-scalar potential is
`Theta_sigma^t=dot(sigma) delta sigma`. In the same ordering its current
is `dot(sigma2) sigma1-dot(sigma1) sigma2`. With
`sigma=-f'/(2sqrt(kappa))`, integration by parts gives precisely
`+I3/(2kappa)`. Thus the initial proposal's negative scalar expression
used the opposite order; the saved correction fixes it. No rescaling of
the pole coefficient is warranted or used. The regular metric family
repairs the raw-FG **full-slice free-sector** norm obstruction.

## 4. Spatial-frequency cutoff and the free kernel's actual domain

A fixed radial cutoff leaves metric components proportional to `f` in
its transition region. Relative to a normalized scalar mode,
`f` scales as `E^-3/2`; the resulting metric point kernel is not thereby
infrared qualified. The completion correctly replaces this choice by

```text
chi_k(z)=exp(-Ez)(1+Ez+(Ez)^2/2),  E=|k|,
chi_k'(z)=-E^3 z^2 exp(-Ez)/2.                              (R10)
```

For each nonzero mode this is a full Lie derivative, not a multiplier
applied only to tangential components. It has the endpoints used in
(R8)–(R9), even though it is rapidly decaying rather than compactly
supported above. Multiplication by this spatial Fourier function commutes
with time and spatial derivatives, so the mode-by-mode vacuum equation
is retained. Plane integration enforces equal spatial momenta in the
norm. One can first use smooth momentum packets supported away from zero,
apply the diagonal norm calculation, and then discuss closure in the
specified free-mode Hilbert norm. Opposite chiralities have zero
full-slice charge pairing. These facts are consistent with completion
lines 83–96; they do not supply the sourced constraints.

The six amplitudes in completion (4) have the right signs. In particular
`f=-2i sqrt(kappa) sigma/E`, `u=t-eta x`, gives `h_tx=-eta h_tt` and
the stated imaginary normal-mixed components. Each covariant mode,
including the scalar `1/sqrt(2E)` factor, is
`sqrt(kappa/2) E^(3/2)` times a polynomial in `Ez` and `exp(-Ez)`.
The point-kernel integrand is consequently `O(E^3)` at the infrared end
and a polynomial times `exp[-E(z+z')]` at the ultraviolet end.
At fixed `z,z'>0` the mode integrals and finitely many coordinate
derivatives converge. The boundary limit is a positive-frequency
distribution, not the unqualified separated rational expression at
null coincidence. Formula (6)'s factorial moments and the measure
`kappa/(4pi)` for each chirality are correct.

This validates the stated interior free-kernel construction and its
normalization. The gauge vector itself contains inverse momentum powers;
its existence as a point operator is not implied by the finite metric
kernel. Packet statements and the metric mode sum should be kept separate
from an unqualified operator-valued PBH vector. Likewise a full global
AdS extension, its discrete mode conditions, completeness for the paper's
cut, and a gravitationally coupled state have not been proved here.

The distinction between `chi(|k|z)` and the Euclidean
`chi(sqrt(k^2+omega_E^2)z)` is essential. In particular the latter's
argument approaches zero on the analytically continued massless shell;
its Euclidean large-radius decay proof cannot simply be imported as a
Lorentzian mode proof. The completion explicitly supplies a new spatially
nonlocal gauge instead. It need not have local metric-component
commutators. Any comparison with the original source and contour must
retain the compensating gauge terms and the geodesic-source transport.
The free homogeneous kernel supplies neither `D_rad` nor the action's
ordering/source contacts by itself.

## 5. Wedge current: accept the surface control, not a source residual

Write `F(z)=(1-k^2 z^2/2)(chi')^2+2k^2 chi^2`. The exact canonical
plane-pair vector **density** is `J^t=ik partial_z F/(4kappa)`.
Integrating over the background disk
`-a<x<a`, `0<z<r_*(x)=sqrt(a^2-x^2)`, gives

```text
Omega_R = ik/(4kappa) integral_-a^a [F(r_*(x))-F(0)] dx
        = -ik^3 a/kappa
          +ik/(4kappa) integral_-a^a F(r_*(x)) dx.           (R11)
```

Here `F(0)=2k^2`. No extra surface measure or time-normal sign is to be
attached to this already integrated density. This proves completion
equation (7), including the factor of two from the interval length.
For raw `chi=1`, `F=2k^2` everywhere, and the two terms cancel exactly.
For a regular profile, the upper term records the inner semicircle's
contribution and is generally nonzero. Smooth positive-depth profiles
give a finite expression including the endpoints `x=+-a`.

Full-slice cutoff independence therefore does not imply wedge cutoff
independence. Two profile choices can differ by a vector which is proper
at asymptotic infinity but not zero at the RT face. Its subregion charge
must remain. This is a concrete free-mode test of the missing surface
bookkeeping, not the selected state's QES entropy term: the fields here
are vacuum modes, not the original two prepared sourced mixed legs.
There is no sourced stress-volume term to evaluate in this free test.
That term returns in the actual problem and is not removed by (R11).

## Final qualification for the parent cycle

The source signs and the polynomial-contact representation pass their
bounded Euclidean check. The regular free-sector norm passes with the
canonical half-factor and corrected current orientation. The spatial
cutoff removes the stated interior point-kernel infrared problem, and
the explicit wedge identity retains a nontrivial inner-face term.

What remains is the common physical contour construction joining this
free boundary sector to the original full sourced inverse, its radial
and ordering contacts, metric-dependent preparation, constraints and
gauge conversion. The actual selected E/L source-contracted residual
has not been computed by these checks. Neither the original goal nor
the full order-G ledger is complete. No new physics or external
validation is inferred from this bounded acceptance.
