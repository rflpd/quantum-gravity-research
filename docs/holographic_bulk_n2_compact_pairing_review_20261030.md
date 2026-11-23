# Compact n=2 full harmonic pairing

2026-10-30. FINAL: actual compact-cutoff theorem proved, including coherent
full heat limit. Conditional global-gluing receipt only. No agents.
Scope: arbitrary smooth compact INTERIOR target cutoff of the actual
whole-source K, not removal of that cutoff or a physical ordered cut.

## CP1. A buffered compact critical atlas includes the support endpoints

Keep the original two cells, both unwrapped banks, a=sqrt(2)-1,
R=.4 and g=tanh(.25)/2. Critical labels obey
r_f=2|a^2-zeta^2|/(sqrt(3)a), r_f<=R, |Im zeta|>=g.
The C2/C3 critical-image proof applies to this entire CLOSED set, not
just the nonzero-weight witness. It is compact and its image is injective.
The fold criterion is nonzero because x cannot vanish: at x=0,
r_f>=2a/sqrt(3)>a>R. Thus its critical restriction is an immersion.

Choose fixed R<R_+<a and 0<g_-<g. The enlarged closed critical set
r_f<=R_+, |Im zeta|>=g_- is still compact, injectively immersed and
entirely ordinary fold. The original closed set is inside the relative
interior of this enlarged surface. This is an extension of the GEOMETRY
for an atlas, not an extension of the physical source. In particular the
points r_f=R and |Im zeta|=g have honest surrounding fold charts.

Finite cells and bank/x-sign components give disjoint compact critical
images in the common target. Injectivity and compactness imply positive
distance for distinct such closed components. More generally, for any
fixed positive separation of labels, compactness of the pair set and
injectivity give positive separation of their images. This latter fact,
not a claim that arbitrary overlapping atlas patches are separated,
excludes remote-sheet accumulation near the diagonal.

There is a tubular neighborhood over the original closed critical set,
inside this buffered embedded surface. The fold's two-preimage side fixes
a smooth normal coorientation N and signed distance v there. The actual
unit geodesic velocity T is single-valued and smooth on the surface by
the critical-label inverse. Extend T by normal parallel transport and
set q=T tensor T. These are COMMON fields for all patches on a component;
the construction does not sum or average different unit polarizations.

## CP2. Actual source endpoints, not hard truncations of fold amplitudes

The original tau is W2,infinity after its unchanged zero extension above
R; tau and tau' match there. The cap has its actual smooth flat zero
extension at |y|=g. T1--T6 therefore apply uniformly on the buffered
finite charts, including their intersections with these support faces.
The scalar pushforward includes both nearby preimages with these weights;
no artificial indicator of r_f<R or an endpoint delta is substituted.

For the preparation coefficient choose T_+>log R and extend the same
zero weight a_t above log R. Then
B(s,X)=sqrt(2) integral_s^{T_+} a_t J(t,s;X)^* grad L(E(t,X)) dt
is identical to the original row for s<=log R and is zero for s>log R.
J(s,s)=0 still removes the moving-lower-endpoint term. The T6 argument
thus proves W1,3/2 of B on full compact label neighborhoods and of its
critical restriction, including across r_f=R. No truncation of B at
that face with an unproved Sobolev trace is used. All actual scalar ends,
centers and the global scalar potential L remain in this expression.

## CP3. Uniform actual coefficients and the remaining regular patches

Fix any chi in C_c^infinity(H3) in the common smooth target. Its support,
the buffered critical image and the compact endpoint images used to
compute B are all contained in some compact INTERIOR set C. Supported
label preimages of a compact target set are compact: in normalized cell0
the forward map is asymptotic to identity at horizontal infinity and
U/r is positive on compact label closures, so neither horizontal infinity
nor r=0 maps into an interior compact set. For cell1 first apply its fixed
target isometry. There is no global inverse assumption. A finite cover
therefore accounts for every critical and regular preimage relevant here.

