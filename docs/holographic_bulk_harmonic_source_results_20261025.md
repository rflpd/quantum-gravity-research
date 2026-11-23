# Harmonic source and cut construction: interval6 results

2026-10-25. PROGRESS in the same bounded analytic construction. The
complete Euclidean kernel is now explicit in reusable scalar/vector
pieces; its ordered source and local cut terms have fixed coefficients.
The full original selected mixed E/L residual remains uncomputed.
This is mathematical work within the fixed scalar-AdS3 model, not
evidence for a new theory of gravity or a new entropy coefficient.

## Accepted kernel assembly and the real-time qualification

The [full resolvent](holographic_bulk_harmonic_resolvent_candidate_20261025.md)
and [scalar cancellation](holographic_bulk_harmonic_scalar_cancellation_20261025.md)
give the unrestricted complete-H3 identity

```text
D_H=P D_L P^dagger+2kappa R A_v^-2 R^dagger
 =4kappa U_TT+2kappa R A_v^-2 P_T R^dagger
       +6kappa S_s G0 G3 G4 S_s^dagger-(8kappa/3)gG4 tr.
```

Here A_v=-Box_vector+2, P is the harmonic gauge projection,
S_s=Hess-g Box/3, and Gm=(-Box_scalar+m)^-1. The scalar square cancels
only after its longitudinal-vector contribution is included. The
[completed internal review](holographic_bulk_harmonic_resolvent_review_20261025.md)
accepts this as a bounded L2-to-H2 identity, supplies the nearby-mass
vector family, and checks the fixed coefficients and Ward identity.
The already established response bound remains 2|kappa|; it is reused.

The remaining transverse vector square needs the derivative of the
FULL transverse resolvent. In terms of a Proca kernel with a=mu+2,

```text
C_T,mu=C_Proca,a-a^-1 d C0 delta,
-partial_mu C_T,mu=-partial_a C_Proca,a-a^-2 d C0 delta.
```

Dropping the massless-projector subtraction would leave a spurious
piece in the continued tensor sum. Its causal massless contribution
cancels the corresponding scalar-derived term; retarded/Euclidean
contact terms must be retained before taking that cancellation.
This correction is in the review, not an alteration of old fixed-mass
scripts or an additional physical massless field.

The [vacuum candidate](holographic_bulk_harmonic_vacuum_candidate_20261025.md)
uses one Euclidean analytic branch for the corrected full TT bitensor,
scalar functions and vector family, including reflected fronts and
time-index transport. The review establishes local parameter bounds
for vector modes and gives the precise conditions for local interior
causal identification. The local full symmetric jump is
4kappa(I_sym-g tensor g)delta_Sigma, not a TT projector. Establishing
the whole reflecting tensor domain after boundary reflections and the
original noncompact source/RT limits remains necessary. A local jump
or a symbolic retarded TT inverse does not establish that global result.

Three versioned primary papers and their retrieval hashes are saved.
The [literature comparison](holographic_bulk_harmonic_literature_check_20261025.md)
checks the gauge dictionary and ghost Ward normalization against Moga
and Skenderis, and the trace mass against Li. The scalar-cancellation
note checks the precise Faizal specialization. These give prior-work
context and equation checks, not originality or a physical-cut proof.

## Actual ordered source, initial charge and gluing

The [ordered-row review](holographic_bulk_ordered_geodesic_row_review_20261025.md)
derives both geodesic endpoint variations as three-insertion transfer
kernels. It fixes the metric position along the preparation path,
allowed time orderings and crossings, chart derivatives, ordering
contacts and normalized modular derivative. Moving the path metric
to an endpoint angle would change this source.

The [source Ward review](holographic_bulk_ordered_source_ward_review_20261025.md)
combines those rows with the two oriented imaginary branches and the
real trunk. The final endpoint charge cancels, leaving the actual
initial matter charge, lateral flux and explicitly defined regulator
and interface defects. Its initial charge uses the original two-angle
Wick product, not a product of scalar commutators. The ordered source's
gap from RT does not eliminate this charge or its induced field.

The finite source-dependent interface is also specified: conditional
Gaussian integration retains both the squared conditional mean and
conditional covariance of Q_c, with fixed C0. Its gluing insertion
is delta I_Gamma+G_after I_Gamma-I_Gamma G_before. This is a concrete
functional of the original source and interface, not an assumed zero
or adjustable edge constant. A full trace basis variation can cancel
the root charge only if that variation belongs to the actual physical
right/edge trace. It cannot be invoked while holding that trace fixed.

