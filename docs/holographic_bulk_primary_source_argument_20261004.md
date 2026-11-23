# Primary Source Diagnostic and Operator Dictionary

October 4, 2026. This derivation supplies a conditional source-family
comparison target, not an independent physical bulk entropy reconstruction.
It follows the [prospective diagnostic](holographic_bulk_primary_source_protocol_20261004.md)
and [energy supplement](holographic_bulk_primary_ledger_protocol_20261004.md).
The source, reference vacuum and interval are NOT the affine primary mixture.
The [completed internal review](holographic_bulk_primary_source_review_20261004.md)
independently checks the representation, normalization, dimension and OPE
dictionary, including the limits and subtraction qualifications below.

## Which Second Order Data Matter

The [existing state argument](holographic_bulk_state_argument_20261001.md)
already proves that for a faithful fixed-algebra regulator, relative
entropy's quadratic coefficient depends on the tangent, not the state-path
acceleration. It also retains the gravitational variation of both the
reference and the tangent. There is no new theorem here.

This does not permit setting the physical second metric j to zero in a
generalized entropy. For solutions of constraints E(p)=0,

```text
L p1=0,
L p2=-E''[p1,p1],                 L=E'[p0].
```

Two admissible paths with the same tangent differ at second order by a
homogeneous linearized solution. The first law cancels THAT difference
between modular energy and entropy. The forced quadratic solution still
has to be accounted for, either explicitly or via a proved second-order
constraint/canonical-energy identity. A finite coordinate pullback is not
such an identity for the whole physical state.

## Universal Primary Functional

For a unit-normalized isolated scalar primary Q_D, vacuum conformal
symmetry fixes its two-point function on the cylinder:

```text
<Q_D(T,phi) Q_D(0,0)> = [2(cosh T-cos phi)]^(-D).
```

The source tangent is linear in Q_D. The vacuum modular flow of an interval
is geometric, so its relative-entropy Hessian is a bilinear functional of
this two-point function. At fixed cylinder source j and interval a call its
QUADRATIC coefficient Q(D,a). The source convention is the existing compact
angularly uniform profile, including both ket and reflected bra.

This is a known method, not a novelty claim. The archived
[Sarosi and Ugajin paper, section 4.1](../data/derived/holographic-moving-entropy-v1/1705.01486v3.txt)
relates the modular two-point integral to an auxiliary scalar canonical
energy using conformal symmetry. Its normalization in d=2 is
c_D=2(D-1)^2/pi and a_D=(D-1)/pi. Dividing its boundary operator by
sqrt(c_D) gives a_D/sqrt(c_D)=1/sqrt(2pi), the normalization used here.
The source-tangent representation is also explicit in the reference
[modular-Witten paper, (4.8)-(4.13)](../data/derived/holographic-model-audit-v1/2512.11754v2.txt).
Its (4.8) is a second derivative; our Q is half that Hessian.

An auxiliary canonical scalar of mass D(D-2), with
sqrt(2pi) r^D Phi approaching the unit boundary primary, realizes that
two-point function. A coherent path in this auxiliary free theory has the
same source tangent and modular two-point bilinear. Its wedge entropy is
unchanged by the factorized coherent displacement, hence Q is its
classical modular energy. This is an auxiliary realization of a bilinear,
NOT a claim that the physical double-trace source is a coherent state of
the actual mass-squared -3/4 field. No auxiliary scalar is added to the EFT.

## Direct Source and Normal Modes

Put A=sqrt(1+r^2) and tau=s+1/2. The kernel integral is

```text
Phi_D(r)=-sqrt(2/pi) integral_0^2 ds j(s) average_phi
                     [2(A cosh(tau)-r cos(phi))]^(-D).
```

The independently implemented Jacobi expansion is

```text
b_k=(D)_k M(D+2k)/k!,
Phi_D(r)=-2 sum_k b_k (-1)^k A^(-D)
                  P_k^(0,D-1)((1-r^2)/(1+r^2))/sqrt(2pi).
```

The factor two in Phi includes ket and bra. The classical quadratic
energy is therefore reduced by a factor four if the bra is omitted.
The report's .75 omission error is this analytic homogeneity control,
not a separately simulated perturbed state.

With B=2(A cosh(tau)-r cos(phi)), direct differentiation gives

```text
partial_D Phi = +sqrt(2/pi) integral j log(B) B^(-D),
partial_r Phi = +sqrt(2/pi) D integral j B_r B^(-D-1),
partial_D partial_r Phi
 =sqrt(2/pi) integral j B_r B^(-D-1) [1-D log(B)].
```

The dimension derivative of mass squared is 2D-2 and is retained. The
compact gap gives B>=2A(cosh(1/2)-1). Thus Phi=O(r^(-D)) and its dimension
derivative is O(r^(-D)log r); radial derivatives improve the power by one.
For D in a compact neighborhood of3, the energy integrals and their first
dimension derivatives have integrable majorants. Source differentiation
and the radial limit are therefore controlled here. The modal moments
have exponential high-energy decay; dimension derivatives add polynomial
or logarithmic weights, not a lost gap. This is not a proof of existence
of an interacting microscopic CFT or uniform finite-G remainder.

## Two Wedge Integrals and Boundary Energy

For alpha=2atan(a), the global wedge has r>=cot(alpha) and angular opening
phi_max=acos(cos(alpha)A/r). The Killing component is
xi^T=2pi[(r/A)cos(phi)-cos(alpha)]/sin(alpha), including the 2pi.
Angular integration and x=1/(1+r^2) give

