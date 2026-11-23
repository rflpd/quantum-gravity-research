# Actual Modular Source: Independent Bounded Review

October 9, 2026. Internal review, not a novelty or entropy claim.
Only this review file is owned by this reviewer. No production rerun.

## Decision and Evidence

The source map, leading conformal weight, modular Fourier convention and
action-source sign are consistent. The frozen v1 batch remains **9/10**, not
qualified as a whole: source refinement fails at Y=0, u=6 and u=12.
The separate geometry-panel followup passes **5/5** saved gates and supports
the 15 sampled modular weights at the stated tolerances. It does not replace
v1 or establish uniform source convergence. The partition check is degenerate
at Y=.8; the nontrivial order-refinement check there still passes. See below.

Reviewed the archived 2512.11754v2 text, equations 4.2-4.13 and 4.47-4.52;
the cap-exhaustion argument and source-map implementation; the modular-source
script, prospective protocol, four tests, and all saved report rows.
Independently reconstructed saved refinement errors, sum-rule residuals,
matrix Frechet derivatives, matrix-log differences and coefficient factors.
Also performed bounded direct scalar Fourier integrals and pointwise map
checks without invoking the producer or reproducing its source integrations.

Report: `data/derived/holographic-bulk-modular-source-v1/report.json`.
SHA256: `5b1ea343e8af6c360545a214a652178fa911ee22cc544d6f108c85dfd1b176a7`.
All eight recorded provenance entries match the current files. This is a
direct-entry hash check, not a complete transitive dependency manifest.
The parent reports the original full replay terminal and matching the retained
9/10 result, exit 1. No independent full production replay is claimed.

## Source Weight and Normalization

With A=a+i, B=a-i, the inverse map is

```text
q = (A z+B)/(B z+A),   z = (B-q A)/(q B-A),
D = |d log(q)/d log(z)| = |4 i a z/((A z+B)(B z+A))|,
D = Omega_cyl/Omega_R,
J_R = D J_cyl,   J_cyl = exp(-s-1/s-1/(2-s))/(2 pi),
s = |log|z||-.5,   0<s<2.
```

For leading dimension Delta=3 in d=2 this is the correct weight-one
source, not its inverse. The point value must not acquire another area
Jacobian. Under the coordinate change the measure supplies D^2, so
`J_R dY dtau = D^3 J_cyl dt_E dphi`. Consequently the independent cylinder
comparison `2 sum(source_grid_weights/Omega_R^3)` is correct: source_grid
already contains Omega_cyl^3 and the angular normalization. Its factor two
accounts for bra and ket in the integrated comparison, not an extra factor
in the pointwise source.

Reflection z -> 1/conj(z) gives q -> conj(q), the same D and profile.
Thus J_R(2pi-tau,Y)=J_R(tau,Y). Independent point checks of the inverse,
weight ratio and reflection agree to floating-point precision. The actual
annular source has both inner and outer boundaries; global angular support
bounds alone do not resolve their intersections at each Y.

For `Q_unit=:OO:/sqrt(2)` and the paper's `O^(2)=:OO:`, matching the
action insertion requires `j_paper,action=j_unit/sqrt(2)`. This conversion
is separate from the sign convention. At this order, an equivalent
plus-tangent paper source is `j_paper,tangent=-j_unit/sqrt(2)`.
No additional sqrt(2) belongs in the scalar coordinate transformation.
Leading dimension-three weights do not settle order-G operator mixing,
source renormalization, or the remaining matter/exchange ledger.

## Kernel and Action Sign

For 0<tau<2pi, using modular time u to avoid confusion with source radius s,

```text
W_tau(u) = 1/[4 sinh^2((u+i tau)/2)],
integral_R W_tau(u) du = [-coth((u+i tau)/2)/2]_-infinity^infinity = -1,
integral_R exp(i omega u) W_tau(u) du
  = -2 pi omega exp(omega tau)/expm1(2 pi omega),
Fourier(0,tau) = -1.
```

