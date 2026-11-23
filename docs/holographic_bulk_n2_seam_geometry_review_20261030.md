# n=2 original seams and compact singular-source separation

2026-10-30. FINAL; geometry, trace-quotient scope and controls complete.
Sole new file; no agents. Deadline10:45 UTC.
Parent read in full at SHA256
aa9eeddffd3ba3a44905a0cf86796b280913e2446fd13e7c8f1a27342d762ab0.

## SG1. Bulk seam identification from the actual AT atlas

Let v=u/2, phi=Theta/2 and s be the AT normal distance from RT, so
g=ds^2+sinh(s)^2 dphi^2+cosh(s)^2 dv^2. In the common q_dev target,
    U=exp(v) sech(s), Z=exp(v) tanh(s) exp(i phi).
Direct substitution gives (dU^2+|dZ|^2)/U^2=g; its boundary coordinate
is exp(v+i phi)=exp[(u+i Theta)/2], exactly q_dev. Conversely
exp(v)=sqrt(U^2+|Z|^2), sinh(s)=|Z|/U, phi=arg Z off RT.
The fixed boundary Mobius map a(q_dev-1)/(q_dev+1) recovers AT's
uniformizing boundary coordinate. Thus the assertion is a bulk isometry
statement, not an inference about seams from boundary angles alone.

Right interval faces have Theta=2pi k, hence phi=pi k. They are the
two geodesic HALF-planes in Im Z=0, with Re Z positive or negative.
Complement faces have Theta=(2k+1)pi, hence phi=pi/2+pi k, and are
the two half-planes in Re Z=0. Their common RT geodesic is Z=0,U>0.
Cell0 is Im Z>0 and cell1 is Im Z<0. Lower cell0 -> upper cell1
crosses the negative real half-plane; lower cell1 -> upper cell0 crosses
the positive real half-plane. Complement transmission stays within its
same cell. This retains the AT right-cycle sign and original bank labels.

## SG2. A uniform analytic lower bound on the entire critical image

Write q_dev=b+i c, t=|q_dev|^2, A=|q_dev^2+1|^2 and D=3t^2+1.
The exact critical formulas give
 U=sqrt(3) sqrt(t) A/(2D),
 Re Z=b[3(t-1)^2+4b^2]/(2D),
 Im Z=c[3(t+1)^2-4c^2]/(2D).
Both square brackets are at least A>0. Therefore
 |Re Z|/U>=|b|/sqrt(3t), |Im Z|/U>=|c|/sqrt(3t).
Meanwhile y=4abc/A and r_f=8at/(sqrt(3)A), so
 |bc|/t=2|y|/(sqrt(3)r_f)>=2g/(sqrt(3)R).
As |b|/sqrt(t),|c|/sqrt(t)<=1, each is at least the last lower bound.
Consequently BOTH seam-plane distances obey
    d>=delta:=arsinh(2g/(3R))>0.
Here R=.4 and g=tanh(.25)/2 are the original constants. No quadrature,
new source margin or strict-interior-weight assumption is involved.
The inequalities include r_f=R and |y|=g and both replica cells.
Also d(critical image,RT)>=arsinh(sqrt(2)*2g/(3R)).

## SG3. Cell assignment and an independent full-path check

The critical-image quadrants are: cell0 bra (++), cell0 ket (-+),
cell1 bra (--), cell1 ket (+-), with signs ordered (Re Z,Im Z).
Both x-sign critical components in each bank obey the same assignment.
The separation proof above does not infer anything about regular points.
The following ADDITIONAL exact Roberts calculation checks those paths.

At arbitrary original radius r set lambda=r^2/r_f^2 and
H=1+r^2|q''/q'|^2/4. The forward map has the exact components
 Re Z=b(1+lambda alpha)/H,
 Im Z=c(1+lambda beta)/H,
 alpha=[3(t-1)^2-4b^2]/(3A),
 beta=[3(t+1)^2+4c^2]/(3A)>0.
Here alpha+1/3=4(t-1)^2/(3A)>=0. Since r_f>=4|y|/sqrt(3),
lambda<=3R^2/(16g^2)<3 on the ENTIRE original support0<r<=R.
The last strict inequality is R<4g=2tanh(1/4); for R=2/5 this follows
already from exp(1/2)>3/2. Thus 1+lambda alpha>=1-lambda/3>0.
Both target signs equal the corresponding signs of b,c for every point
of every retained original geodesic segment, not just at the fold.

This establishes sector confinement of these n=2 scalar source endpoints
and preparation paths at the actual R,g. It is not based on the location
of the critical image; it fails as a general inference for larger radial
support or arbitrary perturbed geometries. The elementary formulas were
checked against the full Roberts map in the accompanying exact control.

