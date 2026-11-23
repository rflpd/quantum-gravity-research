# Adversarial Boundary-Limit Challenge

October 4, 2026. Independent bounded mathematical sidecar. Only this file
was written. The boundary review and referenced inverse/global documents
were read without modification. No parent numerical report, quadrature,
test suite, provenance generation, or external submission was run.
The user-approved [strategy amendment](holographic_discovery_strategy_20261004.md)
was read during finalization. The parent owns the numerical package and
ongoing original-region derivation; the region formulas below specify a
proof obligation, not a duplicate region calculation or implementation.

## Findings

The local constant-Poincare-depth theorem survives the challenges below,
conditional on the specified corrected full kernel and its two prescribed
causal banks. I found no counterexample to (8)-(13), the distribution lemma
(12), or the exact advanced Poisson estimate (15) with their fixed-compact
hypotheses. This conclusion comes from checking their mechanisms, not from
another review's acceptance language.

There IS an explicit counterexample to extending (17) to an arbitrary
simultaneous contour/radial limit of the truncated scalar in (19). At
`eta=kappa*z`, its leading contact is multiplied by

```text
rho(kappa) = 1 - 3 beta/2 + beta^3/2,
beta = kappa/sqrt(1+kappa^2).
```

In particular `rho(1)=1-5/(4 sqrt(2))`, not 1. This strengthens the frozen
review's iterated-limit obstruction to a concrete diagonal-limit
obstruction, even for smooth compact external data. It does not refute
(17) with the EXACT advanced Poisson solution.

The smallest remaining local step for the ORIGINAL Rindler region is a
variable-cutoff flux lemma, with the transformed source weight and directed
normal retained. The constant-Rindler-radius surface is a sloping
Poincare surface. Fixed-z distribution estimates alone do not justify
restricting a family of distributions to that graph. For compact external
data inside the right wedge, causal support actually removes a separate
wedge-complement problem; an explicit support argument is given below.
Neither fact completes the cap/fold or its infinite modular limit.

## Inputs and Assumptions

Equation numbers without a document label refer to the frozen
[boundary review](holographic_bulk_boundary_review_20261004.md).
Also read the [inverse argument](holographic_bulk_inverse_argument_20261004.md),
[inverse projector review](holographic_bulk_inverse_projector_review_20261004.md),
[global kernel argument](holographic_bulk_global_argument_20261004.md),
[global review](holographic_bulk_global_review_20261004.md), and
[boundary protocol](holographic_bulk_boundary_protocol_20261004.md).
The original placement was checked in the archived primary article at
(4.30): Euclidean vertex time `0<tau_x<2pi`, Lorentzian vertex time
`0<tau_y<s`, and the original Rindler spatial integration. See the
[archived article](../data/derived/holographic-model-audit-v1/2512.11754v2.txt).

The following are inputs, not newly established inverse theorems:

1. The corrected, trace-consistent Landau TT reconstruction, including its
   raw coefficients, distributional Ward identity, and normalization.
   The literal printed trace-violating branch is excluded.
2. The off-coincidence identity `S=(1/2) H_X H_y G3` and the fastest
   Euclidean inverse continued on the specified banks, with no additional
   modular winding or homogeneous addition.
3. Fixed interior observation, fixed compact patches, external
   `j in C_c^infinity((s0,s1) x R)`, `s0>0`, and fixed `sigma>0`.
   Constants may depend on these data. No observation-to-boundary,
   infinite-boost, or shrinking-source-gap uniformity is assumed.
4. For (17), the exact advanced causal scalar is formed at positive
   radial cutoff. A finite-width one-sided integral is not silently
   identified with it.

The audit does not reconstruct every tensor coefficient or independently
qualify the inverse's full action domain. Those dependencies remain visible.

## Verified Local Estimates

### Outer and Inner Holomorphic Bounds: (8)-(11)