The stated Fourier formula uses **exp(+i omega u)**. Independent adaptive
integrals on [-40,40] for the nine prescribed (tau,omega) pairs agree with
the formula within 1.7e-15 absolute. This is a bounded scalar check, not a
bulk computation. Reflection and conjugation imply real, even m(u,Y).

For action +lambda J Q and normalized states, the insertion must be
centered: delta_rho=-integral J rho_0 (Q_E-<Q_E>). Equivalently include the
normalization term explicitly. With K=-log(rho), delta_K=-Dlog(rho)[delta_rho].
Hence the operator part is `delta_K=-integral m Q_u`, with its appropriate
identity subtraction if Q was not already centered. A commuting centered
Q gives delta_K=+Q integral J, since integral m=-integral J. This elementary
check fixes the sign without interpreting an OCR discrepancy as a paper error.
Equations 4.3/4.9 can be used with the plus-tangent source convention, while
4.2 supplies the action convention; the conversion must be explicit.

The script correctly centers its three-state insertion. For k_i=-log p_i,
omega_ij=(k_i-k_j)/(2pi), the saved tangent is
`-p_i Q_ij integral J exp(omega_ij tau)`. Reflection makes it Hermitian.
Multiplication by the logarithm divided difference reproduces the saved
delta_K to 8.7e-19 absolute. The spectral and Frechet routes agree at
roundoff; reversing the sign gives relative error exactly 2.

Independently recomputed `-Tr(delta_rho delta_K)=1.09589083350634e-5` and
the lambda-squared coefficient `5.4794541675317e-6`. The paper's second
derivative is twice that coefficient. Matrix-log errors at .002 and .001
are about 7.07e-11 and 7.16e-11: already roundoff-sensitive, not evidence
of further derivative convergence. The affine matrices used in this test
are a local derivative device, not the actual Euclidean-source state family.

## Saved Numerical Controls and Gaps

- All 15 source rows were inspected. Relative 80/128 changes at (Y,u)=(0,6)
  and (0,12) are 1.02349408827e-5 and 1.05284070777e-5, exceeding 1e-5.
  Retain both failures; their small absolute size does not waive the gate.
- Fine transformed source mass is .01159042534566736, versus cylinder
  .011590424745780148: relative discrepancy 5.1757138e-8. The Y-rule
  128/192 change is 5.8412538e-7. This integrated comparison does not bound
  every fixed-Y source integral; tau order is held at 128 on that route.
- Fine sum-rule residuals are at most 1.3270965e-14. Interior, exact tails
  and source mass share the same tau quadrature. This tests the u integral
  and tail identity for that discrete source, not continuum tau accuracy.
- The fine direct Fourier check has maximum relative error 3.1450585e-11.
  Coarse order-256 failures remain recorded; the prospective gate applies
  to order 384. The analytic tail bound does not include quadrature error.
- Saved m(12,Y) is nonzero: approximately -1.25485e-8, -2.43992e-8 and
  -2.71266e-9 at Y=0,.3,.8. Noncompact modular support is not a compact
  Lorentzian bump. No uniform-in-Y convergence follows from three samples.
- The matrix spectral comparison shares the fixed source rule; it tests
  sign and finite-dimensional algebra, not independent source refinement.
  The source tests use absolute reflection tolerances, appropriate here but
  not a relative accuracy guarantee arbitrarily close to support boundaries.

## Panel Followup and Contour Scope

The proposed level-circle equation is correct. For fixed Y and |z|=r,

```text
(1-r^2)[(a^2+1)cosh(Y)-(a^2-1)cos(tau)]
  + 2a(1+r^2)sin(tau) = 0.
```

It follows directly from |B-qA|^2=r^2|qB-A|^2. Independent mapped-point
checks on both reflected annuli leave residuals below 4.5e-16. Use
`r=exp(+/-(.5+s_level))`, including s_level=0,2. Sort distinct roots modulo
2pi, handle tangent/no-intersection cases, and classify each intervening
panel using the actual inverse-map profile rather than alternating assumed
support. Internal profile-level panels can resolve the smooth bump without
changing its physics. Verify roots against |z|, account for reflected
duplicates, and refine quadrature within this fixed geometry independently.
The implemented followup is assessed separately below.