The T2--T6 proof is local on arbitrary such fold charts, not dependent on
the witness's exact coordinates. Its constants can be maximized over the
finite cover and the compact center set. Global L is kept throughout;
the unchanged scalar tails and other cells enter its controlled local
homogeneous part. At regular labels meeting another fold image, T4 uses
ordinary change of variables and L in W2,3/2; at critical labels the
critical-image injectivity identifies the same fold in its particular
solution. No unproved Hessian trace along an endpoint path is required.

Use, conservatively, the uniform Holder exponent alpha=1/4 for B. Its
normal coefficient error is O(v^(-3/8)), which lies in L^(5/2) because
(3/8)(5/2)=15/16<1. Critical tangential coefficients are W1,3/2, so their
tangential divergences multiplied by v_+^-1/2 are L3/2. All smooth frame,
connection and volume factors have bounded derivatives on this cover.
Regular preimage coefficients are W1,3/2 by the full-label T6 statement;
their divergences are L3/2. Scalar stress is L3/2 locally as well.

Thus, after the retained localizations, the EXACT chi K has a finite
decomposition
    chi K = sum_c L_c rho_c + div A + A0,
    <L_c rho,h> = -integral rho q_c:nabla_(N_c) h dV,
with rho_c in every Lq,q<2, A in L^(5/2), A0 in L^(3/2), all compact.
Each index c refers to an embedded critical component; all its atlas
pieces use the common CP1 fields. In particular rho_c is in L^(5/3),
the conjugate exponent to5/2. This statement includes points where the
physical amplitude vanishes at a support face; it does not excise them.

## CP4. Exact cutoff identities and overlap independence

For smooth theta and coefficient tensors, distribution multiplication gives
    theta div A = div(theta A) - (d theta) contracted A,
    theta L rho = L(theta rho) - rho (N theta) q.
The second terms are retained. The first belongs to L3/2 for compact
A in L5/2; the second does because rho is L3/2. Tangential partition
derivatives give the analogous v_+^-1/2 (partial_y theta) C_i term in
L3/2. The same identities apply to the original chi, not only to atlas
partitions. Summing a subordinate partition uses sum theta=1 and sum
d theta=0; it does not delete any individual physical contact or edge.

CP1 gives a common normal/velocity extension on overlaps. If another
smooth unit extension agrees on the critical surface, its difference
from this one is O(v); changing q or N therefore changes the leading
first-order coefficient by O(v rho)=O(v^(1/2)) times bounded amplitude.
This is an L5/2 error plus the retained lower-order terms. One may instead
fix the common extension throughout, avoiding this change altogether.
No incompatible off-surface polarizations are silently combined.

## CP5. The full kernel estimate survives mixed atlas pieces

Scrutiny of P2 uses the operator on tensor sections, with covariant
derivatives on the KERNEL, not on the external q coefficients. Locally,
G=P0^-1=Delta^(1/2) PT/(4pi d)+H, with mixed second derivative of H
bounded by C/d. The full parallel trace reversal is retained. For points
in the same tubular component, q=T tensor T is one smooth unit field:
    q(x):(I-g tr) PT q(y) = (T(x).PT T(y))^2-1 = O(d^2).
Covariant first derivatives of PT and Delta^(1/2) are O(d), second
derivatives bounded. Multiplying the scalar differentiated 1/d kernel
therefore gives C/d, including the terms with derivatives of PT.
The distributional diagonal contact has coefficient q:(I-g tr)q=0.
This is the full P0 inverse, not a trace/tensor principal-symbol pairing.

The same argument applies to TWO different partition amplitudes on
overlapping charts: the common q,N are unchanged. For pairs outside a
fixed diagonal neighborhood the full differentiated kernel is smooth on
C times C. If source neighborhoods belong to distinct components, choose
their tubular widths using the positive compact separation of CP1; their
cross kernel is likewise bounded. Thus all mixed leading terms are
controlled, without an assumption that overlapping charts are separated.

P3/P4 now give a finite continuous full pairing. One convenient sufficient
finite collection is
    sum_c ||rho_c||_(5/3) + ||A||_(5/2) + ||A0||_(3/2).
