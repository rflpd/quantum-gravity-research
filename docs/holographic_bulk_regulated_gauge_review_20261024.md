**Independent regulated gauge review — 2026-10-24**

**Accept the fixed-regulator gauge identity and the bulk/preparation
compensation, including both signs, for the declared continuous source
and fixed-g0 geodesic prescription.** The additional source estimate is
valid: S_a belongs to the scalar Sobolev space H^3(H3),
v_a=-2 pi G grad S_a belongs to H^2, and Lie_v_a g belongs to H^1.
Distributional conservation then makes its full-space pairing with the
complete L2 source vanish. For this particular vector the original
geodesic functional also has a well-defined linear variation beyond
compact interior tests: its anchoring integrals and operator endpoints
can be checked explicitly.

Acceptance is for that declared first-variation problem. It does not extend
the geodesic functional to every Hilbert-space gauge vector, identify a
different source/reference prescription, or remove a finite cut's boundary
term. The two sector pairings are exactly opposite and may be nonzero;
their nonzero value for the particular integrated source has not been
proved or evaluated here.

The scope is only “The regulated gauge change and its preparation
compensation” in the
[new argument](holographic_bulk_regulated_coincidence_argument_20261024.md).
The [interior normal result](holographic_bulk_interior_normal_results_20261015.md),
[preparation-tail argument](holographic_bulk_preparation_tail_argument_20261015.md),
and [October 15 domain review](holographic_bulk_finite_regulator_tt_domain_review_20261015.md)
were read, including the domain review's distinction between a Hilbert
extension and a classical geodesic variation. The original
[independent normal-variation supplement](holographic_bulk_trace_domain_independent_review_20261015.md)
and normal-transport protocol supply the endpoint assumptions used below.
Polarized-source Taylor continuity, response bounds and reciprocity are
reserved for the other reviewer. No parent code was run. No point checks,
pairing production, external contact, or goal change was performed. Only
this review is written.

**1. Fixed-regulator regularity is sufficient, with the actual radial endpoints.**

All norms below are geometric Sobolev or L2 norms on complete H3 with
g=z^(-2)(dz^2+dX^2), not on a numerical torus. Fix positive heat and cap
widths, the declared normalized C2 radial profile, finite upper support
R_c, and a finite source measure on a compact set of centers. Keep the
heat/cap data and g0 fixed. Source labels a,b below label regulated fields;
tensor indices will be i,j.

For either leg of the fixed split, write q=P(z,D)f and L=sqrt(z)q, where
f is a heat-smoothed capped profile. The existing Dirichlet multiplier
estimates hold in every needed spatial Sobolev norm:

```text
q=O(z),                    q_z=O(1),
q_zz=-Delta_X q+N w' f,
q_zzz=-Delta_X q_z+N w'' f,  N=sqrt(2 pi).
```

The last equation is exactly the proposed P_zzz=p^2 P_z+Nw'' in Fourier
space. Its sign is correct. A C2 radial profile suffices for these third
derivatives; no unrestricted radial smoothness is assumed. Heat smoothing
supplies all spatial derivatives appearing in the equations.

Near zero, the ordinary radial derivatives of L through order three have
orders z^(3/2-j). In an orthonormal frame, each radial derivative brings a
factor z and the connection coefficients are bounded constants. Spatial
derivatives have at least as much decay. Consequently, for 0<=j<=3,

```text
||nabla^j L(z,.)||_infinity = O(z^(3/2)),
||nabla^j L(z,.)||_L2_X     = O(z^(3/2)).
```

Product estimates therefore give, for S_a=c integral J L_+ L_- with
c=-sqrt(2),

```text
||nabla^j S_a(z,.)||_L2_X = O(z^3),    0<=j<=3.
```

Its squared radial density is O(z^3) after multiplication by z^(-3).
The finite source measure permits integrating these estimates over
centers. This argument concerns each fixed regulated source, not the
Taylor expansion in the split handled by the other review.

The upper exterior cannot be dropped: L and S_a continue above R_c.
Using the already established Poisson tail

```text
qhat(z,k)=exp[-|k|(z-R_c)] qhat(R_c,k),
||partial^j q||_infinity=O(z^(-2-j)),
||partial^j q||_L2_X=O(z^(-1-j)),
```

one obtains, through three geometric derivatives,

```text
||nabla^j L||_infinity=O(z^(-3/2)),
||nabla^j L||_L2_X=O(z^(-1/2)),
||nabla^j S_a||_L2_X=O(z^(-2)).
```