The closed scalar expression supplies a direct check of the claimed
large-Z cancellation. With `w=sqrt(Z-1)sqrt(Z+1)` and `r=log(Z+w)`, the
global argument's formula is

```text
g = 3(Z-2)/[4pi (Z+1)^2 w]
    -3(Z^2+2)/[4pi (Z^2-1)^2] + 9 Z r/[4pi w^5],
g_S = -3(2Z^2+1)/[2pi w^5].
```

Expanding these expressions independently gives

```text
g = -3/(pi Z^3)
    + Z^-4 [9 log(2Z)/(4pi)+21/(8pi)] -9/(pi Z^5)
    + O(Z^-6(1+|log Z|)),
g-g_S = Z^-4 [9 log(2Z)/(4pi)+21/(8pi)]
        + O(Z^-6(1+|log Z|)).
```

For `|Z|>2`, the convergent series for `sqrt(1-Z^-2)` and its logarithm
give uniform differentiated bounds on either specified half-plane bank.
The negative-real logarithms have bounded imaginary offsets. Thus this
check supports the complex-sector estimate, not merely a real-axis
asymptotic. A path with additional monodromy is outside this argument.

For `h=|D+i delta|>M z`, choose M large enough that `|Z|>2` uniformly.
The three normal-normal contributions before converting source legs to
coordinates scale as

```text
g_E h^-2 = O(z^4 h^-6 L),
f_E z h^-3 = O(z^4 h^-6 L),
Z^-2 z^2 h^-4 = O(z^4 h^-6 L),
L = 1+|log z|+|log h|.
```

Dividing by `z^2` gives (8)'s radial estimate. Replacing one small
tangential projection by a full tangential leg gives `O(z h^-5 L)`
for the mixed component. This uses component bounds and the exact
transport cancellation (7); a positive Lorentzian norm is not needed.
The scalar checks `H_y,zz(z^3 f)=8z f` and
`H_y,zi(z^3 f)=4z^2 partial_i f`, including the `D+z^2` shift before
expansion, give (9)'s powers and coefficient.

In the inner region `h<=M z`, the raw coefficients are polynomials in
bounded Z multiplying g and at most two derivatives. The scalar branch
has endpoint order `5/2`; two derivatives give at most `9/2`. The full
closed g has no stronger endpoint, so subtraction does not worsen this
bound. With the raw p, q, M and metric factors, the largest prefactor is
`z^-4`. Since `Im Z=delta/(2az)`, an integer endpoint bound of 5 gives
`C z^-4(z/delta)^5=C z delta^-5` as in (10).

The apparently suspicious absorption into (11) is valid. For its
strongest claimed small factor,

```text
(z delta^-5)/(z^3 delta^-12) = delta^7/z^2 <= C z^5.
```

Thus no sign reversal or missing negative power occurs. Outer estimates
fill the rest of a FIXED-height strip; increasing distribution order
does not alone prove anything without this outer control. This argument
keeps both merging null surfaces and does not take absolute values of
their real boundary distributions.

### Distribution Lemma: (12)-(13)

On a fixed enlarged strip `0<delta<delta0`, construct a compact almost
analytic extension of phi through order `N+1`. Its antiholomorphic
derivative is bounded by
`C delta^(N+1) ||phi||_(C^(N+2))`; derivatives of a fixed upper cutoff
are supported away from the real axis. Cauchy-Green therefore bounds the
interior contribution by `C A(z) integral_0^delta0 delta d delta`, and
the upper contribution by `C A(z)`. The same construction for
`F_z(d+i eta)`, `0<=eta<delta0/2`, uses the smaller fixed strip and
`(delta+eta)^-N<=delta^-N`. This establishes the uniform regularized
bound and the distributional boundary value used in (12).

The fixed strip and fixed support are essential. For example,
`F_z=1/z` satisfies `|F_z|<=z/delta` on `0<delta<z^2`, but its boundary
value is not `O(z)`. This is a counterexample to a shrinking-strip version
of the lemma, not to the stated proof: (8)-(11) supply a fixed strip.