For positive J, the absolute scalar tail is bounded by
`integral_|u|>L |m(u,Y)| du <= 2 integral J(tau,Y)dtau/(exp(L)-1)`.
The inequality uses |1-exp(-|u|+/-i tau)|>=1-exp(-|u|).
The mathematical bound involves the exact source mass; the report inserts
a numerical mass. It is not a certified bound including its source error.
Most importantly it does not bound m times a growing bulk tensor or its
derivatives, nor justify exchanging the RT/horizon and infinite-time limits.
Equations 4.50-4.52 explicitly retain vertical contours besides the pole;
the scalar exponential tail gives no license to discard these QES terms.

This audit uses the actual reflected Euclidean preparation, not a pure
primary-state surrogate or an affine reduced-state ansatz. The complete
Euclidean construction may prepare a global pure vector, while its reduced
state and source dependence are different objects. Neither the matrix test
nor the bare modular weight identifies the competing state families, yields
entropy, proves a causal regulator limit, or closes the original bulk task.

## Implemented Panel Followup

Reviewed `scripts/holographic_bulk_modular_panels.py`, its prospective
protocol, three tests and the complete saved panel report. Independently
ran the three focused tests: all pass. No source-integration production or
full replay was rerun. Checked rule construction at order 8 only, without
evaluating modular integrals, and reconstructed saved arithmetic directly.

Report: `data/derived/holographic-bulk-modular-panels-v1/report.json`.
SHA256: `8d1a181a12e185293f3376df4eeadd66d690b99b66de874de3cdf5e10904d6fe`.
All five recorded provenance entries match, including the unchanged original
report. The parent now reports the panel full replay terminal and matching
all 5/5 gates. This review independently checks saved arithmetic and bounded
geometry controls, not another full production replay.

### Geometry and Quadrature

`level_roots` rewrites the level equation as

```text
c cos(tau) + b sin(tau) = h,
c=(1-r^2)(a^2-1), b=-2a(1+r^2),
h=(1-r^2)(1+a^2)cosh(Y), r=exp(-.5-level).
```

Its phase plus/minus arccos solutions therefore have the correct signs.
Reflection supplies the exterior annulus: no separate exterior-radius
quadratic is required. The no-intersection return is appropriate when
|h| exceeds hypot(c,b); arccos clipping handles roundoff within the retained
branch. The sampled geometry is not a test of accuracy arbitrarily near a
tangency or for unbounded Y. Exact floating-point `set` deduplication is
sufficient on these samples, not a general near-coincident-root guarantee.

All 18 saved ket roots were independently mapped back to |z|. Maximum
absolute radial error is 7.6327833e-16. At reflected roots the dimensionless
reciprocal-radius product differs from one by at most 9.11e-15. The numbers
of ket roots for levels (0,.5,1,1.5,2) are respectively

```text
Y=0:   (2,2,2,2,2)
Y=.3:  (2,2,2,0,0)
Y=.8:  (2,0,0,0,0)
Y=2:   (0,0,0,0,0).
```

Rules retain the entire [0,2pi] circle, including empty source regions;
the original inverse-map source mask decides support at quadrature nodes.
Thus there is no alternating-support assumption or omitted angular piece.
Independent order-8 rule checks at all four Y values find positive weights
and total weight 2pi within 3.6e-15. The pole endpoints are excluded by the
Gauss nodes. The physical source, reflection, kernel and thresholds are
unchanged; only the integration partition is new.

### Saved Numerical Assessment