The exterior squared radial density is O(z^(-7)). These estimates control
the full planar integral, including simultaneous large z and large |X|.
They do not identify the continuum k=0 value with a periodic constant mode.
Bounds on the remaining finite radial interval complete the proof that
S_a is in H^3(H3). Metric compatibility then gives

```text
v_a^flat=-2 pi G dS_a in H^2(T*H3),
h_gauge=Lie_v_a g=-4 pi G Hess S_a in H^1(Sym^2 T*H3).
```

“Compact radial support” must retain its established meaning here:
compact upper support for the weight, not deletion of the preparation
tail near z=0. The actual weight has finite nonzero w(0). At R_c its C2
zero extension and w(R_c)=w'(R_c)=0 are retained. The scalar leg and its
needed derivatives match across R_c, and all preparation moments vanish
there. No interface delta is generated in these equations. Constants in
all estimates depend on the fixed regulators.

**2. The Hilbert-core proof fixes the cancellation and its signs.**

Take the established source identities in the declared model,

```text
T_total,b=T_bulk,b+T_prep,b in L2,
div T_total,b=0,
D_b=div T_bulk,b=-div T_prep,b.
```

The last divergences are distributional identities on the open complete
bulk, with the original tail included. For the source legs at hand,

```text
D_b=(c/2) integral J (j_+ dL_-+j_- dL_+),
j_f=N z^(5/2) w' f.
```

This expression also verifies the domain needed for the individual
pairings: its orthonormal L2_X norm near zero is O(z^4) for bounded w',
so its squared radial density is O(z^5). It vanishes above R_c and has
finite spatial norms throughout the collar. Thus D_b is an L2 covector.
Collar support need not be compactly contained in H3; the lower-end
estimate, not such an assumption, proves integrability.

On complete H3, compact smooth vectors are dense in H^1. Choose v_n
approaching v_a in that norm. For each n, the definition of distributional
divergence gives

```text
<T_total,b,Lie_v_n g>=-2<div T_total,b,v_n^flat>=0.
```

The symmetric-gradient map H^1 -> L2 is continuous. Taking the limit
against the L2 tensor proves exactly

```text
<T_total,b,Lie_v_a g>=0.
```

No compact TT core, boundary falloff inferred from fixed g0 alone, or
pointwise vanishing flux on arbitrary exhaustion surfaces is used. In
fact S_a in H^2 would already suffice for this pairing proof; H^3 is the
additional estimate that places the gauge metric in the H^1 form domain.

Because each individual stress and D_b are L2, the same core passage
justifies integration by parts for both sectors. With the real L2
pairing and v_a^flat=-2 pi G dS_a,

```text
<T_bulk,b,Lie_v_a g> = -2<D_b,v_a^flat>
                    = +4 pi G <D_b,dS_a>,
<T_prep,b,Lie_v_a g> = +2<D_b,v_a^flat>
                    = -4 pi G <D_b,dS_a>.
```

Both are absolutely well-defined. In particular
|<D_b,dS_a>|<=||D_b||_2 ||dS_a||_2. With the canonical convention
delta I=-<T,h>/2, their linear metric-vertex contributions have signs
-2 pi G <D_b,dS_a> and +2 pi G <D_b,dS_a>, respectively.

This proves compensation without a numerical gauge-pair integral. It
does not prove <D_b,dS_a> is nonzero for every source or for a specific
center-integrated source: nonzero local divergence alone does not exclude
an integrated cancellation. The argument's wording “need not vanish
separately” is correct. A stronger assertion of a measured magnitude,
sign or nonzero value would need additional evidence.

The metric h_gauge is also a homogeneous Einstein variation in the weak
sense: approximate v_a in H^2 by compact smooth vectors, use
E[Lie_v_n g]=0, and pass through E:H^1 -> H^(-1). This is a statement
about the ungauge-fixed equation and form domain. It does not show that
adding h_gauge preserves the gauge condition or the H^2 operator domain
of a particular selected inverse.

**3. This particular noncompact variation satisfies the geodesic functional's domain.**

The Hilbert proof alone would not establish this. The original functional
uses the boundary-anchored geodesic coordinates defined by
|dr|_g^2=r^2, grad r.grad X^i=0, r/z->1, X^i->x^i, and

```text
O_w[g,phi]=N integral_0^R_c w(r) partial_r[r^(-1/2)phi(r,X)] dr.
```