Here N=12 requires 14 derivatives in the one-dimensional lemma. A fixed
smooth coordinate change and partition have bounded derivatives; order
16 is sufficient. Near the cone, `|partial_u D|=2|u|` is bounded below.
Away from it the analytic estimates suffice. I find no missing
distribution-order obstruction to (13) on a fixed compact set.

### High Frequencies: (15)

Let `P=1+|omega|+|k|`. On `p=sigma-i omega`, squaring the real part of
`sqrt(p^2+k^2)` verifies `Re lambda>=sigma`, while `|lambda|<=C_sigma P`.
Consequently the logarithm never approaches its zero through an
uncontrolled frequency-dependent small lambda.

For `|z lambda|<=1`, the K2 series gives the remainder and its radial
derivative bounded respectively by

```text
C z^3 |lambda|^4 [1+|log z|+log P],
C z^2 |lambda|^4 [1+|log z|+log P].
```

For `|z lambda|>=1`, the uniform right-half-plane bounds on K2 and K2'
give

```text
|Q| <= C z^(1/2) |lambda|^(3/2),
|partial_z Q| <= C [z^(-1/2)|lambda|^(3/2)
                       +z^(1/2)|lambda|^(5/2)].
```

The proposed `z^3|lambda|^4` and `z^2|lambda|^4` dominate these and the
subtracted leading terms in that region. The closed right half-plane
lies inside the K asymptotic sector; approaching an imaginary direction
does not destroy this bound. The underlying expansions and derivative
sector are given in [DLMF 10.31](https://dlmf.nist.gov/10.31) and
[DLMF 10.40.2, 10.40.4](https://dlmf.nist.gov/10.40).

Tangential differentiation contributes at most `C_m P^m`; absorbing
`log P` costs one further power. The review's `S_(m+6)` is ample. This
checks (15) uniformly across the frequency split, including near a large
boundary-null frequency. No limit `sigma->0` is proved or required.

## Concrete Regulator Counterexample

This uses the same scalar kernel as (19), without any TT reconstruction.
For positive relative time v define the finite-width retarded sign by

```text
c_eta(v,z,y) = i z^3 {
  [z^2+y^2-(v-i eta)^2]^-3
 -[z^2+y^2-(v+i eta)^2]^-3 }.
```

Its sharp positive-time limit is `pi z^3 delta''(z^2+y^2-v^2)`.
The observation-first advanced scalar in the review is

```text
qtilde_A,eta(u,z,Y)
 = -integral_(v>0) dv dy j(u+v,Y+y)c_eta(v,z,y).
```

For a constant test, integrate y first, using
`integral_R (y^2+A)^-3 dy=3pi/(8 A^(5/2))` on the continued branch.
An antiderivative on `w=v-i eta` is

```text
integral (z^2-w^2)^(-5/2) dw = z^-4 (T+T^3/3),
T=w/sqrt(z^2-w^2).
```

Along this path, T starts at `-i beta` and ends at `-i`. Combining
the two banks gives the exact integral

```text
integral_(v>0) dv dy c_eta(v,z,y)
 = pi/(2z) [1-3 beta/2+beta^3/2],
beta=eta/sqrt(z^2+eta^2).
```

This is also a compact-test counterexample. Fix `kappa>0`, put
`eta=kappa z`, and rescale `v=z V`, `y=z W`. The resulting two-variable
kernel is absolutely integrable for fixed positive kappa. Near a large
null ray its absolute transverse integral is `O(V^-3)`; elsewhere it
decays faster. Dominated convergence for any smooth compact j yields

```text
lim_(z->0) z qtilde_A,kappa*z(u,z,Y)
 = -(pi/2) rho(kappa) j(u,Y).
```

Choose j equal to one near an interior point of its positive-time
support. At `kappa=1` this differs from the exact advanced limit by the
explicit nonzero coefficient above. At `kappa->0`, rho tends to one;
at `kappa->infinity`, `rho=3/(8 kappa^4)+O(kappa^-6)`, consistent with
the fixed-eta `O_eta(z^3)` estimate (19).

Therefore smooth external smearing does not make the truncated scalar
obey (15) in an arbitrary joint limit. A full contour prescription must
either form the sharp advanced object at each positive z, or demonstrate
that its retained endpoint/join terms restore the missing contact.
This calculation does not say that the complete regulated SK contour
has this defect; it identifies precisely what a truncated prescription
loses. The tensor bound's uniformity in imaginary displacement cannot
repair a scalar test family with the wrong leading coefficient.

## Localization and Order of Limits

For the sharp q_A and `u>=0`, finite propagation gives the fixed compact
support asserted before (17). Near the radial boundary C_X has no support
for `0<=u<a/2` once z is sufficiently small. These facts justify fixed
smooth cutoffs. Finite-width kernels do not have this exact support;
the support argument must follow their controlled causal limit.

With a fixed cutoff chi, the localized limiting radial flux is
`<H_X[c_f],chi j>`. It is not the unlocalized `H_X[q]` unless the cutoff
is one on the relevant pairing support. Window derivatives in the Ward
identity remain, as explicitly displayed in global-review (19).

No estimate here licenses a cutoff becoming sharp at a null endpoint.
For example, `e_z=z delta'(D)` tends to zero with a uniform finite-order
bound. For `phi_l(D)=chi(D) psi(D/l)`, with chi equal to one near zero,

```text
<e_z,phi_l> = -(z/l) psi'(0).
```

It need not vanish when `l=z`. This is a logical counterexample to
inferring sharp-edge convergence from (13), not a claim that e_z is
the actual tensor remainder. Applying (13) to a generic transition of
width l only supplies a bound of order `z(1+|log z|) l^-16`.
Actual edges need a separate transversality/contact argument or a
controlled exhaustion with their directed face terms retained.

A valid reading of (17) is: fixed observation, fixed smooth compact data,
exact advanced scalar and causal tensor at positive z, then `z->0`.
Equations (13) and (15) justify that reading. They do not by themselves
give arbitrary joint cap-width, radial, sharp-edge, or modular limits.

## Original Rindler Region: Smallest Next Derivation

Use Rindler variables `(r,tau,xi)` and Poincare variables `(z,t,x)`.
The following real isometry is exact:

```text
z=e^xi/r,
t=e^xi sqrt(r^2-1) sinh(tau)/r,
x=e^xi sqrt(r^2-1) cosh(tau)/r,
ds^2=-(r^2-1)d tau^2+dr^2/(r^2-1)+r^2 d xi^2.
```

The right wedge is `x>|t|`, not the whole Poincare future. At the
boundary, `t_b=e^xi sinh s`, `x_b=e^xi cosh s`. A fixed compact
positive-s Rindler source therefore has
`x_b-t_b=e^(xi-s)>=m>0` and bounded `t_b,x_b`.

There is useful stronger support information in this restricted setting.
If its exact advanced scalar is nonzero at a bulk point with `t>=0`,
then for some boundary source point

```text
t_b-t >= sqrt(z^2+(x_b-x)^2),
x-t >= x_b-t_b >= m.
```

Thus its support is strictly inside the original wedge. It is also
bounded in t, x and z. Since tau is a time function in that wedge,
causally related vertex and boundary points satisfy `0<=tau_y<=s`.
For this compact external sector, the advanced support enforces the
original (4.30) Lorentzian time window. Horizon and transverse exhaustions
can be outside this support. This is a support argument for the SHARP
real causal leg, not for the cap's finite-width Wightman kernel or for
an infinite modular integral.

The unresolved local step is the radial surface. At `r=epsilon^-1`,

```text
z=h_epsilon(t,x)
  =epsilon sqrt(x^2-t^2)/sqrt(1-epsilon^2).
```

On the compact support above, `h_epsilon` is comparable to epsilon and
all its fixed-order tangential derivatives are `O(epsilon)`. With
`eta^ij=diag(-1,1)`, the inward version of the directed graph flux is

```text
B_graph = integral dt dx h [
 C_zz q_z + C_zi eta^ij q_j
 -(partial_i h) eta^ik (C_kz q_z+C_kj eta^jl q_l)
]_(z=h).
```

The outward lower-face flux is `-B_graph`. The normal-tilt terms are
absent from (2). The boundary metric transforms by
`g_P,b=e^(2xi) g_R,b`; the dimension-three source has weight one, hence
`j_P(t_b,x_b)=e^xi j_R(s,xi)`. This also follows by matching
`q_A~-pi j_P/(2z)~-pi j_R/(2epsilon)` on the cutoff.

The smallest sufficient next lemma, for this fixed compact sector, is

```text
[C_zz/h]_(z=h) = (2/pi) H_X[c_f,P]
                   +O_D'(epsilon(1+|log epsilon|)),
[C_zi]_(z=h) = O_D'(epsilon(1+|log epsilon|)),
[C_ij]_(z=h) = O_D'(1+|log epsilon|),
```

with uniform finite-order seminorms for the graph restriction and the
scalar derivative expansion on the SAME graph and banks. The
tangential-tangential estimate is needed because the normal tilts.
Fixed-z outer power counting suggests it: the tangential geodesic
coefficient gives `O(h_D^-4 L)` after source-coordinate conversion,
where `h_D=|D+i delta|`; the inner raw bound can be glued as before.
That suggestion is not yet a graph-restriction theorem.

Prove the lemma by repeating the holomorphic argument with
`Z=(D+h_epsilon^2)/(2a h_epsilon)` after the fixed anchor translation,
checking a common strip and nonzero transverse imaginary normal near
both moving null surfaces. Alternatively derive the same estimates
directly in a Rindler boundary defining function. Substituting
`z=h_epsilon(t,x)` into a fixed-z distributional inequality is not a
proof. Once the displayed graph bounds hold, the tilt terms are
`O_D'(epsilon(1+|log epsilon|))`, the radial term has the required
pairing limit, and the source weight and directed measure identify the
finite-compact Rindler radial face without changing its vertex region.

## Unresolved Gaps and Full Fold Not Done

The graph lemma is the next local derivation; an arbitrary joint
finite-width prescription additionally needs its endpoint/contact
restoration. Neither is supplied by the parent's mode agreement.
Fixed-X estimates also cannot be integrated through a cap or an
initial-slice endpoint where X itself approaches the conformal boundary
without a further uniform bound. The global review explicitly retains
that simultaneous observation-boundary/source-infinity issue.

Still outside this sidecar: the actual prepared cap and nonzero join,
projector flux `Q=L A`, improved Einstein current, regulated cap faces,
any surviving horizon/time/corner terms, contour monodromy and vertical
endpieces, infinite modular integration, renormalized boundary-source
and counterterm currents, matter and other placements, state/reference
normalization, HW charge translation, feasibility, and an unfitted total
comparison. No selected-diagram completion or full order-G fold is claimed.

## Verification Record

Independent in-memory symbolic checks verified the scalar antiderivative,
the exact rho(1) value and derivative, the Rindler metric pullback, and
the displayed large-Z full/residual generating-function expansion.
They imported no parent module and wrote no numerical artifact. The
Bessel sector/series were checked against the primary DLMF pages linked
above. No parent's reported numerical outcome is recast as audit evidence.

Frozen boundary-review SHA256 read for this audit:
`c29f6667c0ba122d2dcef0037533e3dc24e68aa953a9a940ba0895691f474607`.
Frozen global-review SHA256:
`4ab34ada0f71c216a118010f8c55e27f6c2d5e7a942c5ee3b024a642d896fec8`.
Both hashes, and those of the inverse/global arguments, were unchanged
on the final read-only check.
