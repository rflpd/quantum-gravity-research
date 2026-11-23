# Raw optical density: independent geometric review

FINAL scoped acceptance, 2026-10-28. Core saved20:04:42 before the
parent-assigned20:06 checkpoint; physics and own monitor stopped20:08:13.
Owned file only; no nested agents. Scope: DR1 optical/frame/infinity
regularity and TM1--2 transport, including equations TM1--3. The B0,Bi estimates are
the complementary reviewer's scope. No physical gravitational cut or
entropy conclusion is claimed.

## RO1. Exact read inputs and frame convention

Read the413-checkpoint handoff/state and results. Frozen candidate:
`docs/holographic_bulk_modular_density_regularity_candidate_20261028.md`,
SHA256 `64cc87e756301ca1ca401f342752e948c84bbbddcfca40e5a73747b2bc318fe2`.
Parent transport argument read completely, with targeted TM1--2 audit:
`docs/holographic_bulk_transport_mean_row_argument_20261028.md`, SHA256
`88a2cf5b05e380ca7bf03b5cb8f32a6b2f13222ce8d2560d11d76a5907a93ad0`.
Prior NC6--9 construction reused at frozen review hash
`4a4d3c335414dc215432436da3c6c2e083fbc6ba3837b8f4a062699b728bc76a`.

Write S=sinh(v), C=cosh(v), H=cosh(u), L=sinh(u),
c=cos(theta), s=sin(theta), D=C H+c. In Poincare order(z,x,y),
p=a(S,C L,s)/D. The optical coframe is csch(v)(dtheta,dv,C du).
The Poincare orthonormal frame is z(partial_z,partial_x,partial_y).
Let E have the three Poincare-component columns of the optical frame,
in optical order(theta,v,u). Direct differentiation gives

```text
E=1/D [ S s       H+C c       -S L
         C L s     S L c        C+H c
         1+C H c  -S H s       -L s ].                  (RO1)
```

Thus E consists precisely of (D/a)p_theta,(D/a)p_v,
D/(a C)p_u; E^T E=I. E maps optical VECTOR components to Poincare
components. Consequently O_E=E^T maps Poincare components to optical
components. DR1's O_E P_eff O_E^T is correct WITH THIS convention;
using the displayed columns themselves for O_E requires the correction
E^T P_eff E, not E P_eff E^T. The same orthogonal conversion applies
to covariant orthonormal components; this does not identify coordinate
covectors with contravariant coordinate densities.

## RO2. Pairing normalization and boundary cancellation

From MM8 define P_eff,zz=-2Czz/z, P_eff,zi=-Czi/z, P_eff,ij=0.
Then the coordinate functional equals -1/2 integral sqrt(g) P_eff^{ab}h_ab:
raising both indices gives z^4 and sqrt(g)=z^-3, including the two
symmetric mixed slots. Its Poincare orthonormal tensor is z^2 P_eff.
The optical volume is N^3 dmu3, N=csch(v), dmu3=C dtheta dvdu.
Therefore the SAME coefficient density, with no extra volume variation, is

```text
K_raw=v D_raw=-(1/2)(v/S)(a^2/D^2) E^T P_eff E.          (RO2)
Pgeom=(a^2-|p|^2)^2+4a^2 y^2=4a^4/D^2.
```

This proves DR1 exactly. In particular v/S extends smoothly with value1
at v=0 and first v derivative0. At any finite boundary point away from
(v,u,theta)=(0,0,pi), D>0 and E, all its first derivatives, and RO2's
prefactor extend smoothly to v=0. There is no unaccounted 1/v frame pole.
The actual generally nonzero bottom trace of P_eff,zz is retained.

## RO3. Explicit frame losses and Gaussian cusp

Let d=sqrt(v^2+u^2+(theta-pi)^2) in a small neighborhood of the infinity
point. D is comparable to d^2, |partial D|<=C d, and every numerator
in RO1 is O(d^2) with first derivatives O(d). Hence
|E|<=C, |partial_(theta,v,u) E|<=C/d. Also
|partial p|<=C/d^2, a^2/D^2<=C/d^4, and
|partial[(v/S)a^2/D^2]|<=C/d^5. These are first-derivative estimates,
not an inference from orthogonality alone.

The exact identity |p|^2=a^2(C H-c)/D shows |p| comparable to1/d.
On the ORIGINAL supported radial slab z<=R, |X|^2=|p|^2-z^2
is at least c0/d^2 for small d. The slab is a parabolic cusp:
z=a S/D<=R implies v=O(d^2). It is not a full optical neighborhood.
Suppose the complementary moment proof gives the original C1 exterior
extension P_eff and |P_eff|+|partial_p P_eff|<=C exp(-b|X|^2),
allowing polynomial losses absorbed by a smaller b>0. Then on its support

```text
|K_raw|<=C d^-4 exp(-c0 b/d^2),
|partial K_raw|<=C(d^-5+d^-6) exp(-c0 b/d^2).           (RO3)
```

Extend the density by zero off that support and at the infinity point.
Provided the radial/lateral joins are C1 as checked below, these bounds
prove a C1 extension there with value AND all first derivatives zero.
They control approaches inside the cusp, on its boundary, and through
its exterior. They also prove bounded uniformly continuous derivatives
on a fixed closed compact optical collar. No physical source is altered.

## RO4. Original joins and continuous raw secant

Read RM1--8 and the final closure receipt of the complementary review;
the complete FINAL file was reread at SHA256
`b1c2f5cb4c6f65b54ffc04ea8fce87e1afa30006d8e386e80a8aa978fcafaeef`,
`docs/holographic_bulk_raw_density_moment_review_20261028.md`.
Its independent moment estimates supply exactly RO3's hypotheses:
P_eff,zz=-2B0, P_eff,zi=-z Bi have Gaussian-bounded first derivatives.
In particular partial_z P_eff,zi=-Bi-z partial_z Bi is retained; the
generally nonzero -Bi(0,X) cannot be discarded during the frame conversion.