Every saved 20/32 relative difference and every original-to-panel change
was independently reconstructed from the complex row values. The maximum
20/32 change is 1.21278256024e-7 at (Y,u)=(.8,12), below 1e-5.
At the originally failing (0,6) and (0,12) samples the new refinements are
5.6383364e-11 and 5.7466065e-11. Their fine values are
-5.118114314974579e-6 and -1.2548442049912663e-8, respectively.
Relative changes from the original order-128 values are 8.3976394e-6 and
8.4859935e-6. This supports underresolution of the original global angular
panels, not a sign correction or change of source.

The maximum saved alternative-partition difference is 1.4108246e-11 at
(0,12). It is a genuinely changed partition at Y=0 and .3. At Y=.8 none
of the additional .5 or 1.5 levels intersects the fixed-Y circle, so dense
and sparse partitions are identical. All five zero differences there are
structural, not independent partition-convergence evidence. The direct
20/32 refinement remains nonzero and passes. This limits the interpretation
of that gate, without changing its recorded prospective outcome. A future
claim of independent partition control at every Y would need a genuinely
different partition there, not a stronger description of these zeros.

The report saves alternative-partition errors but not alternative complex
weights. Their arithmetic cannot be reconstructed solely from saved values;
the formula and partition construction were inspected, and full replay is
the parent's separate check. The same applies to the saved evenness errors,
whose negative-u weights are not separately persisted. Saved fine imaginary
parts give maximum relative reality error 1.3560774e-15; the reported maximum
evenness error is 2.7121549e-15, consistent with conjugation of the kernel.

Independently reconstructed all three sum-rule residuals: maximum
1.3492256e-14. The new source masses at Y=0,.3,.8 are respectively
.007058622257745772, .009456832546623405 and .000908038232827583.
The exact-tail sum rule still shares the same finite tau rule on both
sides: it is not another independent continuum-source accuracy estimate.
The unchanged original Fourier and matrix-sign checks retain their original
scope and are not silently recomputed or upgraded by this followup.

Decision: accept the separate panel calculation as controlled finite sampled
bare modular smearing, subject to the stated coverage qualifications and
with parent-reported terminal full replay. Preserve the original failed
9/10 batch. No uniform-in-Y
bound, interacting state equivalence, full modular bulk contraction, QES
contour removal, entropy result or completion of the original objective
follows from the 5/5 panel gates.

## Analytic Actual-Source Interior Bridge

Read the existing `holographic_bulk_causal_argument_20261004.md` separately
from the finite numerical panel results. Its scalar distributional identity
does extend to this actual smooth source at a fixed interior point. This
is an analytic consequence of that particular continued kernel, not a new
numerical production result or an identity for the original inverse.

Let x=(t,r,Y), r>1, and label the source position Yb. Set

```text
A=2r cosh(Y-Yb), B=2sqrt(r^2-1),
D(u)=A-B cosh(t-u),
f_E(x;tau,Yb)=[A-B cos(tau-i t)]^-3,
C_f(x;u,Yb)=pi sign(t-u) delta''(D(u)).
```

The two roots are `u=t +/- acosh(A/B)`. If the source obeys |Yb|<=M,
where M=1.11270981588 is the established spatial support bound, then

```text
|u| <= |t| + acosh(r cosh(|Y|+M)/sqrt(r^2-1)),
|partial_u D| at either root = sqrt(A^2-B^2)
  = 2sqrt(1+r^2 sinh^2(Y-Yb)) >= 2.
```

They remain separated from u=t at each fixed r. The bounds hold uniformly
over the source and over any sufficiently small compact neighborhood of x
staying inside r>1. Thus this is a smoothly parameterized finite-order
distribution with uniformly compact u support there. Pair it with W_tau
using a common smooth compact cutoff equal to one near both root branches.
The result does not depend on that auxiliary cutoff. The strict source
gap from tau=0,2pi makes W_tau and its required derivatives uniformly
smooth on that compact set. This supplies the distributional justification
for source integration and differentiation; ordinary absolute-integral
Fubini for delta'' is neither needed nor being asserted.

The existing root calculation gives, with the stated Wightman ordering,