```text
Q(D,a)=pi/sin(alpha) integral_0^(sin(alpha)^2) dx/x^2
 [Phi_r^2/x + D(D-2)Phi^2]
 [sqrt(sin(alpha)^2-x)-cos(alpha)atan(sqrt(sin(alpha)^2-x)/cos(alpha))].
```

The implementation uses x=sin(alpha)^2(1-y^2) to smooth the tip.
An independent Poincare half-disc integration uses the Jacobi field and
T_tt=[(1+r_global^2)Phi_r^2+D(D-2)Phi^2]/(2z^2), not this angular reduction.
Full-slice energy is independently checked against E(D)=sum(D+2k)b_k^2.

The complete angularly uniform preparation, not merely a spin-zero first
tangent, makes the physical boundary energy density spatially uniform.
A generic path with the same tangent but nonuniform second-order stress
could change an interval modular energy without changing its global energy.
The vacuum Hamiltonian annihilates the vacuum after subtracting
its Casimir energy, so the quadratic global energy depends only on the
ket tangent. The interval modular energy coefficient is

```text
K(D,a)=2[1-alpha cot(alpha)] E(D),
S(D,a)=K(D,a)-Q(D,a).
```

These are coefficients, not second derivatives. In particular, minus Q
is not the whole source entropy: the quadratic boundary energy is nonzero.
The linear stress and boundary entropy variations vanish for a nonidentity
scalar primary source; this does not set the separate linear bulk area and
bulk entropy variations to zero.

## Interacting Lift and Its Ambiguity

Specify a unit-normalized isolated interacting primary Q_G with
D(G)=3+G K_binding+... and keep the CYLINDER source fixed. Then, formally
at the retained perturbative order,

```text
Q1=K_binding partial_D Q(3,a),
S1=K_binding partial_D [K(D,a)-Q(D,a)] at D=3.
```

The fixed-action radial/exchange results use TOTAL K_binding=-9/2 at fixed
physical one-body dimension3/2, not the older formal VMFT value -9. See
[radial results](holographic_radial_binding_results_20261001.md) and
[full-exchange scalar convention](holographic_scalar_finite_results_20261001.md).
That old disagreement was not a chiral factor. No finite contact is fitted.

These equations require an operator specification. Replacing Q_G by
(1+zG)Q_G at fixed numerical source changes Q1 by2zQ0 and S1 by2zS0.
Compensating the source by its inverse instead leaves the physical
preparation unchanged. Thus this is a preparation-coordinate ambiguity,
not a new physical force. Fixed unit normalization removes this freedom
for that branch; it does not prove it matches the paper's composite.

Likewise source transformation must follow D: J_plane=Omega^(D-2)J_cyl,
and the integrated source weight is Omega^D J_cyl. Its derivative includes
log(Omega). Holding the leading plane source fixed while changing D
defines a different preparation from the fixed-cylinder branch here.

An explicit candidate alternative is an OPE-normalized composite. If the
lowest scalar is isolated and the scalar point-split OPE has
C_OOQ^2=2+G a1, then a prescription subtracting lower families and removing
the anomalous point-split power at scale mu would give

```text
T2_mu=(C_OOQ/sqrt(2)) mu^(-G K_binding) Q_G,
z=a1/4-K_binding log(mu),
Q1_OPE=K_binding partial_D Q0+(a1/2-2K_binding log(mu))Q0.
```

This relation states the proposed prescription and its assumptions; it is
not a proof that raw normal ordering or the modular-Witten calculation
implements it. Operator mixing, contact subtraction and primary isolation
must be checked. No numerical OPE-branch target is claimed in the frozen
primary-unit report. The single-real-scalar physical bulk reconstruction
still needs the matched state correction and every same-order term.
The limit is understood perturbatively through separated matrix elements
after logarithmic subtraction, not as an operator-norm limit or a uniform
expansion at arbitrarily large G log(epsilon). Lower surviving scalar and
vacuum families must be subtracted as operators. A fixed scale and the
absence of any additional finite Q subtraction are part of this candidate
prescription. Running the source with partial_log(mu)J_mu=G K_binding J_mu
keeps the physical coupling unchanged; holding it fixed while changing
mu does not.

## Implication for the Physical Ledger

The verified C_shape is unchanged at leading order G by an O(G) source
renormalization: it already contains its one power of G. The leading
matter relative-entropy Hessian, by contrast, changes at order G under
that renormalization. An isolated gravitational diagram therefore cannot
fix this source convention or the full entropy.

In the unit-primary branch, S1-C_shape/G gives the required fixed-surface
coefficient. It is a target to test, not an evaluation of missing matter
diagrams. Do not insert that subtraction as an input defining those diagrams.
Do not add the shape term to the full primary Q or S target again.
The original cap/fold, selected diagram, scheme and affine-state-map gates
remain incomplete and are not replaced by this diagnostic.

## Source Verification

Primary web records checked October4,2026:
[2512.11754](https://arxiv.org/abs/2512.11754) still lists v2, April14,2026;
[1705.01486](https://arxiv.org/abs/1705.01486) and
[1508.00897](https://arxiv.org/abs/1508.00897) support the known modular
response/canonical energy route. The actual normalization derivation above
uses archived1705.01486v3 section4.1, not a search snippet. That text has
SHA2561708e500b5aa245885bc3139c28e65b203fb7ab87c183e5e6e69e85a82e4848b.
This is a limited source check, not an exhaustive novelty search.
