# Finite FG background: metric-mixed geodesic row review

2026-10-28. Independent sidecar; only this file owned; no agents.
Started19:25:21UTC, allowance70%; own45s watcher49113 confirmed live.
Checkpoint19:30, physics stop19:35. Core saved before checkpoint.

## MG1. Defining equations fix the sign and boundary constants

Let g_n=z^-2 dz^2+gamma_n,ij dx^i dx^j, with fixed original flat leading
representative and labels. Perturb g_n by epsilon h_n at fixed n, and write
r_epsilon=z+epsilon xi^z, X_epsilon^i=x^i+epsilon xi^i.
Linearizing |dr|^2=r^2 and grad(r).grad(X^i)=0 gives exactly

    2z^2 partial_z xi^z-z^4 h_zz=2z xi^z,
    z^2 partial_z xi^i+gamma_n^{ij} partial_j xi^z
                                      -z^2 gamma_n^{ij} h_zj=0.
    xi^z(z)=z/2 int_0^z s h_zz(s)ds,
    xi^i(z)=int_0^z gamma_n^{ij}(s)
                       [h_zj(s)-s^-2 partial_j xi^z(s)]ds.     (MG1)

The constants vanish by xi^z/z->0 and xi^i->0 at the original boundary;
an arbitrary boundary dilation or relabelling is NOT permitted here.
These are coordinate variations. The inverse embedding moves by -xi.
No derivative of gamma belongs in this first-order coordinate formula.
Initially require smooth directions with convergent displayed integrals.
For example z^2 h and its needed tangential derivatives O(z^alpha),
alpha>0, suffice. Merely z^2 h=o(1) need not suffice for the zz integral.
Rough-cap admission requires a continuous density extension, not pointwise xi.

For h=Lie_v g_n with boundary-trivial v, h_zz=2z^-2 v^z_z-2z^-3 v^z,
h_zj=gamma_n,jk partial_z v^k+z^-2 partial_j v^z. MG1 returns xi=v.
This independently fixes the sign and cancels a simultaneous scalar Lie_v phi.

## MG2. Exact original row and the mixed background derivative

Set C=sqrt(2pi), tau=-w', dmu=C tau(r)f_c(X)dr dX/sqrt(r).
At fixed scalar field and original labels, delta O=-int dmu xi^a partial_a phi.
The normalizable lower endpoint and w(R)=0 justify the normal-row integration
by parts; w(0) is nonzero. The fixed label weight/measure has no extra volume
variation. Interchanging the radial triangle in MG1 gives

    xi^i(r)=int_0^r ds {gamma_n^{ij}(s)h_zj(s)
              -[s/2 int_s^r gamma_n^{ij}(u)/u du]partial_j h_zz(s)}.

At n=1, gamma_1^{ij}=s^2 delta_ij, so the bracketed coefficient is
s(r^2-s^2)/4. Together with xi^z this is precisely G1, including its minus
sign in delta O and single h_zi occurrence. The quadratic insertion retains
BOTH rows (O delta O+delta O O)/sqrt(2); fixed C0 has zero derivative.