```text
<C_f(x;.,Yb),W_tau> = 2pi partial_t f_E(x;tau,Yb),
F(x) = integral dYb dtau J_R(tau,Yb) f_E(x;tau,Yb),
q_mod(x) = integral dYb dtau J_R(tau,Yb) <C_f,W_tau>
         = 2pi partial_t F(x).
```

Equivalently one may pair C_f with m(u,Yb) first using the same compact
cutoff. Both reflected source copies and their conformal weights are
retained. The identity is exact for the specified continuum source and
particular scalar distribution; its validity does not rely on extrapolating
the three sampled Y values. Conversely, it does not upgrade the finite
panel accuracy to a uniform numerical error bound on that continuum integral.

For `H_ab= nabla_a nabla_b-g_ab` acting on scalars, the Killing vector
`xi=2pi partial_t` obeys `H(Lie_xi F)=Lie_xi(HF)`. The source integral and
the full covariant Hessian may be interchanged on the same compact interior
neighborhood. The Hessian includes the continued time indices and connection;
this is not scalar continuation with unchanged tensor components by fiat.
For unit Q, define k=3G/sqrt(2). Conditional on the continued response being
the intended mixed commutator, the explicit sign chain is

```text
C_hQ^continued = k H C_f,    C_hQ = i<[h,Q]>,
delta_K = -integral dYb du m(u,Yb) Q(u,Yb) + identity term,
h_prep = -k H F,
i<[h,delta_K]> = -k H q_mod
               = -k H(2pi partial_t F)
               = Lie_xi h_prep.
```

The identity normalization term commutes with h. Reversing the commutator
order reverses the displayed sign. The source coefficient conversion to
the paper's non-unit composite remains the independent 1/sqrt(2) conversion
given above. No extra source-insertion minus sign belongs in C_hQ itself.

This proves a source dictionary for a particular scalar/metric continuation
in the interior. Identifying it with a canonical interacting metric
commutator or the full continued covariant inverse still requires the
missing operator, projector, constraint and boundary arguments. In
particular the earlier nonzero continued projector obstruction is not
annihilated by merely naming this particular solution a response. Neither
the fixed-positive-regulator compact slab nor its posthoc composition is
silently promoted to the distributional identity used here.

As r approaches 1 from above, the displayed root bound diverges. There is
no common compact u cutoff for that limit; tensor derivatives and the
limits of bulk integration require new control. Scalar exponential tails
do not supply it. Consequently this bridge does not remove the vertical
contours in the paper's equations 4.50-4.52, establish a QES charge, or
evaluate the original inverse/operator identity. The distinct physical
state families, full entropy calculation and original objective remain open.

## Final Disposition

Read `holographic_bulk_modular_source_results_20261009.md` after both parent
replays reached terminal status. No new blocking discrepancy was found.
The draft correctly retains action/tangent signs, unit-composite conversion,
the second-derivative factor two, original failures, the degenerate Y=.8
partition check and the conditional interior bridge. Its quoted agreement
with the old global fine rule at Y=.8 is supported by the saved rows:
maximum relative difference 4.52073855e-10, below the stated 4.53e-10.
This is useful different-rule evidence at those samples, not a uniform bound.

The parent reports all 32 focused tests passing (7 new, 16 state and 9 cap)
and both complete replays matching: original 9/10, exit 1; panels 5/5,
exit 0. This reviewer independently ran the three panel tests, checked all
13 immediate provenance entries across the two reports, and performed the
bounded algebra and saved-value checks described above. No full-suite or
production rerun is attributed to this review. Old reports remain untouched.

Accept this batch as bounded source/convention progress, not complete
numerical or physical closure. In particular, the near-roundoff sum rule
is an identity check using a shared finite source quadrature, and the
finite matrix test remains a convention check. The separate analytic
interior identity has the distributional justification stated above.
Independently matching its F to the frozen prepared scalar, then establishing
the physical constraint, endpoint and boundary data of the mixed response,
are appropriate next tasks. Neither is assumed complete by this disposition.