For the actual smoothed legs the bounds above can be sharpened locally
to q=z A(X)+O(z^2) with controlled spatial derivatives. Hence
S_a=z^3 sigma_a(X)+O(z^4). Raising the index on dS_a gives

```text
v_a^z=O(z^4),              v_a^i=O(z^5),
v_a^z/z -> 0,              v_a^i -> 0.
```

For h=Lie_v_a g and H=z^2 h, this entails

```text
H_zz=2(partial_z v^z-v^z/z)=O(z^3),
H_zi=partial_z v^i+partial_i v^z=O(z^4),
partial_i H_zz=O(z^3).
```

The original anchoring integrals converge:

```text
delta r=(z/2) integral_0^z H_zz(s)/s ds,
delta X^i=integral_0^z [H_zi(s)
              -(z^2-s^2)partial_i H_zz(s)/(4s)] ds.
```

Substitution of the pure gauge expressions gives delta r=v^z and
delta X^i=v^i, with no homogeneous Cz radial term or boundary translation.
The condition v^z/z->0 is essential: v^z->0 alone would allow a change
of boundary representative. The present vector satisfies the stronger
condition and does not vary g0.

At fixed ambient scalar and fixed geodesic arguments, write psi=phi/sqrt(z).
The inverse embedding gives

```text
delta_g psi=-v^z(psi_z+psi/(2z))-v^i partial_i psi.
```

For the normalizable scalar domain used in the source contraction,
psi=O(z), psi_z=O(1), partial_i psi=O(z). Thus delta_g psi=O(z^4),
and the lower operator endpoint N w delta_g psi vanishes even though
w(0) is nonzero. The upper endpoint vanishes because w(R_c)=0 and the
variation is finite there. Therefore the original integration by parts
delta O_w=-N integral w' delta_g psi is valid for this vector.

The scalar functional-derivative endpoint also vanishes: under the joint
scalar pullback delta phi=Lie_v phi,
delta phi/sqrt(z)=O(z^4). Its contribution cancels delta_g psi with the
correct sign. Together with the recovered anchoring displacement, this
checks the source functional's infinitesimal covariance, not merely an
abstract null pairing.

The collar integral swaps and planar integrations by parts remain
justified after the stated source contraction. Radial factors have the
orders above; each preparation term contains a heat/cap profile or its
spatial derivative, while the propagated legs and v have the controlled
Sobolev bounds. Products are integrable in X. No large-z operator endpoint
is added because O_w has fixed upper support. For full-space stress
pairings, the exterior estimates and the Hilbert-core proof supply the
separate control at infinity.

Thus the known compact-test source vertex extends to this specific
noncompact direction as the first variation of the declared functional.
This does not assert a geodesic-coordinate construction for every H^1
metric, a nonlinear arbitrary-curvature extension, or equality for
non-normalizable scalar variations. The vector, though constructed from
a source, is held fixed at the background when taking this directional
variation; no variation of v_a is part of the first-order test.

**4. Source, reference and contact assumptions remain part of the statement.**

The matching to the preparation vertex retains the following data exactly:

- The heat operator and cap are defined using the fixed boundary g0;
  the source weights and measure are fixed in the anchored boundary
  coordinates. This boundary-trivial vector does not vary them.
- The radial profile, its normalization, the dr measure and integration
  limits are fixed in the geodesic coordinate. Transport back to bulk
  coordinates is already included in the inverse embedding. Freezing
  them instead on unrelated coordinate surfaces would be another
  variation problem.
- The reference is the declared c-number depending only on fixed g0 and
  fixed source data. Its variation is zero here. A reference involving
  bulk induced data, a moving wall or a different metric-dependent
  regulator has not been audited by this identity.
- The explicit preparation tail is kept all the way to z=0. In
  particular its nonzero lapse/shift vertex is not removed by setting
  H_zz or H_zi to zero before variation. The regulated physical trace
  still includes C_a/2+z^2 T_prep,zz; this gauge identity does not replace
  it by the homogeneous-leg trace formula.

At fixed regulators the external legs and tail tensors are ordinary
regular functions with the stated weak derivatives. Their divergence
identities hold across R_c without a missing interface contact. The
conformal boundary is not an interior delta source; its possible
functional endpoints were checked separately above. No new contact term
is required to make this particular smooth-source Ward pairing hold.

