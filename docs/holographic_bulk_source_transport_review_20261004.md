# Fixed-Plane Source Transport Review

October 4, 2026. Completed bounded internal AI analytic review, not
external peer review. Only this new document is written. Frozen files
and parent numerical implementations are not changed or executed.

## Decision

The proposed fixed-plane transport and Fourier moments are correct for
the ACTUAL `1+z` Cayley chart. At fixed physical elementary dimension,
unit primary normalization and total composite shift D=3+GK, the
required cylinder source correction is

```text
J_1=-K log(Omega) J_0,
Q_1,plane=K partial_D Q_D[J_0]|3
                   -2K B_3[J_0,log(Omega)J_0].                (1)
```

Here Q is the quadratic preparation coefficient, not the second
derivative, and B is its polarized bilinear. The correction has
nonzero total-spin components. Keeping only its angular average would
not compute the interval functional, even if global energy controls
passed.

This specifies a genuine source-induced contribution to the order-G
state tangent. The auxiliary scalar can evaluate its Fisher bilinear
without replacing the physical pair state by a coherent state. It
does not determine all interacting tangent/reference corrections or
identify a physical selected diagram.

For the stipulated OPE-projected composite, a fixed PLANE scale mu=1
adds the constant amplitude a1/4 to J_1 and retains the same logarithmic
transport term. A fixed CYLINDER scale mu=1 is another family unless
its scale/source is transported consistently. The common finite
normalization cancels in the difference between the two fixed-chart
families, under the precisely stated qualifications below. No a1 is
fitted, and no nonuniform entropy target is inferred from the old
uniform modular-energy formula.

## Fixed Geometry, Operator and Source Conventions

Let tau=s+1/2>0 denote distance into the ket Euclidean preparation;
it is minus the signed cylinder Euclidean time used in the earlier
source argument. The actual map in
[source_grid](../scripts/holographic_bulk_metric.py) is

```text
q=exp(-tau),       z=q exp(i phi),
w=i(z-1)/(z+1),
Omega=2q/|1+q exp(i phi)|^2,
ds_plane^2=Omega^2(d tau^2+d phi^2),
J_0(tau,phi)=j(s)/(2pi),
j(s)=exp(-s-1/s-1/(2-s)),       0<s<2.                         (2)
```

The reflected conjugate source defines the bra. The plane map and
interval endpoints are held fixed across G. The derivative
`dw/dz=2i/(1+z)^2` proves the Jacobian in (2). The annulus
`exp(-5/2)<=q<=exp(-1/2)` stays away from both zero and the map pole;
the transformed source has compact support and a positive Euclidean
gap from the preparation slice.

The [older compact protocol](holographic_bulk_source_compact_protocol_20261001.md)
uses `w=-i(1+z)/(1-z)`. It becomes (2) under z -> -z, or a pi shift
of the cylinder angular origin. The leading uniform source is unchanged
by that rotation, but the Fourier coefficients of a nonuniform
correction are not unchanged in a fixed angular coordinate. Use the
actual chart in (2) throughout. Its source-grid weight Omega^3 is
consistent with the area Jacobian Omega^2 times J_plane,0=Omega J_0.

For a unit scalar primary Q_G of total dimension D(G),

```text
Q_plane=Omega^(-D) Q_cyl,
integral_plane J_plane Q_plane
 =integral_cyl Omega^(2-D) J_plane(w) Q_cyl.                   (3)
```

The stipulated fixed numerical plane source is J_plane,0=Omega J_0.
Equation (3) therefore gives

```text
J_cyl,G=Omega^(3-D(G))J_0
       =J_0-G K log(Omega)J_0+O(G^2).                         (4)
```

The minus sign follows from the operator Weyl weight and is not a
choice of ket/bra orientation. Holding J_cyl fixed instead would require
`J_plane,G=Omega^(D-2)J_0`, whose derivative has the opposite sign.
These are two different G-dependent source families with the same
leading state, not two conflicting coordinate transformations.

K is the TOTAL connected shift, equal to -9/2 in the specified minimal
EFT at fixed physical Delta_phi=3/2, standard quantization and no
independent finite quartic. The [primary-source review](holographic_bulk_primary_source_review_20261004.md)
records the distinction from the formal VMFT value -9 and from a
varying one-particle mass. Those qualifications remain in force here.

## Exact Fourier-Laplace Transport

Define the same compact positive moment as before,

```text
M(E)=integral_0^2 ds j(s) exp[-E(s+1/2)],
M'(E)=-integral_0^2 ds (s+1/2)j(s)exp[-E(s+1/2)].             (5)
```

