# Actual radial regularity and smooth-metric mixed source domain

2026-10-28. Independent sidecar; only this new file owned, no agents.
Started19:24:16UTC; parent partial checkpoint19:31, physics stop19:36.
FINAL scoped result: the ACTUAL profile has tau in W^(2,infinity) on the
half-line, so its nonsmooth second derivative is not an obstruction to
the proposed strong weighted-L2 mixed-row derivative for suitable smooth h.
This does not extend the row to an arbitrary rough quantum metric/cap.

## MD1. Original profile, joins and the extra weak derivative

Read original G4 and the implemented CollarWeight.raw, without changing it:

    w(z)=A exp(-z/epsilon)c_R(z), A=1/(epsilon Z_w),
    c_R=1 (0<=z<=R/2),
    c_R=1-10t^3+15t^4-6t^5, t=2z/R-1 (R/2<z<R),
    c_R=0 (z>=R), tau=-w', epsilon=.04, R=.4.

The quintic has c'=c''=0 at t=0,1 and c'''=-60 at both endpoints.
Thus w,w',w'' match at R/2 and R; w=w'=w''=0 at R. Its third weak
derivative is the bounded piecewise-analytic function

    w'''=A exp(-z/epsilon)
      (c_R'''-3c_R''/epsilon+3c_R'/epsilon^2-c_R/epsilon^3).

