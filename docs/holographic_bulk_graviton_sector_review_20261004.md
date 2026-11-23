# Global Graviton Sector: Bounded Independent Challenge

October 4, 2026. Completed internal AI mathematical audit, not external
peer review. This file alone is new. No numerical reports were rerun and
no frozen reviews were changed. The representation-theoretic statements
below are standard consequences of Virasoro symmetry, not novelty claims.

## Decision

The actual angularly uniform compact preparation has total global angular
momentum zero, assuming its renormalization and state dictionary preserve
rotations. Its projection onto the regular global-vacuum **single
Brown-Henneaux graviton** space is therefore exactly zero. This conclusion
does not require the unresolved order-G composite to be a Virasoro primary.

This rules out a **nonzero** identification of the prepared leg with a
literal global physical single-graviton amplitude. It does not rule out a
nonzero axisymmetric sourced metric, an off-shell constraint contribution
to the selected diagram, or a subregion surface term. It also does not
establish equality of that diagram with our ordered compact zero.

The decisive qualification is the cut's state space. A coordinate rewrite
of the same global projector cannot evade the zero. An independent wedge
thermal/edge construction is a different assertion and needs its own
field and domain identification. The paper begins with a vacuum mode cut
on a complete slice; it does not obtain an independent wedge Fock vacuum
merely by later restricting the integration surface.

## Inputs and Assumptions

The [actual compact-source protocol](holographic_bulk_source_compact_protocol_20261001.md)
fixes, on the global boundary cylinder,

```text
s = -tau - 1/2,
j_c(tau) = exp(-s - 1/s - 1/(2-s)),  0 < s < 2,
j_c = 0 otherwise,                 J_cyl = j_c/(2pi).
```

Thus the ket support is `-5/2 < tau < -1/2`, with the entire angular
circle included at every source time. The profile is smooth and flat at
both endpoints. It is not a source restricted to a boundary semicircle.
Its leading operator is `Q=:O^2:/sqrt(2)`, of dimension three. The
protocol explicitly does not fix the order-G primary mixing/counterterms.

The selection rule uses these assumptions:

1. A unitary global vacuum representation with a rotation-invariant
   vacuum and positive Brown-Henneaux central charges; ordinary Einstein
   AdS3 has `c=bar c>0`. Charges below are relative to the vacuum.
2. The renormalized preparation, regulator, and state map intertwine
   global rotations. Mixing is allowed, provided the integrated
   perturbation remains a rotation scalar. A finite-norm tangent exists.
3. The proposed physical free-graviton sector is that of pure Einstein
   gravity with Brown-Henneaux boundary conditions, the global AdS disk
   filling, a regular center, and fixed boundary cylinder. There are no
   added massive spin-two fields, defects, inner boundaries, or topology
   changes in this sector.
4. For a conclusion about a cut diagram, the prepared leg really is this
   tangent and the cut really inserts the global vacuum one-graviton
   projector. These are physical identifications, not consequences of a
   local TT Green-inverse equation.

Assumptions 1-3 give the representation-theoretic zero. Assumption 4 is
what must be checked before assigning it to a particular bulk diagram.
Exact Virasoro primarity is an additional, stronger assumption used only
in the section explicitly devoted to it.

## Rotation and the Actual Tangent

Let `J=L_0-bar L_0` and let `Q_ren` transform as a cylinder scalar. Up to
the convention for the overall source sign, the normalized ket tangent is

```text
|dot Psi> = - integral d tau j_c(tau)
                 integral_0^(2pi) d phi/(2pi) Q_ren(tau,phi)|0>
            + a vacuum normalization term.                         (1)
```

Rotating the angular integration variable leaves (1) unchanged. Equivalently,
`[J,Q_ren]` is proportional to `partial_phi Q_ren`, whose full-circle
integral vanishes. Euclidean time evolution commutes with `J`. The vacuum
normalization term has zero angular momentum as well. Consequently

```text
J |dot Psi> = 0.                                                   (2)
```

Rotation-preserving identity mixing, scalar descendants, or interaction
corrections do not change (2). They can change other components of the
state. A correct conformal change of coordinates can make the source
look angularly nonuniform without changing (2); deleting part of its
support or multiplying it by a spatial window is not such a coordinate
change. In particular the leading-order conformal source law must not
silently be promoted to an interacting state map. The symmetry argument
is made on the original cylinder before that issue arises.

## The Global One-Graviton Projector

Use the vacuum Virasoro convention

