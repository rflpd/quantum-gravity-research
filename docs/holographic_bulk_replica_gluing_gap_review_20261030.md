# Full-seam Gaussian gluing versus the actual partial replica cut

Independent bounded challenge,2026-10-30. Only this new file owned; no agents.
Started07:36:15UTC with fresh guard64%; watcher99243 confirmed live.
Initial deadline07:44; parent extended this specific challenge to07:48.
Read RS1--9/9a, original source-cut C1--12 and CM face rows.

## RG1. Concrete obstruction: the partial permutation is not a full-seam map

On the original complete slice Sigma, let A be the right region and let
R=partial A be its RT curve. In a compact interior chart write tangential
coordinates(s,r), with A={r>0}. For n copies, let P be the cyclic replica
permutation and U=1_(r>0)P+1_(r<0)Id. The ordinary complete-slice H1 form
has trace space H^(1/2)(Sigma). U is NOT a bounded endomorphism of this
space. This is an exact local obstruction, independent of infinity/RT ends.

Choose a smooth compact trace f(s,r)=chi(s,r)v, chi=1 on a small strip,
with (P-Id)v!=0. Then f is H^(1/2), while Uf has a nonzero jump at r=0.
In the two-dimensional H^(1/2) Gagliardo seminorm, integrating the
tangential s-separation first gives a lower bound proportional to
|(P-Id)v|^2 integral_0^epsilon dr integral_0^epsilon dr'/(r+r')^2,
which diverges logarithmically. Hence Uf is not H^(1/2). The same proof
works for each tensor component after any smooth nonsingular frame change.
The local trace rotation J is parallel and invertible, so cannot remove it.

Consequently the ordinary full-seam DtN expression cannot be twisted by
U on ALL H^(1/2) traces as if U were a constant permutation. Its correct
candidate form domain is
D_U={f in H^(1/2)(Sigma)^n : U f in H^(1/2)(Sigma)^n},
with form <f,Lambda_- f>+<Uf,Lambda_+ Uf>.                 (RG1)
This is a proper domain dense in the underlying L2 seam space, with its
graph norm, not a freely chosen
edge covariance. The intersection is closed in that graph norm because
U is bounded on L2 and each trace space is closed under its own norm.
For smooth traces, membership requires the displayed jump to vanish;
general H^(1/2) traces have no arbitrary pointwise RT value to reset.
An identity for the ordinary Lambda_-+Lambda_+ does not establish the
twisted domain/inverse or its source-saturated replica interpretation.
The graph-domain assertion is purely topological: use
||f||_(H1/2)^2+||Uf||_(H1/2)^2 and L2 unitarity to pass to the common
limit; smooth traces supported away from RT give L2 density. Coercivity
of the UNTWISTED sum does NOT imply positivity of its two summands or
coercivity of RG1. Closedness/semiboundedness of the actual DtN form needs
individual suitable Garding bounds plus a controlled shift, or an
identification with the positive actual-cover form. No such lower bound
is inferred from the graph norm alone. The ordering of +/- in RG1 can
be exchanged by declaring which bank's trace is the reference variable.

## RG2. A second exact distinction: which geometry is glued

Sewing n unchanged g1 sheets with cyclic right matching and same-sheet
complement matching produces a local normal cone of total angle2pi n
around RT. In the original g1 polar normal plane its small-circle length
divided by proper radius tends to2pi n. For n>1 this is not a smooth
H3 metric at RT and cannot be related to it by a smooth isometry.

RS5 instead specifies
g_n=(rho^2-n^-2)dtheta^2+drho^2/(rho^2-n^-2)+rho^2du^2,
theta~theta+2pi n, rho>=1/n, F_n=(n rho,theta/n,u/n).
Near its horizon, proper radial distance R gives
g_n=dR^2+(R^2/n^2)dtheta^2+n^-2du^2+O(R^2).
Its small-circle ratio is2pi, so its FULL cover is smooth. The quotient
cell of coordinate width2pi has physical normal opening2pi/n.
Thus copying the original full-angle geometry and invoking RS5 afterward
is false. One must glue the actual g_n fundamental cells with their
transported normal frames/domain, or work on the already smooth full g_n
cover and demonstrate that its cut factorization induces the prescribed
partial matching. A new arbitrary RT wall would solve a different problem.

These two obstructions do not disprove Gaussian transmission on the
correct smooth replica saddle. They disprove its inference from a
full-seam g1 variational identity alone.