There is no delta because w'' is continuous. Consequently tau is C1,
its weak tau''=-w''' is bounded, and tau belongs to W^(2,infinity)(0,infinity)
and H2(0,infinity) after its ORIGINAL zero extension above R. In particular
tau'= -w'' is globally Lipschitz. It is generally NOT C2:

    [tau'']_(R/2)=+480 A exp(-R/(2epsilon))/R^3,
    [tau'']_R=-480 A exp(-R/epsilon)/R^3,              (MD1)

where brackets mean right minus left. A further weak derivative would
contain surface deltas. No such third tau derivative is used below.
At the BOTTOM tau(0)=A/epsilon !=0 and tau'(0)=-A/epsilon^2 !=0.
Zero extension across z=0 would create a jump and is NOT an H2 extension.
All spaces here are on the fixed positive half-space; no Dirichlet source
trace or smooth replacement of w is imposed.

## MD2. Exact mixed-row coefficient and its signs

Use the frozen395-checkpoint scalar map Psi_n=(U,Z), J_n=det D Psi_n,
T_n G=[G sqrt(U/z)/J_n] o Psi_n^-1, and W=partial_n Psi_n at1.
For the metric-defined geodesic displacement xi_n in ORIGINAL FG labels,
put

    D_xi G=div(G xi)-G xi^z/(2z),
    B_n=D_(xi_n)F, F=tau(z)f_c(X),
    R_n=T_n B_n.                                     (MD2)

This sign follows from the original row -int C z^-1/2 F xi.partial phi
by integration by parts; C=sqrt(2pi) is outside R_n. Piola change of
variables then gives MD2, retaining the sqrt(U/z) field factor. It is not
an added variation of the fixed original heat/cap/radial density.
At n=1, T_1=identity, and the candidate derivative is

    dot R=A_W B_1+D_(dot xi)F,
    A_W G=-div(G W)+(W^z/(2z))G.                       (MD3)

The plus half term in A_W and minus half term in D_xi have different
origins and are both necessary. No scalar-only Killing cancellation is
assumed for a metric-mixed row with its metric direction held unspecified.

## MD3. A sufficient finite-order smooth metric norm

The new parent was read at SHA256
`7d4c9c95d5d14d6d9fcc6e22ff7e6a36623a72dc9b51e537641865e39ba5c85f`.
Targeted audit: its MM2 (including formulas MM4--6) and the source-secant
proposal in MM4. Its MM1/MM3 are the other reviewer's primary scope.
Here is an explicit SUFFICIENT class for the source-domain theorem.

On the enlarged banks and 0<=z<=2R define ||a||_(C^k_M) as the supremum
of (1+|X|)^(-M)|partial^alpha a| for |alpha|<=k, M finite. Assume the
declared family h_n keeps the leading boundary metric fixed, and

    N_h=sup_n{||h_n,zz||_(C3_M)+sum_i||h_n,zi||_(C2_M)
           +||partial_n h_n,zz||_(C2_M)
           +sum_i||partial_n h_n,zi||_(C1_M)}<infinity. (MD4)

Assume the displayed n derivatives exist continuously in these norms.
For a fixed coordinate h, partial_n h=0; a direction fixed in target
coordinates must include its tensor pullback derivative, NOT set it to0.
The transverse hij components must satisfy the declared fixed-boundary
condition but do not enter this direct geodesic row. This deliberately
restrictive class does not include every conformally smooth or rough h.

In the parent's convention g_n=z^-2 dz^2+gamma_n,ij dX^i dX^j, put
E_n^{ij}=z^-2 gamma_n^{ij}. The frozen small-n interval gives uniformly
bounded E_n and its needed coordinate/n derivatives. The defining equations
give xi_n^z=(z/2)int_0^z s h_n,zz ds and

    partial_z xi_n^i=E_n^{ij}(z^2 h_n,zj-partial_j xi_n^z).

Direct differentiation of these integrals yields

    ||xi_n||_(C2_M)+||xi_n^z/z||_(C1_M)
      +||partial_n xi_n||_(C1_M)
      +||partial_n xi_n^z/z||_(C0_M)<=C N_h.           (MD5)

The extra tangential derivative in xi^i explains C3 on h_zz and C2 on h_zi.
Also xi^z=O(z^3), xi^i=O(z^3), with analogous n-derivative bounds, including
polynomial X weights. Thus all quotients extend to z=0. More general metric
classes could be admitted by proving MD5 directly, but are not inferred
from the words "boundary admissible" alone.

## MD4. Mixed source H1 and its strong transported derivative

Let ||G||_(k,b,M)=sum_(|alpha|<=k)||exp(b|X|^2)(1+|X|)^M
partial^alpha G||_L2((0,2R)xR2), with weak derivatives. Choose
0<b<b'<1/(4 ell^2). The ORIGINAL source has finite ||F||_(2,b',M)
by MD1 and the Gaussian cap. Product differentiation in MD2 gives

    ||B_n||_(1,b',0)<=C N_h ||F||_(2,b',M),
    ||D_(partial_n xi_n)F||_(0,b',0)
                         <=C N_h ||F||_(1,b',M).       (MD6)

Only tau'' as an ordinary bounded weak derivative occurs. Its jumps do
not produce deltas in B_n's FIRST weak derivative. At R, tau=tau'=0 makes
B_n vanish, so its upper zero extension is H1; the internal join is
continuous. The original cap retains its strict enlarged-bank margin.
At z=0 the normal face is fixed. For MD4, B_n=O(z^2) and the original row
flux z^-1/2 F xi^z phi=O(z^4) against normalizable phi=O(z^(3/2)).
No assumption tau(0)=0 is made and no source extension through that face
is needed. Gaussian decay handles lateral infinity against these polynomial
metric coefficients. These estimates concern the source and regulated row,
not arbitrary unsmeared quantum metric products.

The controlled inverse neighborhood from the395 checkpoint lets T_n act on
a fixed half-space using the same auxiliary near-identity extension as SF4.
Because horizontal displacement is bounded, T_n is uniformly bounded from
the b'-weighted source space to the b-weighted one. This SMALL LOSS of
Gaussian weight is useful: translations are not uniformly bounded on a
single Gaussian weighted L2 space for arbitrary inputs.

For the ACTUAL piecewise-analytic F, B_n and its coordinate/n derivatives
have uniform polynomial times Gaussian envelopes; tau'' is bounded and
has only the two radial jumps. At almost every target point, the inverse
point at n=1 lies off those two interfaces, and the chain rule for
R_n=T_n B_n gives MD3. Lipschitz regularity of tau' bounds the difference
quotients uniformly even when the inverse path crosses a join. Dominated
convergence in the b-weighted L2 norm therefore proves

    ||(R_n-R_1)/(n-1)-[A_W B_1+D_(dot xi)F]||_(0,b,0)->0. (MD7)

This is a strong derivative of the unchanged actual radial source. Equally,
the H1 transport-generator estimate plus MD6 proves it by Sobolev density;
such proof approximants would not redefine the physical radial profile.
One sufficient derivative bound is

    ||dot R||_(0,b,0)<=C_(geometry,W) N_h ||F||_(2,b',M).

Here W and W^z/z, with their first derivatives, are the bounded normalized
embedding coefficients from the frozen family. No tau''' is required.