On fixed compact C, L5/3 controls both required L6/5 and L3/2 norms.
Leading-leading uses HLS with kernel1/d; leading-div A uses the full
order-zero operator nabla D_H div on L5/2, including its contact;
leading-A0 uses the order-one kernel d^-2. R=div A+A0 belongs to H^-1,
so its full R--R form is finite as well. Finite different cutoffs chi,psi
can be treated on their common compact union and polarized. No positive
H1-dual statement or nonzero-coefficient premise is used.

## CP6. Coherent limits and their precise contact qualification

Approximate the densities in L5/3, A in L5/2 and A0 in L3/2, using the
same smooth unit fields and full D_H. CP5 proves convergence of every
term and hence the entire compact pairing. These are approximations of
the localized distribution, not changes to its physical radial profile.
Distributional identities CP4 and agreement on smooth sources show
independence of the finite partition and of the coherent decomposition.

The single full heat cutoff D_e=exp(-e^2 P0)D_H has the same limit.
For leading-leading terms the differentiated heat parametrix gives the
P3 bound C/d uniformly in e, because the common polarization supplies
d^2; the subleading heat coefficients and off-diagonal smooth terms are
retained. Dominated convergence and HLS apply to all mixed atlas pieces.

For a compact div A term, w=D_H div A lies in H1 globally and W1,5/2
locally. For a compact A0 term it lies in H1 globally and W1,3 locally
(the local order-one inverse kernel maps L3/2 to L3). These facts use
the full elliptic inverse and include its distributional contact. On a
neighborhood of the leading density supports, localize w with a cutoff
equal to1 on a larger neighborhood. The localized part is in the stated
W1,p space; the smooth heat semigroup converges strongly there, with
uniform boundedness. The remaining H1 part is positively separated from
those supports and its heat contribution tends to zero in local W1,p
by the short-time off-diagonal Gaussian estimate. Thus
nabla D_e div A -> nabla D_H div A in local L5/2 and
nabla D_e A0 -> nabla D_H A0 in local L3.
Pair against rho in L5/3 and L3/2 respectively. R--R converges on the
global H^-1/H1 scale. This establishes the common heat limit for the
ENTIRE compact-cutoff source, not just its special leading self-pair.

Qualification: bare diagonal excision of an off-diagonal formula is NOT
a justified whole-source regulator. Only the leading rank-one diagonal
contact cancels. The mixed order-zero operator nabla D_H div can retain
a contact, which a point-splitting prescription must restore with the
same distributional normalization. Source approximation and the single
full heat cutoff above do so. Independent trace/tensor regulators or an
arbitrary finite contact subtraction are outside the proved class.

## CP7. Original center pairs and the resulting compact theorem

All estimates are uniform over each original compact center set. Its
fixed smooth source measure has finite total variation. One may therefore
integrate in centers in the coefficient spaces and in the continuous
bilinear form above; Fubini/Bochner continuity preserves the prescribed
same-center scalar pair inside each B and the original center-pair measure
in the two-source pairing. No independent replacement of its scalar legs,
branch labels or fixed C0 has occurred. A finite sum of cells and banks
uses their one common target and the already proved mixed terms.

PROVED: for every smooth compact INTERIOR target cutoff chi, the actual
full n=2 source chi K has a finite full harmonic pairing, with all supported
critical-image components, endpoints, regular preimages, minimal stress,
partition derivatives and mixed terms retained. Smooth-source convergence
in CP5's coefficient spaces and a common full heat cutoff give the same
value. The analogous bilinear assertion holds for any two such cutoffs.
No nonzero/sign certificate, positive H1-dual assertion, global cutoff
removal, ordered/RT interpretation or entropy claim is required or proved.

## CP8. Independent G1--G5 gluing-candidate receipt

Read the complete parent candidate at exact SHA256
c81c78fe9297d3d46a8275cc0badd4c5a3875e35fa9f7056e77fd955f36b8ee3.
ACCEPT its conditional theorem, including G4's coherent heat conclusion.
The actual exterior H^-1 hypothesis is NOT established in this review.