This conclusion is not a rule for discarding differentiated Green-function
contacts in another calculation. It neither evaluates line/self-energy
or seagull terms nor proves that tangential heat smoothing regularizes
every normal quantum composite product. The declared reference and
contact prescription for the source-contracted first variation are
retained. A full quantum Ward identity or an added finite metric-source
functional must include its own variations and contacts. Agreement of
off-background extensions on the unperturbed AdS operator does not make
those extensions uniquely equivalent.

**5. Finite cuts and wedges retain their boundary terms.**

For a smooth finite region Omega and outward normal n, define
A_Omega=integral_Omega D_b.dS_a. Direct integration by parts gives

```text
integral_Omega T_bulk,b:Lie_v_a g
 = +4 pi G A_Omega
   -4 pi G integral_boundary n_i T_bulk,b^{ij} partial_j S_a,

integral_Omega T_prep,b:Lie_v_a g
 = -4 pi G A_Omega
   -4 pi G integral_boundary n_i T_prep,b^{ij} partial_j S_a.
```

Both tensor indices are raised with g. The interior divergences cancel,
leaving

```text
integral_Omega T_total,b:Lie_v_a g
 =2 integral_boundary n_i T_total,b^{ij} (v_a)_j
 =-4 pi G integral_boundary n_i T_total,b^{ij} partial_j S_a.
```

The same identity applies on smooth faces of a piecewise smooth region
with the appropriate traces. Restricting a conserved source to a region
introduces a boundary distribution; the full-space core proof cannot
set it to zero. On a wedge, the cut is one of these faces, and v_a has
not been required to vanish there. Gravitational action and symplectic
surface or corner terms are additional terms of the observable, not
extra terms computed by this matter-stress divergence theorem. In
particular the sourced stress-volume term in the modular gauge identity
is not removed by this full-space cancellation. No surface charge or
entropy contribution is evaluated here.

**6. Relation to singular gauges, corrections and the remaining physical gate.**

The earlier unregulated gauge generator associated with F=f^3/(2 pi)
has norm 3|G|f^3, diverges at the insertion, and is outside the spaces
used above. Its nonzero bare stress boundary pairing is consistent with
the present zero *total full-space* pairing. The finite-regulator source
also includes the inhomogeneous scalar and explicit preparation terms
absent from the elementary Poisson-leg calculation. Compact-interior
agreement, if separately established, would not justify interchanging
these two problems under a full-space pairing.

For a regulator family, the Sobolev and source norms used here can diverge.
The equal-and-opposite sector integrals can then acquire divergent or
finite limiting boundary contributions. One cannot infer that their
separate limits vanish, or identify them with the earlier bare pairings,
without a common weak-limit calculation. In particular the exact zero
for every fixed regulator does not license omitting a preparation term
before taking its limit.

No coefficient correction is needed in the challenged gauge section.
The qualifications needed for its use are precise: use the actual
upper-compact C2 weight with its lower endpoint; distinguish the H^1
pairing argument from the separate geodesic-domain check; do not claim
an evaluated nonzero sector pairing; and do not extend form-domain gauge
invariance to a gauge-fixed inverse's operator domain or a cut observable.

The remaining physical gate for this result is to match the intended
source/reference prescription and the completed action in a single
regulated Ward identity, retaining the preparation vertex, source and
operator contacts, and all boundary/cut contributions. Any comparison
with the unregulated singular representative must then establish the
common weak limit and account for any surviving boundary defect. For
the original modular application the same matching must retain its
actual contour and surface data. The full-space cancellation proved here
does not supply that identification. Covariance/reciprocity is reserved
for the separate review; no entropy conclusion follows.

The accepted claims are finite: S_a in H^3; v_a in H^2 and its gauge
metric in H^1; the zero total full-space pairing by a compact vector
core; the signed bulk/preparation compensation; and the admissibility
of this particular first variation of the declared geodesic functional
with the stated endpoints and source/reference data. Parent bounded
point checks, whether passing or not, are not gauge-pair production or
a proof of these global statements. No numerical receipt is certified
by this review.

Hashes of the four primary documents read are

```text
regulated coincidence argument
  dd528db7a82e9751b981b68312126a3d6ef7fad3e3db5739224825b23e0beffa
interior normal results
  89b7be662a413ca47f36adeb3bbb13d5b2de98a75cc5438618fb7d5558be7d6a
preparation-tail argument
  18d6c7a2b7005040c069ee8ad8f09f4f298c358c1cd74613936968ff87b56e22
October 15 finite-regulator TT-domain review
  a53c088996f9ac9604b0d1267505286feb4cc71ab43cde48319679c3c12393b7
```