## RG3. An exact sufficient identification, and what it would prove

Let M_n be the ACTUAL smooth RS5 cover, not the excess-cone glued metric.
For tensors, vectors/ghosts and scalars define proper closed domains by
pullback of the admitted complete-H3 domains under F_n. Require the map
that cuts a global smooth-cover field into its fundamental cells to have
as image EXACTLY the transmission-domain closure used in the sewn form,
including RT normal-plane smoothness and both tensor/frame indices.
In symbols, with R_n the restriction-to-cells map, the required equality is
form_domain(sewn,n)=R_n form_domain(global,g_n),
a_sewn,n(R_n u,R_n v)=a_global,n(u,v).                    (RG2)
The source dual must also satisfy ell_sewn(R_n u)=ell_global(u).
These are verifiable form/source identities, not a fitted edge measure.

IF RG2 holds, coercive uniqueness gives equality of the sewn and global
auxiliary inverse. Naturality under the isometry then gives the full
tensor D_n=F_n^* D_H, vector inverse F_n^* A_v^-1 and scalar inverse
F_n^* G. The parallel trace rotation J_n=Pi_tf,n+i sqrt(2)Pi_tr,n
commutes with pullback and yields the SAME bilinear D_n. Thus the
unperturbed GLOBAL gauge-fixed integer-replica covariance and its linear
source response would be fixed, with no extra edge covariance. This
conditional conclusion is stronger than merely saying sewing is possible.
It remains an auxiliary gauge-fixed Gaussian, not physical reflection
positivity or a proof of the boundary replica state/observable dictionary.

For the selected original source, RG2's dual identity must use
K_n=sqrt(2)S_n(L_n,L_n)-P_n=-T_n, f_n=sqrt(kappa)J_n^t K_n,
and the normalized Gaussian response is +D_n K_n/2. P_n is the ACTUAL
metric derivative of the normal-geodesic preparation; both source ends
and its third metric-path angle are transported, with C0 fixed. For the
action-momentum component, use CM's i S_n D_n K_n/2 with the combined
contact for additional momentum observations. A point-primary weight or
an unchanged Poincare source array would violate the source-dual identity.

RG1--3 alone do not prove RG2 for the actual partial matching. The natural
smooth-cover pullback furnishes a definite candidate domain, whereas
RG1 exposes why the naive unrestricted full-seam trace domain cannot
already be its justification. Smooth-cover regularity fixes admissible
RT behavior; it is not an independently selectable Dirichlet RT wall.

## RG4. The proposed finite-energy removability argument closes RG2

ACCEPTED on the actual smooth cover, with the geometric identification
specified below. Cut it into finitely many Lipschitz sectors; for n>=2
their normal opening2pi/n is Lipschitz. At n=1 use the uncut manifold or
subdivide a slit cell into ordinary Lipschitz wedges. Require finite TOTAL
H1 norm, not only finite local energy or a condition on separate face data.
Match weak traces on each open identified face in smooth bundle frames.

Codimension-one weak gluing gives u in H1(M_n minus RT); the sum of cell
norms bounds both u and its weak covariant derivative in global L2.
Near any compact RT segment, smooth tubular coordinates have volume
comparable to r dr dphi ds. The proposed logarithmic cutoff has
||d chi_e||_L2^2 <= C/|log e|. Test the weak derivative identity off RT
with chi_e times a compact smooth test. The only extra term obeys
|int u (d chi_e) phi| <= ||u||_L2 ||d chi_e||_L2 ||phi||_infty ->0.
All other terms converge by L2 integrability and dominated convergence.
Bounded smooth-frame connection coefficients add only ordinary L2 terms.
Thus u has the same L2 weak derivative across RT: u belongs to H1(M_n).
No pointwise RT trace, boundedness of u, or uniform endpoint estimate was
used. The argument is local along RT; global finite norms give global H1.
Conversely a global H1 section restricts with matching open-face traces.

With the inherited proper infinity domain this proves the restriction
image equality RG2. Complete smooth-cover H1 approximation supplies the
proper closure; this is not an assertion that a rough Gaussian sample is
H1. Local form integrals sum to the global form, so its inherited gap
proves coercivity of THIS sewn form. No positivity of individual DtN
summands, or of an arbitrary twist of n=1 side forms, is needed.
The tensor/vector/scalar inverses and normalized admitted source response
then follow as in RG3. This removes an independent H1 RT wall parameter.
It does not remove the saddle/reference/joint contribution to entropy.