```text
[L_m,L_n] = (m-n)L_(m+n) + c m(m^2-1) delta_(m+n,0)/12,
L_n|0> = 0 for n >= -1,
[L_m,bar L_n] = 0.                                                (3)
```

The cylinder Casimir energy is fixed, not counted as an excitation.
For `n>=2`, the commutator gives directly

```text
N_n = <0|L_n L_-n|0> = c n(n^2-1)/12,
|n,+> = L_-n|0>/sqrt(N_n),     J|n,+> =  n|n,+>,
|n,-> = bar L_-n|0>/sqrt(N_n), J|n,-> = -n|n,->.                    (4)
```

For unequal central charges use the barred normalization in the second
line. These vectors are orthonormal, including between chiralities, by
their weights and the vacuum algebra. Let `P_1^vac` be the orthogonal
projector onto their closed span. Then, for either chirality,

```text
(+/- n) <n,+/-|dot Psi> = <n,+/-|J|dot Psi> = 0,
P_1^vac |dot Psi> = 0.                                            (5)
```

This is an exact statement about this span; it does not require a formal
interchange of an infinite mode sum and a conditionally convergent bulk
integral. Finite norm and continuity of the orthogonal projector suffice.
For any other normalizable leg `|chi>`,
`<chi|P_1^vac|dot Psi>=0`, whether or not that other leg is rotationally
invariant. A compact positive-time external source cannot rescue this
specific projected amplitude once the prepared leg has been annihilated.

The identification of (4) as free boundary gravitons is the usual
semiclassical one. At finite central charge, an exact particle-number
decomposition of the whole vacuum module is not furnished by counting
Virasoro generators. For example
`<0|L_4 L_-2^2|0>=3c`, so those nominal one- and two-generator states
are not orthogonal. This does not weaken (5): both states in that example
have nonzero angular momentum, and the span defining `P_1^vac` is explicit.

The archived [2404.03252v2](../data/derived/holographic-binding-audit-v1/2404.03252v2.txt),
discussion around (4.1), identifies `L_-2|0>` with a bulk graviton and
discusses the `L_-(l+2)|0>` family. The archived
[1805.08782v3](../data/derived/holographic-relative-entropy-v1/1805.08782v3.txt),
discussion headed "Gravitons and photons", distinguishes AdS3 boundary
gravitons from local propagating modes and flags subregion factorization.
Equation (4)'s normalization is derived here from (3).

## Why There Is No Missing Regular Zero Mode

`L_0|0>=0` is not a normalized zero-frequency graviton, and
`L_-1|0>=0` is a vacuum isometry/null vector. In pure three-dimensional
Einstein gravity there is no independent local radiative polarization
to supply an additional regular `m=0` oscillator. The nontrivial regular
linear vacuum excitations are the boundary modes in (4).

A mass parameter is not a counterexample on the stated domain. Consider
the locally vacuum, circular static family, in unit AdS radius,

```text
ds^2 = -(r^2+alpha^2) dt^2 + dr^2/(r^2+alpha^2) + r^2 dphi^2,
phi ~ phi+2pi.                                                    (6)
```

Near the origin the proper radial distance is `r/alpha`, whereas the
circumference is `2pi r`. Their ratio is `2pi alpha`. With the angular
period fixed, a smooth global center requires `alpha=1`. Varying alpha
changes a conical holonomy; its derivative is not a smooth vacuum tangent
on the fixed global disk. A black-hole mass variation belongs to another
global domain, not a new global-vacuum oscillator. Changing boundary
sources, allowing a puncture, or introducing an inner boundary also changes
the question. Large boundary diffeomorphisms carrying the nonzero charges
in (4) must not, conversely, be discarded merely because they are locally
diffeomorphisms.

Regular *sourced* axisymmetric metrics are allowed. Equation (2) means
rotation invariance, not time independence or vanishing stress tensor.
Solving Einstein constraints with matter is not the same problem as
expanding a regular solution of the homogeneous vacuum equation.

## Stronger Primary Statement and a Counterexample

If `Q_ren` is genuinely a nonidentity **Virasoro primary** in the vacuum
theory, of positive equal weights, then

```text
P_vac-module |dot Psi> = 0.                                       (7)
```

To see this, write a vacuum-descendant bra with positive Virasoro modes.
Commute those modes through `Q(z,bar z)`. Primary Ward commutators are
differential operators acting on `<0|Q(z,bar z)|0>=0`; the modes reaching
the ket annihilate it. Repeating the argument annihilates every overlap
with a finite vacuum descendant. Closure and finite norm give (7).
Identity subtraction and the cylinder transformation are to be fixed in
the same renormalization scheme. This is consistent with the separated
`<T Q>=0` check in the
[metric-boundary review](holographic_bulk_metric_boundary_review_20261004.md),
not an independent determination of order-G contact terms or primary mixing.