## MD5. Horizontal weighted W2,infinity secant: accepted at n=1

This is the parent's additional sufficient lemma, NOT the potential
pullback/cap theorem. Define K_b(H)=esssup_(z>0,X) exp(b|X|^2)
sum_(|alpha|<=2)|partial_X^alpha H|. Write the target source as

    F_n(Y)=tau(r_n(Y)) P_n(Y),
    P_n=a_n(Y)f_c(X_n(Y)), r_1=z, P_1=f_c.

Here a_n is the target-composed sqrt(U/z)/J multiplier. Use the frozen
common inverse and a fixed auxiliary extension outside source margins.
A sufficient geometry hypothesis is the uniform SECOND-n Taylor bounds

    r_n=z+epsilon rho+O(epsilon^2 z) in horizontal W2,infinity,
    P_n=f_c+epsilon p+O(epsilon^2) in K_b, epsilon=n-1,
    partial_X^alpha(r_n-z)=O(|epsilon|z), |alpha|<=2,   (MD8)

with bounded rho/z and its horizontal derivatives; P_n and its needed
derivatives have the uniform Gaussian envelope. Take b with strict Gaussian
margin as in MD4. The analytic near-identity embedding supplies these when
its inverse/multiplier derivatives through two n and two horizontal orders
are retained (the multiplier includes Jacobian derivatives). This is an
explicit sufficient input, not a consequence of C1 closeness alone.

The only potentially discontinuous term is visible in the exact weak rule

    partial_ij(tau(r_n)P_n)
      =tau(r_n)P_n,ij
       +tau'(r_n)(r_n,i P_n,j+r_n,j P_n,i+r_n,ij P_n)
       +tau''(r_n)r_n,i r_n,j P_n.                    (MD9)

Since tau' is Lipschitz, uniformly on the positive half-line,

    tau(r_n)=tau(z)+epsilon tau'(z)rho+O(epsilon^2),
    tau'(r_n)=tau'(z)+O(|epsilon|),
    tau''(r_n)r_n,i r_n,j P_n=O(epsilon^2) in weighted L-infinity.

All nonzero terms lie in a fixed finite radial slab. These bounds also
hold when r_n crosses R/2 or R: the original upper zero extension is C1,1,
and no Taylor expansion or translation continuity of tau'' is used.
Insert MD8 into MD9 and its zero/one derivative versions. The linear term is
exactly the horizontal derivative of Fdot=tau'(z)rho f_c+tau(z)p, giving

    K_b((F_n-F_1)/(n-1)-Fdot)<=C |n-1|.               (MD10)

The constant is uniform on the original compact center set, with the
original smooth cap/Gaussian derivatives and ||tau||_(W2,infinity).
This proves the proposed DIRECTIONAL secant lemma at the reference n=1.
It need not give C1 dependence into K_b at n!=1: a moving jump in tau''
with nonzero coefficient r_n,i r_n,j can obstruct even norm continuity
there. The vanishing horizontal mixing at n=1 is essential.
No derivative of the potential, quotient by z, or rough-cap extension is
deduced from MD10 alone; those are the parent's separate MM9 obligations.

## MD6. MM6 scalar closure and the weaker bilinear alternative

With C outside both F and R, the direct metric row is delta_h O=C int R psi.
Closing the two scalar slots of Q=(O^2-C0)/sqrt(2) gives

    A_c(n;h_n)=sqrt(2) C^2 B_D(R_c,n,F_c,n),
    dot A_c=sqrt(2) C^2[B_D(dot R_c,F_c)+B_D(B_c,1,dot F_c)]. (MD11)

This confirms the parent's formula MM6, including the second term and
the two-row sqrt(2) factor. The earlier Gaussian-weighted Schur bound
|B_D(G,H)|<=(1/2+R/(2b))||G||_(0,b,0)||H||_(0,b,0), together with
MD6--7 and the frozen strong scalar derivative, justifies the product rule.
C0 stays fixed; this is the DIRECT operator row only. Kernel/action
Duhamel terms and a full Q_AB response are not included by this formula.