The elementary tail joins can also be checked directly: tau(R)=tau'(R)=0
and tau=O((R-z)^2) give B0,Bi=O((R-z)^3 E_b), with first radial
derivatives O((R-z)^2 E_b). Their horizontal derivatives vanish at R.
Thus P_eff and its first derivatives vanish at the upper boundary,
justifying its ORIGINAL C1 zero extension there. At R/2 the continuous
tau, potentials and first tail derivatives match; tau'' is not used.
The original lateral cap is flat, so the tensor's C1 zero extension
across those edges is legitimate. No new hard support cutoff is inserted.
At z=0 only the actual one-sided C1 extension is used, NOT zero extension.
The uniform source angular gap permits zero extension near the angular
seam; the two original unwrapped banks are retained. Their meeting at the
infinity point creates no jump because RO3 gives a zero value and gradient.

For the raw secant let epsilon=n-1 and assume the RM8 conclusion
|[P_eff,n-P_eff,1]/epsilon-dot P_eff|<=epsilon_n E_b(X), epsilon_n->0,
with dot P_eff continuous and Gaussian-bounded on the same closed slab.
RO2 is a FIXED chart/frame conversion. The factor multiplying this error
is bounded by C d^-4 near infinity and bounded elsewhere. On the support
d^-4 E_b<=C, so the resulting K_raw secant converges uniformly.
Moreover dot K_raw is continuous at all joins and is zero at infinity,
by the corresponding value bound in RO3. No derivative of the secant,
no C1 assertion about dot P_eff, and no global C1-in-n theorem are needed.
Compactness gives the precise uniform continuity required by DT4.

## RO5. Nonorthogonal relative transport and composition

To distinguish the matrix E in RO1 from a coordinate coframe, write
mathcal E(v)=N(v) S_0(v), S_0=diag(1,1,cosh(v)). Then
B_n=mathcal E(v_n) DQ_n mathcal E(v)^-1 acts on orthonormal VECTOR
components under pushforward; covariant metric components pull back as
H_source=B_n^T H_target B_n. Consequently the dual density pushes as
J_mu,n^-1 B_n D_raw,n B_n^T, with J_mu,n=C(v_n)det(DQ_n)/C(v).
This independently confirms the orientation and both index factors in TM1.

For V=dot Q_1 and ell=V^v/v, differentiating the displayed coframes gives

```text
Omega=-coth(v)V^v I+diag(0,0,tanh(v)V^v)+S_0(DV)S_0^-1,
tr Omega=div_mu V-3coth(v)V^v,
Omega+Omega^T=mathcal E^-T (Lie_V g_1) mathcal E^-1.    (RO4)
```

Thus B_n is NOT generally a rotation. The reviewed boundary-preserving
C2 chart has V^v=v ell, with ell C1; coth(v)V^v is regular at v=0.
More directly B_n=[sinh(v)/sinh(v_n)] S_0(v_n)DQ_n S_0(v)^-1;
its apparent lapse ratio extends as1/l_n. NC6--9 control its first
spatial/n derivatives, including the infinity point, and the measure factor.
The weighted exact identity and derivative are therefore

```text
K_n(Q_n X)=(l_n/J_mu,n) B_n K_raw,n B_n^T,
dot K=dot K_raw-V.partial K_0+(ell-div_mu V)K_0
                                      +Omega K_0+K_0 Omega^T. (RO5)
```

Uniform C1 composition of K_0 and uniform continuity of dot K_raw prove
sup|[K_n-K_1]/epsilon-dot K|->0. This confirms TM2--3's density formula,
including the sign of the inverse-evaluation term and l_n/J_mu,n weight.
It uses the source-supported NC extension only where it agrees with the
actual map or the density vanishes. It does not replace the physical map
off the source, identify a Euclidean rotation with real time translation,
or differentiate the rough metric. Both nonorthogonal index terms survive.

## RO6. Final disposition and resource receipt

ACCEPT DR1 with the explicit O_E=E^T convention. The optical/frame part,
the v=0 cancellation and the infinity/cusp C1 extension are proved above.
With the complementary RM1--8 result, the actual original K_raw has the
base C1 regularity, bounded uniformly continuous derivatives, and continuous
uniform secant required by DT4. There is no remaining raw-density geometry
gap within this scope. Combining these inputs with NC6--9 proves the
weighted transported-density derivative RO5, agreeing with equations
TM1--3 at the exact parent hash recorded above.

Its pairing with the already admitted actual cap follows from the fixed
gapped window bound and N_EP: the density remainder contributes
o(1) N_EP(H). This is the DIRECT scalar-closed row in the same transported
reference realization. Fixed C0, original centers/banks, metric word and
trace-centering derivative remain. A varying prepared b-cap, physical
gravitational cut, full state/action response and entropy are not proved.
No additional independent geodesic or thermal term should be added here.

Direct guards:20:02:10,20:02:49,20:03:51,20:05:23,20:06:44,20:08:13UTC.
Maximum interval was92seconds; no120second lapse. Allowance63% initially,
61% finally; all decisions continued above the35% stop threshold.
Own45second watcher67335 was confirmed live at20:02:11, inspected during
work through20:07:34 (61%), and stopped20:08:13, exit130. No agents were
launched. Only this new file was written. Frozen candidate, parent and NC
hashes were rechecked unchanged. No new external claims or algebra suite
were introduced; the proof uses explicit frame differentiation and bounds.