Rotation symmetry alone does **not** prove (7). For every `n>=2`,

```text
|v_n> = L_-n bar L_-n |0>/N_n,
<v_n|v_n> = 1,      J|v_n> = 0,      P_vac-module|v_n> = |v_n>.      (8)
```

At large central charge this is a pair of opposite-angular-momentum
boundary gravitons. For `n=2` it is the state of the scalar composite
`T bar T`: a global quasiprimary, but not a Virasoro primary. Thus merely
calling an operator a scalar or a global primary is insufficient for (7).
Rotation-preserving order-G mixing is enough for (5), not for (7).

Even (7) would not eliminate the vacuum conformal block from a `Q Q`
operator product in another channel, all four-point gravitational
exchange, or stress response at second order in the preparation strength.
Those are different matrix elements and projector placements.

## Complete Slice Versus a Rindler Wedge

The archived [2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
first introduces a complete mode set on the time-reflection-symmetric
Cauchy surface `Sigma`, identifies the bulk Fock vacuum with the CFT
vacuum at leading order, and uses vacuum annihilation explicitly in
(4.16)-(4.20). The analogous graviton cutting step is (4.31)-(4.33).
The integral in (4.47) is still over `Sigma`. Only after (4.48) is it
restricted to the homology surface, using the asserted spacelike
vanishing of the causal propagator. This sequence matters.

1. **Same global state space in other coordinates.** A complete rewriting
   of `P_1^vac`, including globally regular mode combinations expressed in
   Rindler coordinates, preserves (5). Wedge support of a smearing does
   not by itself change this. A smeared *linear global free graviton*
   acting on the global vacuum still creates a vector in that global
   one-particle space, even if its description mixes Rindler creation and
   annihilation operators. Coordinate components need not individually
   be angular harmonics for this statement to hold.
2. **A different wedge quantization.** The restricted global vacuum is
   thermal with respect to the wedge modular generator; it is not an
   independent right-Rindler Fock vacuum. Boost frequency and global
   angular momentum are different labels. An independent wedge mode can
   fail regular extension through the horizons, or require additional
   edge data. Its thermal or edge projector is not automatically
   `P_1^vac`. In particular vacuum annihilation cannot simply be copied
   from (4.20) into a right-wedge thermal Hilbert space.
3. **Actual restriction or modular operations.** Restricting a state,
   multiplying its preparation by a window, and acting with an interval
   modular operator are not generally operations commuting with global
   `J`. Global `J=0` does not imply a trivial reduced density matrix or
   zero single-wedge occupation. As an elementary illustration, a pair
   state `|n>_R|n>_L` has `N_R-N_L=0` but nonzero right occupation.
   This is only a symmetry illustration, not an assumed gravitational
   tensor factorization.

These qualifications do not offer a thermal escape from (5) for the
*same linear global field*. They identify precisely when the quantity
being projected has changed. The spacelike-support restriction in the
paper must retain the same physical field and justified symplectic/gauge
boundary terms; it cannot establish a new wedge vacuum by itself.

Nor does the fact that the prepared source becomes compact in the
Euclidean ball/Rindler chart authorize dropping the rest of the global
mode domain. Global rotations act nontrivially in that chart. For an
interacting constrained metric, its matter-dependent operator terms need
not create a single free graviton from the vacuum at all.

## Limited Check of the Areal Representative

The parent's proposed coordinate change can be checked without doing its
new numerical Einstein/source calculation. Use Lorentz signature,
`A=1+r^2`, `g=diag(-A,1/A,r^2)`, and
`H_ab[f]=nabla_a nabla_b f-g_ab f`, with axisymmetric
`(Box-3)f=0`. Set `kappa=-3/sqrt(2)` for the parent's `h_1/G`
normalization, and suppose the radial integral and its time derivatives
converge:

```text
I(t,r) = integral_r^infinity s f(t,s)/A(s)^2 ds,
v^r = kappa (r f-A f_r)/2,
v^t = kappa f_t/(2A)-kappa I_t/2,
h_areal = kappa H[f] + Lie_v g.                                   (9)
```

Direct substitution gives

```text
h_phiphi = h_tr = 0,
h_rr = kappa (r f_r/A-r^2 f/A^2),
h_tt = kappa (f+A I_tt),
a = -A^2 h_rr = kappa (r^2 f-r A f_r),
b = -(h_tt+a)/(2A) = -kappa (f-r f_r+I_tt)/2.                      (10)
```

For example `H_phiphi=r A f_r-r^2 f`, canceled exactly by `2r v^r`.
The mixed component cancels using `I_r=-r f/A^2`. The scalar equation is

```text
A f_rr + (1/r+3r) f_r - f_tt/A = 3 f.                            (11)
```

Differentiating (10), using (11) only for the first identity, gives

```text
a_r = -kappa r H_tt/A,
a_t = -kappa r A H_tr,
b_r = kappa r (f_rr+f_tt/A^2)/2.                                 (12)
```

Here `H_tt,H_tr` are lower-index Lorentz components. No Euclidean
time-raising convention has been inserted. These three identities and
the coordinate change are algebraically verified; this is not an
independent evaluation of every Einstein component or the actual source
integrals, which belong to the parent's separate work.

In a source-free time collar, assume the differentiable expansion
`f=U(t) r^-3+O(r^-5)`. Then

```text
a = 4 kappa U/r + O(r^-3),       b = -2 kappa U/r^3 + O(r^-5),
v^r = 2 kappa U/r^2 + O(r^-4),   v^t = 2 kappa U_t/(5r^5)+O(r^-7).
                                                                    (13)
```

Thus `a_infinity=b_infinity=0`. With `f=f_0(t)+O(r^2)` smooth at
the axis, `a=O(r^2)` and `v^r=O(r)`, so no constant mass integration
mode has been added at the center. This is entirely compatible with a
nonzero sourced axisymmetric metric and the absence of a free zero mode.
These collar asymptotics are not asserted on Euclidean preparation
support, where the earlier source-dependent boundary terms matter.

The vector is boundary-trivial with the stated conformal-boundary falloff.
It need not vanish at the finite QES or its normal frame. Dropping the
associated subregion symplectic boundary charge is not licensed by (13).

## What This Resolves and What It Does Not

**Verified under the specified representation/domain assumptions:** the
actual full-circle tangent satisfies (2); its overlap with (4) vanishes;
there is no regular additional vacuum `m=0` mass oscillator. The explicit
counterexample (8) prevents extending this conclusion to all vacuum
descendants by angular momentum alone. The algebra in (9)-(13) checks
the proposed sourced representative, conditionally on its scalar input.

**Conditional stronger conclusion:** a correctly renormalized nonidentity
Virasoro primary would imply (7). The unresolved order-G operator map
must not be replaced by that premise without proof.

**Physical identification still unresolved:** an off-shell tensor inverse,
even after conserved-source/gauge manipulations, is not thereby the
global positive-norm projector in (5). The
[covariance review](holographic_bulk_covariance_review_20261004.md) and
[spinning-propagator review](holographic_bulk_spinning_review_20261004.md)
already isolate operator-domain and boundary-current issues. This audit
adds an independent selection rule, not another separated `L U` test.
If a proposed nonzero cap leg is claimed to equal
`<dot Psi|h_free(X)|0>` for the regular global free field, (5) refutes
that claim. A nonzero constrained/interacting metric leg is not refuted.

The smallest next discriminant is to state the cut's field and domain
explicitly and map its prepared leg to the global amplitudes
`<0|L_n|dot Psi>` and `<0|bar L_n|dot Psi>`. Both vanish by (2).
A purported remainder must therefore be identified as constraint,
boundary/edge/contact data, a changed state/operation, or a failure of
that field map, not renamed a global one-graviton amplitude. The parent's
independent sourced Einstein check is compatible with this test but does
not itself perform the physical projector identification.

The [ordered compact cancellation](holographic_bulk_compact_scalar_review_20261004.md)
is consistent with this zero but is not proven to be its physical
realization. The distinction in the
[zero decision](holographic_bulk_compact_zero_decision_20261004.md) remains:
the original six-dimensional common limit, source/contact prescription,
modular completion, surface terms, and full same-order diagram sum have
not been settled. No all-gravitational-response or entropy zero follows.

## Source Provenance

Only already archived primary texts and local frozen reviews were read;
no new external source was needed. Text SHA-256 values used in this audit:

```text
2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
2404.03252v2.txt
070493372bd33d8b5174d45936f73bc03ee79a226fbfcbb38563391aebb051bb
1805.08782v3.txt
1cb0e60d8a5812e818c460056feb7efff2c10e88fd872c21de88379fd7e64be8
```

The source, metric-boundary, covariance, and spinning reviews were read
without modification. This is a completed bounded challenge; it does not
start a further computation or claim expert validation of the field map.