The exact FG Schwarzian metric has dot gamma_ij=-Hessian_ij(sigma),
sigma=Re(v'), v=(zeta^2-a^2)w/(2a), ORIGINAL 0<Im w<2pi. Therefore

    dot gamma^{ij}(s)=s^4 Hessian_ij(sigma),
    dot xi^z[h]=0,
    dot xi^i[h]=int_0^z s^4 Hessian_ij(sigma)
       [h_zj(s)-(1/(2s))int_0^s u partial_j h_zz(u)du]ds.      (MG2)

These last two lines hold for h fixed in the FG coordinates. For moving h_n
add xi_1[dot h] in every component. Original and infinity-normalized replica
velocities differ by a Mobius generator with affine Re(k'); its Hessian
vanishes, so MG2 is the same in either target normalization.

## MG3. Tensor transport and precisely what this derivative contains

If h_n=Psi_n^* k_n, the normalized target map has velocity W at1 and
dot h=dot k+Lie_W k. Explicitly

    dot h_ab=dot k_ab+W^c partial_c k_ab
                        +(partial_a W^c)k_cb+(partial_b W^c)k_ac.

Thus a fixed target tensor is generally NOT a fixed FG-component direction.
If phi_n=Psi_n^* phi, dot phi=W.partial phi, and differentiating the row
also gives -int dmu xi^a partial_a(dot phi), in addition to dot xi.
Equivalently the target embedding displacement is -DPsi_n xi_n.
This retains its derivative-of-Jacobian term without introducing a second
geodesic row. A varying target field supplies its own additional derivative.
In an angular chart h_ab=E_a^A E_b^B mathfrak h_AB; coordinate and n
derivatives act on BOTH E factors, slot evaluation and mathfrak h as applicable.
This is G8's tensor rule, not a scalar-component replacement.

Keep metric and scalar slots independent until after differentiation and
attachment p0=(s,X_j). Retain G11--12 contacts and original bank/word rules.
MG2 alone differentiates the geometry coefficient, not the scalar transfer,
metric slot, angular window, ordering domains, normalized state or cut.
Although dot g_n is FG and xi_n[dot g_n]=0, scalar transport and tensor-slot
transport still vary. Fixing radial gauge before metric variation cannot
delete the lapse/shift row. Full metric-mixed or physical-cut completion
does not follow from the scalar finite-family result.

## MG4. Scalar-closed coordinate density: sign and powers accepted

Let L_n=<phi O_c>_n in the finite FG labels and q_n=L_n/sqrt(z).
Closing the two scalar legs of the same Q_c gives, with C=sqrt(2pi),

    Ar=-sqrt(2) C tau f (partial_z q_n+q_n/(2z)),
    Ai=-sqrt(2) C tau f partial_i q_n,
    T_i(s)=int_s^R Ai(r)dr,
    A_n[h]=int [Ar xi^z+Ai xi^i]=int [Czz h_zz+Czj h_zj],
    Czj=gamma_n^{ij}(s)T_i(s),
    Czz=(s/2)int_s^R r Ar(r)dr
                 +(s/2)partial_j int_s^R gamma_n^{ij}(u)T_i(u)/u du. (MG3)

The plus divergence sign follows from the minus derivative-of-h term in MG1.
The derivative acts on gamma as well as T; omitting this at n!=1 is wrong.
At1, MG3 gives Czz=-s P_cc,zz/2 and Czi=-s P_cc,zi from the OLD U,V,W
preparation tensor, hence exactly -<P_cc,h>/2. Mixed indices occur twice
in invariant tensor contraction but once in this coordinate density.
There is no extra P, Wick factor, or reference derivative. The original
normal-derivative covariance contact remains in the tau representation.

## MG5. Conditional quotient norm implies the actual-cap coefficient bound

Assume the parent's MM9 norm L(q)=sup[sum_|alpha|<=2 |d_X^alpha q|/z
+|q_z|] has q_n=q_1+(n-1)dot q+o(n-1), uniformly in original centers.
Then |Ar|<=C E(X), |Ai|+|d_X Ai|<=C z E(X), where E is one Gaussian
envelope absorbing the original f and its first derivatives. The same
bounds hold for dot q, and with a vanishing prefactor for the q secant error.
Only TWO tangential derivatives and ONE radial derivative of q are used.
No mixed radial/tangential derivative of q is needed in MG3.

Put B_n^{ij}(s)=gamma_n^{ij}(s)/s^2. B_n, d_X B_n and their n derivatives
are uniformly bounded on the original closed banks; the exact Schwarzian
metric gives uniform smooth n dependence. MG3 becomes

    Czj/s^2=B_n^{ij}(s)T_i(s),
    Czz/s=(1/2)int_s^R r Ar(r)dr
                    +(1/2)partial_j int_s^R u B_n^{ij}(u)T_i(u)du.

The two right-hand sides are bounded linear maps of q into Gaussian-envelope
sup norms, depending C1 on n in operator norm. Thus MM10 follows by the
product rule, including dot gamma^{-1}; its remainder is <=epsilon_n E,
epsilon_n->0. No radial derivative of tau or boundary value of w is discarded.
These tail integrals vanish at R; Gaussian cutoff fluxes vanish at infinity.

For the FIXED reference metric/frame set P_eff,zz=-2Czz/s,
P_eff,zi=-Czi/s, P_eff,ij=0. Hence |P_eff,zz|+s^-1|P_eff,zi|<=C E and
|P_eff,hatE|<=C s^2 E. The same bound holds for quotient errors with
constant epsilon_n. The frozen endpoint estimate therefore gives the
angular density <=C/v on the same closed optical B and, after the prescribed
fixed word/window placement, remainder <=C epsilon_n N_EP(H). This extends
the density to the actual rough cap by continuity; it does NOT define its
pointwise xi. Finite-variation center integration preserves this estimate.

This is a proof of MM9 => MM10 and its FIXED-reference cap pairing, not
a proof of MM9 for the actual finite-family scalar leg. The earlier weighted
L2 source theorem alone does not imply that stronger boundary-jet norm.
Moving metric direction, tensor frame, word/window and physical cut need
their own terms/domains. No actual-cap replica derivative is approved until
MM9 or an adequate weaker dual-topology substitute has been established.

## Targeted parent receipt (core19:29:03, conditional addition19:30:24)

Read complete parent `holographic_bulk_metric_mixed_replica_argument_20261028.md`,
verified SHA256 `7d4c9c95d5d14d6d9fcc6e22ff7e6a36623a72dc9b51e537641865e39ba5c85f`.
Accept MM1--3's coordinate/mixed-geometry formulas and MM3 section's MM7--8
scalar-closed coefficients; accept MM10 conditionally on MM9, as proved above.
MM4 section correctly leaves the actual-leg quotient estimate open.
The finite scalar checkpoint has395 frozen hashes and explicitly leaves
metric-mixed completion false; this review does not upgrade that status.

Independent in-memory algebra controls completed19:31:17: the three defining
equation residuals for a polynomial boundary-trivial gauge vector on a
nonconstant anisotropic FG gamma all vanish; the exact quadratic Schwarzian
metric's inverse derivative is z^4 Hessian(sigma); the nested radial kernel
reduces to G1. No test script or report was written. A nonzero control is
h_zx=chi(X), h_zz=0: dot xi^i=z^5 sigma_ix chi/5. The actual sigma_xx
at x=0 is4a^2/(a^2+y^2)^2>0, so the geometric term cannot be omitted.

## Late supplement: ML2--3 pullback accepted conditional on ML1

Read `holographic_bulk_metric_mixed_leg_argument_20261028.md` at SHA256
`bb2b66e5178b743b106d24394bcf54809fb755e9e8b86ddcd37984439bb43f1e`.
Independent targeted check accepts ML2--3 under the EXACT ML1 source input;
ML1 itself is assigned to the source reviewer and not certified here.

The first Newton-kernel derivatives are locally integrable uniformly through
the half-space boundary; the Gaussian slab controls their far part. Thus
p_UXX is bounded by K_b(H). Writing A=p/U uses the actual zero trace,
not a smooth odd extension of H. The PDE gives A_U from H+Delta_X p,
A_UX from H_X+Delta_X p_X, and A_UU from H_U+Delta_X p_U. For p_XXX
one horizontal kernel derivative acting on H_XX suffices. These prove the
claimed K_b-continuous maps and the stated uniform A_UU bound.

One proof-text precision: to bound the BASE A_F,XXX by ML3, use
int_0^1 partial_U G_D(F_XXX)(tU,X)dt. A first kernel derivative on F_XX
alone would not justify that mixed derivative. The original F has all
horizontal derivatives, so this repair is available without a new hypothesis.
Likewise A_F,XXU uses F_XX and G_D(F_XXXX); A_F,UU uses continuous F_U.
Kernel splitting and these original smooth horizontal/Gaussian factors give
bounded uniformly continuous base derivatives needed for uniform Taylor
remainders. Only tau' is used for base normal continuity, not tau'''.

For composition, A_n,XX has a strong first secant from ML1, A_n,UX converges,
and A_n,UU stays bounded. In the horizontal Hessian the latter multiplies
U_i U_j=O((n-1)^2 z^2), while A_n,UX multiplies O((n-1)z).
The principal XX term uses the proved uniform Taylor remainder of A_F,XX;
the coefficient lambda^(3/2) and its derivatives are uniformly smooth.
ML7 similarly uses the A_n,U secant and the continuous base A_F,UU/UX.
Hence ML8 follows on the closed collar, uniformly in the original centers.
Normalized-map bounded displacement is essential to these uniform Taylor
steps; an unbounded old target velocity cannot be substituted silently.

Consequently ML1 plus this pullback result supplies MM9 and the MG5 actual-cap
coefficient derivative. This supersedes the earlier conditional gap ONLY
once ML1 is independently established. The fixed-reference word/window,
tensor direction and ordered/contact scope remain unchanged. No full moving
metric/window/state derivative or physical graviton cut has been approved.

Corrected-version receipt19:35:10UTC: reread ML2--3 at SHA256
`34b467e0989f8504dfa78ef7646eb787cd4d250fffff295e3bdbc31cd744322f`.
Reversing ONLY the corrected base horizontal-derivative sentence in memory
reproduces the earlier `bb2b66...` hash exactly. Thus the precision fix is
already in the parent; ML2--3 acceptance attaches to this corrected hash.
The independent source review's MD5 separately accepts the ML1 K_b secant,
requiring uniform second-n Taylor bounds on inverse map and multiplier,
including their two horizontal derivatives and a Gaussian margin. The
normalized analytic embedding supplies these finite-order geometry bounds;
C1 closeness alone would not. This is a complementary-input read, not an
independent re-audit of MD5 or a claim to have reviewed the whole lemma.

MD5 read hash: `1521bafda33678d4da7bf89913774c5947034931eb555377970593e06a34e49b`.
Final scope: accepted finite-FG geometry, original-row recovery, coefficient
algebra, MM9=>MM10, and corrected ML2--3 conditional on ML1. The separately
reviewed ML1 input completes that composition within the fixed-reference
scalar-closed coefficient scope; full ordered metric-mixed response stays open.
Physics stopped19:35:31UTC within the parent-extended19:39 limit. Final live
guard68%; direct checks19:25:21,19:26:08,19:27:59,19:29:19,19:31:11,
19:32:45,19:34:41,19:35:31 stayed below120s intervals. Own watcher49113
was inspected throughout and stopped19:35:31, exit130. No agents or other
owned research sessions remain; only this file was changed.
