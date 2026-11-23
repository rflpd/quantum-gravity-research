# Entry assessment: selected exchange before the cut-state construction

2026-10-25. Parent derivation under the separately logged sixty-minute
entry ceiling. This is not an independently reviewed new continuum
result. It uses already reviewed Euclidean source/operator bounds and
adds a graph-specific contraction test and cutoff estimate. The full
physical cut coefficient and Res_EL remain uncomputed.

## 1. What the original problem actually specifies

The primary [Modular Witten Diagrams and Quantum Extremality](https://arxiv.org/abs/2512.11754v2)
was checked against its current arXiv record on October25: v2, April14
2026, remains the listed latest version. The local authoritative text is
[the archived paper](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt).
Section1.1 specifies a semiclassical mean geometry and quantum scalar
state. Sections4.2--4.3 define the selected exchange by a global bulk
replica/SK functional. They do not construct a positive density operator
on all components of a gauge-fixed metric or a standalone gravitational
right Hilbert factor. Equation4.68 retains the stress volume; the
remaining matter cancellation is explicitly left uncomputed.

This matters for our strategy: a full interacting right-factor
construction is one sufficient route, not an additional obligation
imposed by the selected-diagram goal. The original boundary replica
restriction still fixes which bulk calculation is required. Replacing
it by an arbitrary edge state or by a gravitational marginal is invalid.

The [replica review](holographic_bulk_replica_right_sewing_review_20261025.md)
RS2/RS9/RS10 already specifies how a full admitted global kernel induces
sewing. The [constraint review](holographic_bulk_canonical_constraint_reduction_review_20261025.md)
CR19--23 supplies its constraint Poisson/conormal block. These do not
yet implement the full independently varied E/X/P_b/P_c physical
matching. TP3 is a transformation law for that kernel, not its value.

## 2. The selected numerator does not contain a primitive stress loop

At fixed common regulator keep independent metric histories on the
original sewn contour C. The normalized conditional scalar mean is

```text
q_b[h]=<Q_b[h]>_(phi,h),
Q_b=(ell_b1 phi ell_b2 phi-C0_b)/sqrt(2),
Gamma_b[h]=delta_h q_b|0
 =[(delta ell_b1) G ell_b2^T+ell_b1 G(delta ell_b2)^T
                      -ell_b1 G(delta K_phi)G ell_b2^T]/sqrt(2).
                                                               (SE1)
```

Both endpoints and the independently ordered metric point on a
geodesic row are retained. The notation includes their actual
integrations at fixed center b, before integrating dJ(b). G is the
same-contour scalar covariance. C0 is the fixed original reference,
whose metric derivative is zero, rather than a re-normal-ordering at h.

Differentiating the SINGLE normalized joint functional gives the
conditional-cumulant identity JR4. At first exchange order its
within-pair connected contribution is

```text
C_C^(bb|cc)=Gamma_b D_C Gamma_c,                         (SE2)
Gamma_b[h]=<K_full,b,h>/2,
K_full,b=K_bulk,b-P_b.
```

D_C has the contour's original sewing; it is not a one-sheet covariance
inserted before replica continuation. The scalar determinant and joint
normalization remain in the parent functional. For the SE2 component,
their corrections to the free metric covariance enter beyond this
first exchange order, about the fixed renormalized vacuum background.
Other conditional cumulants contribute other same-order diagrams.
They are not set to zero by SE2.

The relative coefficients are already fixed by SE1:

```text
4 C_C^(bb|cc)=K_bulk,b D_C K_bulk,c-P_b D_C K_bulk,c
                         -K_bulk,b D_C P_c+P_b D_C P_c. (SE2a)
```

These are not the enumeration's unweighted counts. For regular/excess
bulk rows B_b^R and B_c^X, the corresponding origin-tagged sums are
`4 T_(E;X)=(B_b^R-P_b)D_C B_c^X` and
`4 T_(E;P_c)=-(B_b^R-P_b)D_C P_c`, at this finite functional level.
The latter's separate continuum limit remains unproved.

Why a generic stress two-point divergence is not automatically present
in SE2 can be checked without assuming its eventual continuum limit.
In the original covariant action, both scalar legs of source b close
onto its own linear metric response; source c closes separately. Only
one metric line connects the two components. There is no scalar line
between the two bulk stress vertices in this sector. At a direct
geodesic source row the scalar expectation is the corresponding
derivative of the two smeared endpoint covariance, not a stress loop.

The [prospective protocol](holographic_bulk_selected_tree_entry_protocol_20261025.md)
and [enumerator](../scripts/holographic_bulk_selected_exchange_topology.py)
retain the scalar-graviton cubic/seagull, pure metric and ghost vertices
of the minimal action at this order. They test connectedness after
normalization and then the two separate scalar source components.
Only bulk/bulk, row/bulk, bulk/row and row/row survive. Connected
seagull and stress-bridge graphs remain in the unselected sector;
the adverse controls explicitly require them to exist.

This is an origin-label statement BEFORE constraints or a canonical
basis change. A local quartic vertex generated by eliminating a metric
constraint, or a BCH/interface contact, can carry the same original
bb|cc label. It cannot be thrown away because its reduced drawing
looks different. Independent finite scalar interactions or composite
counterterms belong to their declared full ledger and are not silently
included or excluded by this minimal-action enumeration.

The four structures are not all the isolated real spine. In particular,
the c source-row structures carry P_c. Preserve the finite identity
`T_(E,X+P_c)=T_(E,X)+T_(E,P_c)` before identifying limits. One cannot
assign a row to X merely because its metric contraction reaches X.

## 3. An explicit Euclidean coefficient with the actual finite source

The background is complete Euclidean H3, with the same normalizable
scalar, fixed radial/heat/cap preparation and full center measure.
The [source-domain review](holographic_bulk_finite_regulator_tt_domain_review_20261015.md)
proves the full completed tensors are in L2, including the noncompact
bulk tail and preparation row. It uses the actual C2 radial profile,
not an assumed infinitely smooth cutoff. The preparation row and bulk
stress estimates there separately control their L2 norms.

Use the FULL admitted harmonic inverse from
[H5](holographic_bulk_cut_reduction_review_20261025.md), not its charged
on-shell projection. On symmetric tensors set

```text
S=1-(g tr)/2,          S^-1=1-g tr,
P=-Box-2+2g tr,        D_H=4 kappa P^-1 S^-1,
P|tracefree=-Box-2>=1, P(g f)=g(-Box+4)f,
||D_H||_(L2->L2)<=4 |kappa|.                           (SE3)
```

The bounds follow from the already reviewed tracefree coercivity and
scalar Friedrichs realizations. Trace and tracefree blocks are
orthogonal and S commutes with P. The negative conformal block is kept;
D_H is a contour Gaussian inverse, not a positive classical measure.

For given actual origin-tagged rows K_b^E,K_c^X in this domain define
the Euclidean auxiliary pairing

```text
C_H,E/X=(1/4)<K_b^E,D_H K_c^X>_bilinear,
|C_H,E/X|<=|kappa| ||K_b^E||_2 ||K_c^X||_2.             (SE4)
```

The pairing is the original contour-bilinear one. A complex source bank
is not individually replaced by its real part or Hermitian norm;
Cauchy--Schwarz is used only for the absolute estimate. Source/action
signs and the one-half vertices are inherited from SE1, not adjusted
to the boundary result.

Bounded Euclidean windows on the bulk vertex preserve this L2 pairing,
even when their sharp limits are used without differentiating the
window. The complete b preparation remains in its own tag. A window
on an unintegrated derivative geodesic row must also transport the
derivative-of-window contacts. SE4 is not permission to discard those
contacts or to impose a new face condition. No trace theorem for a
pointwise field on RT follows from this estimate.

There is a direct common spectral regulator. Let
`Pi_L=1_[1,L](P)` and `D_H,L=Pi_L D_H Pi_L`. Then

```text
||D_H-D_H,L||<=8 |kappa|/L,
|C_H,E/X-C_H,E/X,L|
 <=2 |kappa| ||K_b^E||_2 ||K_c^X||_2 /L.               (SE5)
```

Proof: on the omitted spectral subspace P^-1 has norm at most 1/L;
S^-1 has norm two. Multiply by 4|kappa| and by the two vertex factor
1/4. This is an analytic bound, not a quadrature error estimate.
For L2-convergent actual source approximations K_b,L,K_c,L, the extra
error is bounded by

```text
|kappa| [||K_b-K_b,L||_2 ||K_c||_2
                      +||K_b,L||_2 ||K_c-K_c,L||_2].   (SE6)
```

Finite original center measure and the established uniform center
bounds allow the same estimates after both dJ integrations. A
fixed-window exhaustion converging strongly in L2 is also admitted.
These estimates assemble the selected scalar contractions BEFORE
applying the full metric inverse. A divergent norm of an individual
cut-touching free-Fock stress ket does not invalidate SE4--6.

The local reason is consistent with this global operator estimate:
the full harmonic inverse is of elliptic order minus two in three
dimensions. Between these smeared completed rows its diagonal is
integrable; the primitive scalar stress-stress singularity is absent
by section2. There is no new independently chosen bulk coincidence
extension for this particular Euclidean pairing. This does NOT decide
boundary-local composite renormalization, Lorentzian products at a
moving cut, or the other Wick sectors of the full entropy problem.

## 4. What this does not establish at the physical cut

SE4 is a concrete auxiliary global Euclidean coefficient, not the
physical selected T2 coefficient. Several distinctions remain:

* The original replica propagator is D_alpha on the SAME replica
  geometry and source placement. RS5--8 describes its isometric
  transport only when the complete domain, rows, anchors and regulators
  are transported. SE5 at alpha=1 does not replace D_alpha by D_1.
* The paper continues first and then takes alpha->1. Real Euclidean
  cutoff convergence does not give a uniform bound across the moving
  scalar/metric branch cuts, nor the required modular-time tails.
* The finite source has two scalar endpoint angles and an independent
  path-metric angle. Its additional preparation term and source-root
  contacts remain. It is not the paper's local single-angle operator.
* Cutting a global harmonic inverse produces its own action conormal
  and gauge/constraint contacts. To obtain the original physical
  symplectic pairing, its source-labelled continuation must match the
  EH/GHY/frame/RT prescription. Neither SE3 nor the graph selector
  proves that match.

Equivalently, in the positive-cut formulation the concrete missing
object remains the ORIGINAL independently transported matching kernel
`G_Gamma,XR^phys` (and its mixed/source derivatives). The normalized
defect TP15--17 cannot be evaluated simply by defining this kernel
to equal `U_X^dagger U_R`. That would assume the desired identification.
The original global replica prescription fixes it in principle; no
new user-selected edge state or free coefficient is missing.

The full joint contact extension is also not supplied. Section2
narrows that issue: the stress-stress extension cannot be invoked as
an automatic obstruction to the selected Euclidean paired graph.
Any additional extension needed after the specified continuation must
be attached to an actual surviving, labelled distribution. Its need
cannot be inferred solely from an unprojected primitive response.

## 5. Gate decision

The complete physical matching/combined-limit entry criterion is NOT
PASSED. No actual-source Res_EL value or physical equality follows.
This is a calculational gap, not a proved impossibility or an absent
choice that must be asked of the user. Stop this entry assessment
without opening a new allocation or numerical production programme.

There is nevertheless a concrete change to the next decision. The
global selected Euclidean pairing has a direct, source-saturated
cutoff estimate SE5--6, and the diagram audit excludes an irrelevant
primitive stress loop from that sector. The remaining discrimination
is the labelled analytic continuation and physical conormal/RT match.
A full interacting right-Fock analyticity construction is unnecessary
for establishing SE2 and should not be resumed as a prerequisite.

Before further sustained work, compare a direct original-action
continuation of SE2 with the published local-source calculation in
its own already-declared scheme. Use the existing state-dictionary
results to decide which equality can actually be tested. Re-running
old scalar norms, generic canonical identities, or the completed shape
number would not resolve this missing equality. The full goal's
published volume AND surface, matter ledger and unfitted comparison
remain active and incomplete.