It does NOT confine the whole completed K to a single source sector:
the full scalar potential propagates between banks/cells, and its minimal
stress is not restricted to a preparation path. Each B still contains
the FULL L and both scalar endpoints with original center weights.
Regular pieces near seams and all cross-cell pairings must be retained.
Sector signs alone would not prove uniform hyperbolic separation of the
noncompact support. SG3a independently supplies the needed quantitative
ratios and strengthens this conclusion for the actual retained paths.

## SG3a. Stronger uniform gap for the entire retained path support

The preceding full-radius calculation gives more than signs. The exact
q derivative obeys |q'|=A/(4a sqrt(t)), and U=r|q'|/H. Therefore
 |b|/(r|q'|)=|y|sqrt(t)/(r|c|)>=g/r,
 |c|/(r|q'|)=|y|sqrt(t)/(r|b|)>=g/r.
Combining these identities with SG3 yields, for ALL original supported
labels0<r<=R and |y|>=g in both cells,
 |Re Z|/U >= (g/R)[1-R^2/(16g^2)] =: d_R>0,
 |Im Z|/U >= g/R =: d_I>0.
The bracket is positive by the already proved R<4g. Hence the entire
scalar endpoint AND preparation-path support is at least
delta_path=min(arsinh(d_R),arsinh(d_I))=arsinh(d_R)>0
from the UNION of seam planes, uniformly even in the Gaussian tails
and as r approaches zero. This strengthens SG3's sign-only conclusion;
it follows from explicit ratios, not from compactness of the critical set.

For the original interior distributional source, mu vanishes on the
open hyperbolic delta_path seam collar. The preparation P also vanishes
there: its forward FM row and every derivative of a compact test h
are evaluated only at these retained paths. Differentiating a supported
coefficient distribution does not enlarge its support. This conclusion
keeps all endpoint integrations and the full L in B; it does not set B
to zero or remove cross-cell scalar propagation. The completed source
K=sqrt(2)S(L,L)-P can still be nonzero in that collar through scalar stress.
No boundary-charged observable or physical edge contact is declared zero.

## SG4. Retained source partition inside the actual cells

Let C be the entire supported critical image. SG2 permits smooth compact
cutoffs chi_j equal to one near its quadrant components, with supports
strictly inside their respective quadrants and at distance at least
delta/2 from the seam union, after choosing sufficiently small buffers.
Existence follows from compactness and the explicit gap, including all
closed r_f=R and cap faces. The cutoff neighborhoods can be disjoint
between quadrants. A partition within one quadrant handles its two
x-sign components without requiring their artificial pieces to be disjoint.

Set A_j=chi_j K and R=(1-sum_j chi_j)K as DISTRIBUTIONAL products.
The compact theorem gives each A_j in H^-s, for example s=7/4, with its
coherent local full-kernel pairing. The completed exterior theorem gives
the exact R in H^-1; differences between these cutoffs and its earlier
critical cutoff are compact regular H^-1 terms. Retain
chi div B=div(chi B)-(d chi) contracted B throughout. Cutoff derivatives
lie away from C and remain part of the regular remainder, not discarded
face charges. The full scalar inverse inside every coefficient stays fixed.

This is a source partition suitable for a rough-source seam argument:
every singular support is compact inside an actual open cell, while the
regular remainder may meet any seam or RT neighborhood. Source sectors
do not prohibit cross-cell kernel contractions or induced seam data.
Common frames transport all tensor slots; scalar centers change the
amplitudes, not C or the geometric buffers, so the partition can be used
uniformly for the original center pairs. No source sign certificate enters.

## SG5. The actual trace quotient retains RT corner compatibility

The original two half-space cells are Im Z>0 and Im Z<0. Subdividing
each at its complementary Re Z=0 face gives four right-angle wedges.
Use one smooth tensor frame through RT, or AT's equivalent transported
frames. Across the right faces the sheet permutation is SG1's cycle;
across the complement it is the identity. Outward conormals oppose,
while common-frame tensor traces agree. AT's two cell transitions are
normal rotations by pi, with tensor slots transported in both indices.

For these ACTUAL wedges, SC1--SC2 apply: finite summed H1 energy with
matching open-face traces is precisely restriction of global proper H1.
The smooth-frame logarithmic cutoff at RT removes a possible weak
derivative defect; it does not introduce an independent RT trace value.
Thus V is the global proper full-tensor H1 space on this smooth cover.
Let V_D be its closed kernel of trace on both COMPLETE seam planes.
Equivalently it is the zero-extension sum of proper H0^1 spaces on the
four wedges. The interface space is B=V/V_D with quotient norm, or the
image of the actual trace map endowed with that norm. It is not the
unrestricted product of half-face H1/2 spaces with their separate norms.

For clarity, near a compact RT segment flatten a wedge and use distances
r,r'>0 on its adjoining faces and axial coordinates z,z'. In a common
smooth frame, its H1/2 boundary trace includes cross-face terms comparable
to
 integral |f_1(r,z)-f_2(r',z')|^2
          /[(r+r')^2+(z-z')^2]^(3/2) dr dr' dz dz'.
Independent smooth constants disagreeing near RT give logarithmic
divergence after the axial difference is integrated. Separate face norms
miss this obstruction. It is encoded by the quotient, not repaired by
assigning an arbitrary pointwise value on the codimension-two edge.

Read the full rough-seam candidate at working SHA256
1d7bb6c69996d65d294a5ecef7d76f66bc97e1dc8fac3556a2cfedd51e111c05.
ACCEPT RS1's geometric/domain identification and RS2's separated-support
premise at that version. The remaining rough inverse, induced-source,
heat, canonical-contact and bilinear identities are the complementary
operator review's task; no independent acceptance of those is claimed here.

## SG6. Final verdict, controls and exact read scope

ACCEPT the entire parent seam-separation candidate at its opening hash.
SG1 supplies the bulk coordinate verification it requested; SG2 supplies
an explicit positive lower bound for every closed critical component.
SG3/SG3a additionally prove the actual full-path uniform seam collar by
an independent arbitrary-r map calculation. SG4 keeps the exact source
partition, and SG5 identifies the original corner-compatible trace quotient.
No equation correction to the frozen parent candidate is required.

New optional control: scripts/holographic_bulk_n2_seam_geometry_20261030.py,
SHA256127fd1e5d18071df5cdd3d99a5989668844c98834f9a08cc1cca1e9239e2ee08.
Run with python -B; it prints only and writes no output files. All ten
exact controls passed: arbitrary-radius Roberts components, real-factor
margin, both critical brackets and all six bulk metric components.
The analytic inequalities and support arguments above remain the proof;
these controls neither integrate a source nor certify a physical cut.

Read AT1--AT5 and its complete A1--A6 review:
eebc33b22f254c0809fcb39f9a5876b710f9ada735ca3cf6e4acfd3166775d4d;
3283630d6aee150e3e12665369132343bba328f07ebc4d6a8fb94699fce75608.
Critical-image C1--C5 reread, with C6 control implementation targeted:
1f0535591fce9809585a01022258a7b99903ec33edb1af9bf82e2b94f51df494.
RS original right-sewing sections1--2 and original-source assignment
opening definitions, respectively:
9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933;
adbeea3ca3fa915d903595b35a54fb7b8f8039320019f993b3b65fe9b7c7d478.
SC1--SC4 and whole-seam results read in full:
03d99414b0c227dce9f224441e2979776933880fb9582d18440ffa16c06cb035;
aa7a8b6c04fcaf5330cb47f16cc96b09171298e8b603d735cb3899d9ea2c9dc4.
Latest global-pairing results read in full; its completed exterior norm
is inherited, not rederived here:
355aa44f2f49fbe5d8c6377e0d0efeac219b417b05b02d55e9ca338fe7de3cfe.

The source remains rough at compact folds. These geometry/domain results
do not make it an H^-1 source or positive Gaussian observable, prove the
rough operator identity, remove canonical contacts or entropy joints,
identify the physical state/BRST quotient, or establish ordered/RT limits,
noninteger continuation or a selected volume-plus-surface entropy value.

## Operations

Direct10:32:43.372088 UTC49%;10:33:29.639051 UTC49%.
Watcher97537 live10:32:44.548499 UTC49% and inspected.
Further direct guards (UTC):10:34:39.151747(49%),10:35:30.447765(49%),
10:36:10.944119(49%),10:37:03.729918(49%),10:37:47.843133(49%),
10:38:30.508562(48%),10:39:09.956384(48%),10:40:24.788869(48%),
10:41:27.913893(48%),10:42:41.037505(48%),10:43:05.843429(48%).
Maximum direct gap74.832485 s; no120 s cadence lapse this batch.
Watcher97537 repeatedly inspected through10:42:43.635808, all continue,
and stopped10:43:05 with confirmed exit130. Exact-control process81206
completed exit0 before10:37:03. No owned process or agent remains.
Research and controls stopped before10:45. No threshold/unknown occurred;
reserve30%, stop35% unchanged. No external literature, source quadrature,
frozen-file edits or writes beyond this review and its authorized script.
Both files are frozen after the final hash receipt; no further research.