The explicit remaining geometric condition is a sheet-labelled atlas:
cell interiors must carry the actual g_n metric; their boundary charts
must identify the original right bank cyclically and the complement on
the same sheet, with transitions equal to those induced by smooth M_n.
The local cyclic monodromy then closes n wedges of opening2pi/n into2pi.
Smooth-cover RS5 alone specifies a metric, not the boundary preparation's
bank labels or its normal-geodesic prescription. Assuming these matching
charts is legitimate in this theorem; calling their agreement with the
original boundary construction proved by removability would be circular.
Once the charts agree, the domain identification itself is a substantive
weak-gluing/removability result, not an additional geometric assumption.

## RG5. What the auxiliary theorem still does not identify

Identical L2 ghost permutations do not alone prove BRST domain matching.
In the naive fixed-seam description, [partial_r,U]=(P-Id) delta_RT.
Consequently the gauge differential 2 nabla_(a c_b) must be applied on
the correctly transported smooth-cover domains, with its adjoint and
normal-frame transitions; the L2 permutation cannot be commuted through
it as a constant matrix. Smooth-cover naturality provides a candidate
intertwining, not a proof of the original cut observable's Ward identity.

Even a conserved whole source has div(chi_A K)=(d chi_A) contracted K
on a sharp window. Original source-cut C7--9 retain precisely the root,
lateral and ordered contact terms. No claim that their actual coefficient
is nonzero or zero follows from the whole-source Ward identity. The
selected dual in RG3 must include P_n, both scalar ends and the normal
geodesic path. Its equality with the sewn dual remains a separate test.

At a fixed background, vacuum determinants cancel in Z[K]/Z[0] for an
admitted linear source: the established inverse fixes that response.
They do not cancel by this argument in Z_n/Z_1^n or arbitrary nonlinear
prepared observables. Multiplication of Z_n by a source-independent c_n
leaves every covariance unchanged but changes log Z_n-n log Z_1.
The original regulator/action, ghost orientation, contour Jacobian and
reference fix this normalization; it cannot be supplied by the inverse.
CM's combined momentum contact is retained once, not added a second time.

## RG6. Exact read receipts and scope

Read all EG1--6 at SHA256
8d5b7c1846e4df7f85c100c2a1bcac98dfef222ceedfe724f45c457fb34beaf6.
Accept EG1's local contour algebra/source normalization and EG4--6's
stated limitations. This review does not duplicate the independent
full-seam trace/extension audit of EG2--3. RG4 supplies the distinct
actual-cover transmission-domain result with its explicit geometric premise.

Read all SC1--4 at SHA256
03d99414b0c227dce9f224441e2979776933880fb9582d18440ffa16c06cb035.
ACCEPT the finite-energy weak-gluing/removability proof and resulting
fixed-integer auxiliary form/inverse identity, conditional on SC1's
actual original-bank geometric identification and inherited infinity
domain. Minor clarification: handle n=1 uncut or by Lipschitz subdivision.
SC3 correctly keeps the original source-dual equality conditional; SC4
correctly excludes physical BRST/state/noninteger entropy conclusions.
No counterexample to the proposed codimension-two proof was found.

Other exact input hashes (targeted scope above):
RS:9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933.
Source-cut:adbeea3ca3fa915d903595b35a54fb7b8f8039320019f993b3b65fe9b7c7d478.
CM:4a4408295d72423a776a4f6878d350d411f1ff9489fa8b0dcadc5684b6f20c1d.

Operational qualification: direct-guard intervals07:38:37--07:41:12
(155.347s) and07:41:12--07:44:28 (195.343s) exceeded120s. The live45s
watcher reported63%, but does not cure those lapses. Subsequent direct
guards07:45:20 and07:45:59 were63%; no agents or other-file edits.
Physics stopped07:47:29UTC, final direct guard63%. Watcher99243 inspected
through07:47:01 and stopped with confirmed exit130 at closeout.

Final scope clarification only, with no resumed derivation: the remaining
geometric premise identifies the original tau-halfplane banks, expressed
in physical angle theta/n, with the chosen actual-cover sector faces and
their frame transitions. The capacity proof does not itself verify that
chart identification. This geometric check is distinct from the remaining
boundary CFT dressing/source-dual, BRST and continued-state obligations;
none is required merely to prove the conditional H1 removability theorem.