Since q<=exp(-1/2)<1, the logarithm has a uniformly absolutely
convergent Fourier series on the source support:

```text
log(Omega)=log 2-tau
           +2 sum_(n>=1) (-1)^n exp(-n tau) cos(n phi)/n.     (6)
```

All fixed finite angular/time derivatives also converge uniformly,
by exponential decay. With the convention used in the question,

```text
L(E,ell)=integral_0^2 ds j(s) exp(-E tau)
                      average_phi exp(i ell phi)log(Omega),
L(E,0)=log(2)M(E)+M'(E),
L(E,ell)=(-1)^|ell| M(E+|ell|)/|ell|,          ell!=0.          (7)
```

There is no extra factor two for ell!=0: averaging the exponential
against cos(n phi) cancels the 2 in (6). The result is real and even
in ell, so using exp(-i ell phi) gives the same moments in this
particular real, reflection-even source. Changing the Cayley angular
origin without changing the mode convention would lose (-1)^|ell|.

The bounds

```text
|L(E,0)|<=C M(E),
|L(E,ell)|<=exp(-|ell|/2) M(E)/|ell|,          ell!=0           (8)
```

follow directly from the fixed gap and positive j. Multiplication by
log(Omega) preserves smoothness, compact support and flatness at the
source endpoints. This is a continuum source with controlled angular
tails, not a finite-spin ansatz or a source pushed toward the cut.

## Physical Free-Pair Tangent: Source Part Only

In the normalized physical free scalar modes, write
`E=omega_a+omega_b`, `ell=ell_a+ell_b`, with boundary coefficients
c_a,c_b fixed by the [source argument](holographic_bulk_source_argument_20261001.md).
The leading and source-induced corrected pair amplitudes are

```text
K_ab(G)=K_ab^(0)+G K_ab^(1,source)+...,
K_ab^(0)=-sqrt(2)c_a c_b M(E) delta_(ell,0),
K_ab^(1,source)=-sqrt(2)c_a c_b [-K L(E,ell)],
|chi_1,source>=(1/2)sum_ordered K_ab^(1,source)
                                      a_a^dagger a_b^dagger|0>. (9)
```

The signs and the single identical-pair factor in (9) are correct.
The outer minus sign is the Euclidean preparation sign; the inner
minus sign is the source transport in (4). No spin-zero Kronecker
delta is allowed in the last pair coefficient. Both signs of ell
appear with equal coefficients. The correction is parity even, not
rotation invariant.

Equation (9) is an actual specified component of the physical free-pair
state correction. It uses the G=0 operator/state map at fixed elementary
dimension. It does not compute the interacting primary eigenvector,
its dressing or mixing, the reference-vacuum/algebra correction, or
the entire order-G reduced tangent. In particular, differentiating
only (9) cannot replace the dimension-derivative term in (1).

The exponential energy and spin bounds imply convergence of the
pair norm and its polynomial energy moments. Source transport does
not evade the earlier restrictions on pair amplitudes: after dividing
by c_a c_b, equal total E and ell still have equal source moments.
It is a restricted physical source correction, not an arbitrary
quadratic generator chosen to fit an entropy target.

A useful exact norm check also survives without a spin projection.
Let P=p_a+p_b, Q=q_a+q_b and Delta_phi=3/2. Summing ALL partitions
at fixed P,Q uses the binomial convolution twice and yields

```text
sum_(p_a+p_b=P,q_a+q_b=Q) c_a^2 c_b^2
                      =(3)_P(3)_Q/(P! Q!)=:C_PQ^2,
||chi_source||^2
       =K^2 sum_(P,Q>=0) C_PQ^2 |L(3+P+Q,P-Q)|^2.            (9a)
```

The factor 1/2 from the ordered two-particle norm cancels the 2
in the squared pair amplitude. This is exactly the auxiliary
one-particle norm for the transported source. Energy moments acquire
the same factor (3+P+Q) on either side. This checks the physical
source normalization without identifying their local stress tensors.
The mixed global norm with the leading uniform tangent retains only
P=Q, which is why it cannot test the nonzero-spin wedge contribution.

## Fisher Bilinear and the Nonzero Angular Modes

Use the same convention as the preceding review:

```text
D_rel=lambda^2 Q_D[J]+o(lambda^2),
B_D[J,J]=Q_D[J],
2B_D[J,H]=Q_D[J+H]-Q_D[J]-Q_D[H].                             (10)
```