There is a weaker functional route if only F in weighted H1 is available:
for L_F=G_D F, integration by parts gives

    B_D(A_W B,F)=int B[W.partial L_F+(W^z/(2z))L_F].  (MD12)

The weighted kernels omega_b(Y) partial_a G_D(Y,Y') omega_b(Y') also
satisfy Schur bounds: each first kernel derivative has an integrable
3D |Y-Y'|^-2 singularity (and the reflected counterpart); its far part
is bounded and the source slab/Gaussian has finite integral. For bounded
W and W^z/z this defines a bounded bilinear form on the weighted L2
sources B,F without differentiating B. Thus the derivative can be interpreted
weakly after moving A_W to the leg, saving the extra derivative of tau
at the FORM level. This does not grant a strong L2 derivative of R_n,
nor a rough-metric extension. The actual profile already supplies the
stronger domain proved above, so no weaker interpretation is needed here.

## MD7. Exact ML1 receipt and final scope

Targeted read of ML1 in
`docs/holographic_bulk_metric_mixed_leg_argument_20261028.md`, SHA256
`34b467e0989f8504dfa78ef7646eb787cd4d250fffff295e3bdbc31cd744322f`:
ACCEPT its source-input assertion at n=1 under MD8's retained finite
geometry bounds. MD10 supplies the stronger O(|n-1|) secant rate.
The other two stated bounds follow as well: MD9 bounds sup_n K_b(F_n),
and partial_U F_n=tau'(r_n)(r_n)_U P_n+tau(r_n)(P_n)_U is uniformly
bounded by the same geometry and original tau in C1. No tau''' is used.
Some following potential context was displayed, but ML2--3 and the
quotient-potential pullback were NOT audited or certified here.

Final YES for the original-profile mixed-row source theorem in the
explicit smooth metric class MD4, for the scalar-closed formula MM6,
and for ML1's directional source secant. Metric geometry/transport
identification is the complementary review's input. The actual rough-cap
quotient norm and pairing, arbitrary quantum metric distributions,
operator ordering/contacts, mixed state/action jets and entropy remain
outside this review. In particular a classical scalar contraction does
not authorize deleting metric order or constrained-cut commutators.

## Provenance and resource closeout

Targeted frozen reads: original G4 profile and neighboring row convention;
CollarWeight.raw/base implementation; original defining-coordinate and
inverse-row equations; complete395-checkpoint results; prior source-family
SF1--6 for its geometry hypotheses, norms and Schur form. Hash receipts:

- G4/ordered geodesic review:
  `1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a`.
- CollarWeight implementation:
  `c36c449073fba64ba25f56c5be6d2ffe174d1fb71749c7aac0f7e8b5f7bc8478`.
- Original interior-normal results:
  `89b7be662a413ca47f36adeb3bbb13d5b2de98a75cc5438618fb7d5558be7d6a`.
- Finite-family results:
  `d176146da192260b2a77b2e4f3081cc169a16bd78ef2523b22a4020626f8dde2`.
- Finite source-family review:
  `0832142164ab2d654e1cf82254ea7796dea5d114c765c9b11336e7c95acd1003`.
-395-checkpoint integrity receipt (provenance, not a full hash replay):
  `9d42798f2d5bd099234263f5cccc0def5bbd9bd71b7c473af6c3d162de2d2b6e`.

The full MM parent text was read at MD3's hash; only the specified
source-domain and scalar-closure portions were audited. The supplement
receipt is explicitly ML1 only. No new external sources or tests were
needed; proofs above use the actual profile and inherited finite map.

Core partial saved19:30:37 before19:31; conclusions saved19:35:20.
Direct guards19:24:17 (71%),19:25:13 (71%),19:27:12 (70%),19:27:49 (70%),
19:29:20 (70%),19:30:37 (69%),19:32:47 (69%),19:33:30 (69%),19:35:20 (68%).
The19:30:37--19:32:47 interval was130seconds, exceeding120seconds; the
live45s watcher did not cure that lapse. Other recorded intervals complied.
Watcher74427 was confirmed and inspected throughout, then stopped at final
closeout, exit130. No nested agents or other file changes. Physics is
stopped; this file is FINAL/stable after its hash notification.