The [initial constraint calculation](holographic_bulk_initial_ward_constraint_match_20261025.md)
identifies a useful component: with the matched causal vector jump,
the root -q delta_Sigma produces F_root=0 and normal derivative
2kappa q on the cut. Since n^a(D F_root)_ab=kappa q_b, its coefficient
matches the original energy and momentum constraints without fitting.
The actual full-leg constraint defect still contains E_H R and the
remaining gauge functional. Its original contour and boundary
qualifications must be retained; an initial match alone is not the
full sourced Einstein equation.

The independent challenge accepts this root coefficient and supplies
the exact finite-jump correction: kappa(J_Lambda-I)q and a tangential
term if the regulated equal-time vector kernel is nonzero. These are
now explicit in I9. A quadratic source is not automatically in the
finite projector's range. The common-contour weak remainder I10 keeps
the lateral, basis, interface and kernel defects.

The regulator derivative matters even at finite size. For a filtered
Euclidean covariance exp(-aK)K^-1, differentiating it integrates two
heat times over u,v>=0 and u+v>=a. Substituting -G_a delta K G_a instead
uses the wrong domain u,v>=a. This analytic example fixes what must
be varied; it introduces no new source heat scale or regulator program.

## Fixed surface terms and a rejected finite-face shortcut

The [action/join review](holographic_bulk_harmonic_join_review_20261025.md)
derives three distinct forms and their exact improvements:

```text
Omega_H,cov,r=Omega_min,r+integral_boundary_r Upsilon,
Omega_action,H,r=Omega_min,r
                   +integral_boundary_r(Upsilon-B_Sigma)+Omega_J.
```

The area/boost coefficient is 1/kappa, with explicit oriented metric
components and a Euclidean sewing reference. Artificially splitting
a smooth cap cannot leave an extra area weight. Adding a joint to
the covariant form while omitting the face conversion double counts
part of the cut. A normal boost can carry a charge even when its
vector vanishes at RT.

There is a definite negative result for a tempting implementation:
induced-metric Dirichlet plus F=0 admits a decaying homogeneous mode
at arbitrarily high tangential frequency. It therefore fails the
ordinary strong-ellipticity boundary-symbol test. This is a known
gravity boundary obstruction, recovered here for the proposed face
prescription; it is not new physics or rejection of the full harmonic
candidate. Transparent transmission of one globally selected domain
keeps the shared metric, scalar, ghost, embedding and frame data.
The physical edge measure and full global domain remain to be supplied.

## Exact remaining selected residual

The [original cut assignment](holographic_bulk_original_source_cut_assignment_20261025.md)
puts these terms into the actual original cap/fold source slots. For
the covariant EH cut, with a whole-slice defect retained explicitly,

```text
Xi_Sigma=D0-Omega_min,Sigma(M0,R0),
Delta_bare=Xi_Sigma+Omega_min,complement(M0,R0)
                 +Omega_gf,r(M0,R0)-integral_boundary_r Upsilon(M0,R0),
Res_EL=Delta_bare+d_add-Omega(deltaM,R0)-Omega(M0,deltaR)
                                      -Omega(deltaM,deltaR).
```

The RT contraction has the fixed -1/(8kappa) half-vertex coefficient.
For actual spacetime segments the action polarization converts the
bare remainder by +integral B_Sigma-Omega_J; one must not add both
versions. The source Ward charge and the lateral/regulator/interface
functional specify the next constraint/gluing calculation. They have
not been evaluated to zero, nor has a nonzero full residual been proved.

NEXT: identify the full continued reflecting domain and carry the
original ordered source's root/lateral/interface functional through
the same physical constraint and transmission map. Fix the remaining
Cauchy/RT data and E/L placement, then evaluate or prove the selected
residual with common source/contour limits. Keep the paper's stress-
volume and surface terms, source references, matter and counterterms
once. Do not infer a missing bulk coefficient from its boundary target.

No new numerical source campaign, dataset scan, fitted parameter,
dense/exterior run or repetition of passed banks was used. The
checks were analytic and small exact symbolic calculations. This is
internal multi-agent review, not external peer review or a novelty
assessment. All four review records and supplements were read in full;
the three reviewers completed and were closed. All command handles
are terminal. The full application goal remains ACTIVE and incomplete.

Continue the SAME eight-hour allocation using the
[active interval log](holographic_bulk_physical_cycle_log_20261024.md).
The new [integrity receipt](../data/derived/holographic-bulk-harmonic-source-audit-20261025/report-v1.json)
freezes the completed notes, versioned sources and handoff snapshots,
and checks the prior receipt. It tests documentary integrity only.