G1: the second cutoff is necessary. A=zeta S is separated from R,
whereas S itself need not be. CP3 proves local H^-1 off the entire compact
critical image. The compact leading coefficient is L3/2, so divergence
belongs to H^-3/2 by H3/2 -> W1,3; thus s=7/4 is safely sufficient.
The compact-atlas hypothesis, including its heat limit, is CP1--CP7 above.

G2: the admitted complete inverse estimate and its self-adjoint dual give
the interpolated H^-s -> H^(2-s) bound. Thus u=D A is L2. On a compact
annulus separated from supp A, interior elliptic estimates control every
finite derivative of u by its global L2 norm. Choose eta zero near A and
one on supp R, with derivatives on that annulus. Then
P0(eta u)=[P0,eta]u is globally L2, and eta u is L2; the complete elliptic
domain yields eta u in H2. This proves the proposed mixed duality without
assuming decay or H1 regularity through the fold. The compact B term is
independently H^-1 and needs no separation argument.

G3: differences of the permitted cutoffs are regular compact H^-1 pieces
away from the critical image. Their resolvent pairings agree with CP5,
so expansion proves partition independence. Supported approximations can
preserve the A--R gap by multiplying smooth approximants by fixed buffer
cutoffs; no unqualified globally heat-smoothed support assertion is needed.

G4: for the separated term, apply the short-time kernel derivative bound
to compact H^-s input by duality in its source variable. Since s<2,
two source derivatives suffice for a bound (one may use more). One output
derivative controls H1. The result is a power of t^-1 times
exp[-dist(x,supp A)^2/(C t)]. On supp eta the distance has a positive
lower bound. Its squared spatial integral is finite on H3: exponential
volume growth is dominated by this Gaussian. Integrating0<t<e^2 gives
O(e^N) for each fixed N, in H1, with constant times ||A||_H^-s.
This proves the claimed separated heat estimate. The remaining H^-1
terms use strong semigroup convergence; the compact singular term uses
CP6, with its mixed contacts intact. No independent-sector subtraction
or physical-cut interpretation follows from these conditional estimates.

## Final receipts and operations

Read checkpoint heads; full P1--P7, T1--T7, C1--C7 and FM1--FM5.
P:9b8ad7737e73d0b216ad01a3077d401ffcf3421a3330cdc6de10daf44ac548eb.
T:66b7d8a7ec4063f07028d3e0cd8227bebb06191c326325c7b01f035b7688a95d.
C:1f0535591fce9809585a01022258a7b99903ec33edb1af9bf82e2b94f51df494.
FM:989f4c1da7dab01f9f9081cf656414e325cb5194f2312de575e787a59eb652b7.
CF1--CF6 reread in full during this batch:
8f296a4a7e1007d7edaa6306243359ce675c5bba006e6bf7b669dd56ca5608b2.
Direct09:56:40.396708 UTC52%;09:57:33.797879 UTC52%.
Direct09:59:18.061469 UTC52%, gap104.263590 s;
09:59:56.248402 UTC52%, gap38.186933 s;
10:02:46.598904 UTC52%, gap170.350502 s, VIOLATION while drafting CP3--5.
This active-research cadence lapse is retained; the watcher does not cure it.
10:03:24.010871 UTC52%, gap37.411967 s;
10:03:54.108963 UTC51%, gap30.098092 s;
10:05:55.404925 UTC51%, gap121.295962 s, a SECOND VIOLATION.
10:07:12.419586 UTC51%, gap77.014661 s;
final10:07:46.318954 UTC51%, gap33.899368 s.
Maximum direct interval170.350502 s; both intervals over120 s are
explicitly recorded above. All other direct intervals were at most
104.263590 s. No threshold/unknown occurred; reserve30%, stop35% unchanged.
Own watcher44505 confirmed live09:56:41.475938 and repeatedly inspected
through its last10:07:27.088747 sample, all continue. Stopped10:07:46 with
confirmed exit130. Research and owned processes ended before10:10 UTC.
No agents, external literature, scripts, tests or frozen-file edits.
Only this review was written; its final hash is reported separately.