The two-point modular formula of archived
[2512.11754v2, (4.8)-(4.13)](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
and the auxiliary representation of
[1705.03026v1, sections 3.2-3.3](../data/derived/holographic-bulk-gauge-source-v1/1705.03026v1.txt)
apply to these smooth nonuniform scalar sources as well. They do not
require angular invariance. Linearity of the first state tangent gives
the source contribution in (1), with coefficient -2K. Its contribution
to the SECOND DERIVATIVE of relative entropy is -4K B, not -2K B.

Equivalently let Phi_0 and Phi_log be the real auxiliary fields of
dimension 3 sourced by J_0 and log(Omega)J_0, each including ket and
bra. Then

```text
B_3[J_0,log(Omega)J_0]=integral_wedge dSigma n^a xi^b
                                            T_ab[Phi_0,Phi_log],
T_ab[u,v]=partial_(a u partial_b) v
           -(g_ab/2)[partial u . partial v+3uv].               (11)
```

The symmetrization has weight 1/2, and T[u,u] is the ordinary
canonical stress. A code returning the entire cross term of the
quadratic energy returns 2B; it must then multiply that result by -K,
not by -2K again. The auxiliary mass squared is 3, not the physical
mass squared -3/4. Its coherent representation computes the bilinear,
not the physical pair stress pointwise.

There is no rotational selection rule reducing (11) to ell=0.
Global norm and global-time energy cross terms with the uniform
state do project onto ell=0, but the fixed interval wedge does not.
For a concrete check put R=r/sqrt(1+r^2), alpha=2 atan(a), and
`beta=acos(cos(alpha)/R)` where r>=cot(alpha). On the initial slice
the wedge Killing weight is proportional to
`W(phi)=R cos(phi)-cos(alpha)`, for |phi|<beta. Its first cosine
moment is

```text
integral_(-beta)^beta W(phi)cos(phi)dphi
             =R[beta-sin(beta)cos(beta)] > 0,       beta>0.    (12)
```

Thus even the ell=1 radial/mass cross term can survive. The actual
source has `L(E,1)=-M(E+1)!=0`. This does not by itself give a
numerical value for its integrated contribution, but it decisively
invalidates an assumed angular projection of the wedge calculation.
The odd sine modes vanish by reflection symmetry, not all nonzero
angular modes. A global-energy normalization test alone cannot detect
their erroneous omission.

## Feasibility and Continuum Control

The actual source satisfies `||log(Omega)||_infinity<infinity` on its
compact support. In the auxiliary direct kernel the positive real
initial-slice denominator obeys

```text
2[sqrt(1+r^2)cosh(tau)-r cos(phi-source_phi)]
              >=2 sqrt(1+r^2)[cosh(1/2)-1].                  (13)
```

This bounds the nonuniform logarithm-weighted field and its derivatives
by the same normalizable powers as the uniform field. At D=3,
Phi=O(r^-3), partial_r Phi=O(r^-4), and fixed angular derivatives
are O(r^-3). Center regularity is unchanged. The resulting canonical
energy and polarized wedge energy converge absolutely. Positivity of
the auxiliary canonical energy at this mass also gives
`|B[J_0,H]|<=sqrt(Q[J_0]Q[H])`. Together with (8), these facts
justify direct-kernel and full-angular Jacobi representations without
asserting a numerical truncation is a theorem.

Take the source and mode integrals on their fixed gapped continuum
domain, retain the complete angular source, and remove radial/mode
cutoffs with these bounds. No limit sending the preparation gap to
zero is included. The sign of B is not determined merely by positivity
of Q: the second source log(Omega)J_0 has both signs.

## Point-Split Scale Transport

Use the conditional OPE prescription already specified in the
[primary-source review](holographic_bulk_primary_source_review_20261004.md):

```text
gamma=D-3=GK+O(G^2),
T_(chart,mu)=(C_OOQ/sqrt(2)) mu^(-gamma) Q_chart,
C_OOQ^2=2+G a1+O(G^2).                                      (14)
```

It requires an isolated scalar branch, subtraction of all lower terms
surviving the angular projection, and a fixed finite subtraction
convention. It is a renormalized OPE-distribution statement, not an
operator-norm limit or an unrenormalized expansion uniform in
G log(epsilon). The a1 input must be the frozen full minimal-EFT OPE
coefficient in this convention, not a fitted normalization or a formal
VMFT substitute.

At fixed numerical plane scale mu_p, coupling J_plane,0 to (14)
gives the effective unit-primary cylinder source

```text
J_eff,cyl=J_0 {1+G[a1/4-K log(mu_p)-K log(Omega)]}+O(G^2).
                                                                    (15)
```

Therefore

```text
Q1_OPE,plane=K partial_D Q_D[J_0]|3
          -2K B_3[J_0,log(Omega)J_0]
          +(a1/2-2K log(mu_p))Q_0.                            (16)
```

In particular mu_p=1 produces exactly the parent's proposed additional
a1/4 amplitude with the same nonuniform logarithmic correction.
This is not the exactly unit-normalized source family, although it
has the same G=0 state.

To check the scale sign independently, a small proper separation obeys
`epsilon_p=Omega epsilon_c` to leading order. Preserving the product
mu epsilon requires

```text
mu_c=Omega mu_p,
T_(plane,mu_p)=Omega^(-3) T_(cyl,Omega mu_p).                  (17)
```

The exponent 3 in the second line is the engineering dimension of the
renormalized product when its scale is also transported. Indeed the
right side is proportional to
`Omega^(-3)(Omega mu_p)^(-gamma)Q_cyl`, which equals the left
side's `mu_p^(-gamma)Omega^(-D)Q_cyl`. At equal CONSTANT numerical
scales instead, the operator carries the full primary weight D.
Confusing these two rules would erase or double-count the log(Omega)
term.

A fixed cylinder OPE scale mu_c=1 and fixed cylinder source J_0
correspond, in the engineering-weight description, to plane source
Omega J_0 but a POSITION-DEPENDENT scale mu_p=1/Omega. It is not
the fixed-plane, constant-mu_p=1 prescription. Local scale transport
is a way of representing the same chosen OPE operator; allowing extra
finite local counterterms depending on that scale would require their
own matching and is not silently permitted here.

## Which Difference Is Scheme Independent

For the two unit-primary families with the same leading J_0,

```text
Q1_unit,plane-fixed-Q1_unit,cylinder-fixed
                    =-2K B_3[J_0,log(Omega)J_0].              (18)
```

For the OPE-projected families at equal constant numerical scales
mu_p=mu_c=1, the same difference holds: the a1 Q_0/2 term cancels.
More generally their difference at constant scales is

```text
-2K B_3[J_0,log(Omega)J_0]
                    +2K log(mu_c/mu_p)Q_0.                  (19)
```

The invariance meant here is under a COMMON finite multiplicative
operator/source normalization, or a common constant scale change:
both answers receive the same multiple of Q_0. It is not invariance
under arbitrary independent finite source redefinitions in the two
charts. Nor does a nonzero (18) violate coordinate invariance: it
compares different fixed-source families. Describing ONE physical
family in the two charts, transporting its source AND OPE scale,
gives identical functionals by (3),(17).

This cancellation makes the fixed-plane-minus-fixed-cylinder
diagnostic independent of the finite number a1 within the common
scheme, while the individual OPE targets still require that unfitted
number. Changing the elementary-mass prescription, the primary
branch, or a physical contact coupling changes the problem and is
not covered by this limited scheme invariance.

## First Law and the Physical Limits of the Result

The source correction in (9) breaks rotation invariance at order G.
Thus the previous relation
`K_interval=2(1-alpha cot(alpha))E_global` cannot be reused for the
transported family. Its order-G nonuniform energy density and possible
state-path contribution to interval modular energy require the
appropriate stress Ward calculation. This review supplies Q only.
For a nonidentity primary `<T Q>=0` still eliminates the linear
boundary stress response; that fact does not determine the quadratic
nonuniform interval modular energy or entropy.

Relative entropy's quadratic preparation coefficient depends only on
the first density tangent, so (1) is insensitive to pure second-path
acceleration changes at fixed reference. This does not set the forced
quadratic physical metric j to zero. In a generalized-entropy ledger,
its fixed-X area term and state/metric contributions must still satisfy
the constraints and first law together. The reference renormalization
conditions here remain fixed physical elementary dimension, fixed
unit primary norm, the same vacuum subtraction, and the common
operator/source prescription. They are not computed by source
transport.

An O(G) change of source first alters an already order-G gravitational
bilinear h^2/G or leading physical shape term at order G^2. The
order-G cross variation of the LEADING Fisher functional, however,
is precisely the nonzero source/state term in (1). Its physical free
pair representative is given by (9). It is therefore more than an
arbitrary auxiliary fitting parameter, but less than the full
interacting d1. Identifying a numerical auxiliary energy with a
particular physical local matter diagram would go beyond this result.

## Remaining Original-Contour Gates

The smallest useful calculation is the parent's proposed full-angular
evaluation of the bilinear in (11), with independent direct-kernel and
mode representations and the coefficient normalization in (10).
This determines the specified source component; it does not require
or justify repeating the earlier finite-matrix Hessian checks.

Before returning this component to the original reconstruction, the
following remain necessary:

1. Match the interacting operator in the paper's fixed-plane path
   integral (4.2) to the chosen unit-primary or OPE-projected composite,
   including its finite scale and contact subtractions. A leading
   dimension and an auxiliary two-point representation are not that map.
2. Insert the source correction on either leg of the same original
   modular quadratic form, retaining its directed continuation and
   contacts. The factor two in (1) accounts for these two linear source
   insertions; do not add them again as an independent correction.
3. Use the unprojected angular source when comparing the physical
   initial-constraint, cap, join, gauge-boundary and surface terms.
   Axisymmetric calculations from the previous uniform family do not
   qualify this nonuniform state correction by assertion.
4. Keep the independently unresolved physical covariance/diagram map,
   fixed-surface quadratic metric and matter pieces, and the matched
   boundary completions. The established finite gauge/shape identities
   do not turn this source correction into their missing full sum.
5. Establish any common contour/cutoff or cocycle/derivative limits
   actually used in that identification. The present fixed-gap source
   estimates and auxiliary bulk integral do not close those different
   limits or the separate affine-state comparison.

No numerical source-transport computation or new literature search
was performed here. The result is an analytic feasibility and
normalization qualification with an explicit source component, not
a completed order-G physical bulk reconstruction.

## Parent Implementation Read-Only Check

The parent subsequently supplied the frozen
[protocol](holographic_bulk_source_transport_protocol_20261004.md),
[implementation](../scripts/holographic_bulk_source_transport.py) and
[report](../data/derived/holographic-bulk-source-transport-v1/report.json).
They were read, not executed. The logarithmic moments use (7), the
nonzero cosine modes include both angular signs, and the direct kernel
uses the actual `1+z` map. The finite-D transported source is
Omega^(3-D), so its difference quotient must approach
`partial_D Q_fixed-cylinder-2B`; the code uses that target before
multiplying by K. The polarized stress and the distinction between B
and 2B also agree with (10)-(11).

The report records seven passing gates and
`B=-6.175940859254939e-7`, hence the source correction
`-2K B=-5.558346773329445e-6` at K=-4.5. Its 55.2937 percent
omitted-angular error is consistent with the analytic obstruction
in (12). The reported fixed-plane primary and OPE targets retain
their scheme qualifications, and the OPE intervals propagate only
the upstream a1 interval, not a complete quadrature/error certificate.
No nonuniform entropy, complete interacting tangent or physical-diagram
claim is inferred from those numerical gates. The proposed separate
physical pair-norm and RG controls can test (9a),(17)-(19); no pending
test result is assumed here.

## Read-Only Provenance

Primary passages used are the versioned modular-source and auxiliary
scalar derivations linked above; the preceding review records the
binding and finite-OPE source conventions. The actual chart was
checked against the frozen source implementation rather than inferred
from the older rotated protocol. SHA256 values:

```text
scripts/holographic_bulk_metric.py
49b405c232941d0334082f2c866b1a84cb96d3da34b95004c955856b999c1dd9
docs/holographic_bulk_source_compact_protocol_20261001.md
7449fc597c5642dc64cf03df6323628384d0bd85f75a5b34c82e89ebb2b27293
docs/holographic_bulk_source_argument_20261001.md
d6b3293d93775bb08392a1bba78253c16c12c2ea9c53c80d97b2707f81fc7d18
docs/holographic_bulk_primary_source_review_20261004.md
3fb2225efc0c358a5e6a631eed05ff60f3929d2a629b7500328564885fa5895f
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
data/derived/holographic-bulk-gauge-source-v1/1705.03026v1.txt
3224d3c14d5d51006e86cda0cfc4500430aa0135a89574e2f2e2ef69b6ac6292
scripts/holographic_bulk_source_transport.py
2ba06a6ebaf6cf49b9fb52bc73b395fd062b1e8bfd03819a54c530313f4c2f35
docs/holographic_bulk_source_transport_protocol_20261004.md
617f0a070e5f8f1d3b20251ba13f0fb139b9a323a3d334ea5f53be0b65711c19
data/derived/holographic-bulk-source-transport-v1/report.json
e763b630b039a9be9b91f10896afb36ce58c5c5bd85a83c6118539a211967b06
```
