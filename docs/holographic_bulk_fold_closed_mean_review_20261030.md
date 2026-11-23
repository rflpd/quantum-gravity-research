# Scalar-closed mean through stable folds

2026-10-30. FINAL scoped smooth-metric theorem; sole owned file; stop08:39 UTC.
No agents. Scope: smooth compact proper metric directions at a fixed integer n.

## D1. Read scope and the correct proposed topology

Read the full frozen caustic-source feasibility review at SHA256
8f296a4a7e1007d7edaa6306243359ce675c5bba006e6bf7b669dd56ca5608b2.
Read current checkpoint heads, FN1--4 and source-naturality SN1--4 passages.
Use the exact forward map and original weights, with all preimages counted.
The scalar-closed derivative cannot be obtained from a strong H^-1 source
derivative: CF5's translated-fold obstruction remains valid.

A sufficient DIFFERENT topology is continuity of forward density rho_t
and velocity current j_t in L^(6/5) intersect L^(3/2), with
partial_t rho_t=eta_t-div j_t in distributions and eta_t continuous there.
Then a scalar potential with gradient in L3 can pair with j_t; there is
no requirement that div j_t belong to H^-1. The extra eta accommodates
the fixed reference field rescaling, not a new physical source variation.

## D2. Compact metric support reduces the varied-map problem to a compact set

Fix n and a compact target set K contained strictly in the interior of H3.
Take a C1 curve of metrics in C6, supported in K, sufficiently close to
the background. The boundary representative and all original label weights
are fixed. In the normalized target, the original fixed-n forward paths
have Psi_n(r,X)= (r,X)+O(1/|X|) in the far label tails, uniformly0<=r<=R,
and U/r is positive smooth at the bottom on bounded label sets.
Hence paths meeting K have labels in a compact horizontal set and cannot
meet K before a common r0>0. Paths that never meet K remain IDENTICAL:
their initial data and geodesic ODE coincide outside K up to a first hit.
This does not assert that a perturbed path stays inside K after entering.

The affected source labels therefore lie in [r0,R] times a bounded set.
ODE dependence over the finite interval log(r/r0) gives a C1 metric family
of C4 forward maps there, with bounded velocity, in a common compact
target enlargement. Six metric derivatives are a conservative sufficient
choice. Gaussian tails and the r=0 source are unchanged; they are not cut
off. Compact perturbations are small in C6 on a fixed K, not in metric H1.

The old critical locus is compact and has uniformly transverse rank2 folds
(CF2). Outside a finite neighborhood of it on the affected compact set the
Jacobian is bounded away from zero. Small C2 changes preserve these facts.
Thus no new singularity can enter this affected set in a sufficiently
small metric neighborhood. Uniform moving-fold density estimates are the
remaining analytic step below; mere pointwise fold classification is insufficient.

## Initial operations

Direct08:27:33.305220 UTC:60%;08:28:28.712522:60%, gap55.407302 s.
Watcher69883 live08:27:40.831129; inspected08:28:26.826187, both60%.

## D3. Uniform fold charts give strong Lp continuity, not a source derivative

On a compact fold patch, choose two submersion components as coordinates u,
and write the last map component F_t(u,s). The critical graph s=c_t(u)
is determined by F_(t,s)=0, with |F_(t,ss)| bounded below. Subtract the
critical value d_t(u)=F_t(u,c_t(u)) in the TARGET. Taylor's exact integral
formula writes F_t-d_t=(s-c_t)^2 A_t(u,s), where A_t has a fixed nonzero
sign and is uniformly bounded away from zero. The SOURCE coordinate
v=(s-c_t)sqrt(|A_t|) reduces the map to (u,v)->(u,sign(A_t)v^2).
These source and target coordinate changes vary continuously in C1,
with uniformly bounded Jacobians/inverses on smaller common patches.
A finite partition on the compact critical set, plus regular charts,
therefore has uniform constants for all sufficiently small metric changes.

For a localized continuous label amplitude b_t, the fold-coordinate density
is [b_t(u,sqrt(v))+b_t(u,-sqrt(v))]/(2sqrt(v)), v>0, with the orientation
sign handled in the target coordinate. Its absolute value is bounded by
C v^-1/2 on a common compact set. Dominated convergence proves strong Lp
continuity for EVERY1<=p<2 in these coordinates. Transport back by the
C1-continuous target diffeomorphisms preserves strong Lp continuity:
prove it first for smooth compact functions, then use density and the
uniform Jacobian bounds. This handles the MOVING caustic, not just its
normal form separately at each parameter. Apply the same argument to
the bounded, continuously varying velocity-weighted amplitudes.

The ACTUAL tau=-w' is globally C1 on the positive half-line, including
R/2 and its zero extension above R, and piecewise smoother. On the
affected set r>=r0 its amplitudes and chart pullbacks are continuous and
bounded. This proof uses no tau''', no smooth replacement of w, and no
extension through r=0. Upper support and joins move inside amplitudes,
with no loss of the dominating v^-1/2 bound. Cap factors remain original.

Work in the fixed normalized target half-space with physical scalar
phi=sqrt(U) psi. Define coordinate densities
rho_t=E_t*[a sqrt(U(E_t)) dp],
j_t=E_t*[a sqrt(U(E_t)) dot E_t dp],
eta_t=E_t*[a dot E_t^U/(2sqrt(U(E_t))) dp].
Then partial_t rho_t=eta_t-div j_t against compact smooth tests exactly.
The last two densities are compactly supported in a fixed interior target
set, even though a path may have left the metric perturbation's support.
rho_t-rho_0 has the same compact-support property. CF4 supplies the
unchanged bottom/Gaussian tails in L^(6/5) intersect L^(3/2); D3 supplies
strong continuity in both norms for the whole rho_t, j_t, eta_t.
All estimates are uniform over the ORIGINAL compact center family.

## D4. Uniform scalar inverse with the required gradient topology

Let V=dot H1_0(R3_+), norm ||grad u||2, and
Z={u in V: grad u in L3}, norm ||grad u||2+||grad u||3.
Sobolev gives u in L6. Write X=L^(6/5) intersect L^(3/2).
At the hyperbolic background, phi=sqrt(U)psi converts the proper
m^2=-3/4 scalar form to the flat Dirichlet form b0=integral|grad psi|^2.
This conjugation is FIXED while varying the metric; volume/connection
variations are included in b_t, not appended to the fixed label density.

Since g_t-g0 is supported in K, b_t-b0 has smooth compact coefficients
and is a small bounded bilinear form on V (use u in L6 on K).
Thus b_t is coercive on the same V, and its inverse R_t:V*->V is C1.
To obtain the stronger estimate without circular elliptic bootstrapping,
write (A_t-A0)u=-div F_u+g_u. For u in Z,
||F_u||_(L2 intersect L3)+||g_u||_X <= C_K ||g_t-g0||_C1 ||u||_Z.
Here F contains the principal-coefficient perturbation times grad u and
compact lower-order terms times u; g contains compact grad u and u terms.
Local finite-volume embeddings and u in L6 give the displayed bound.

The explicit half-space Dirichlet inverse R0 satisfies
||R0 f||_Z<=C||f||_X and
||R0 div F||_Z<=C(||F||2+||F||3).
The first uses Sobolev duality and the order-one Riesz-potential estimate
L^(3/2)->L3 for grad R0; the second uses the order-zero Riesz transforms
at exponents2 and3. Reflection across U=0 reduces these bounds to the
usual full-space kernels. The bound also controls the reflected image.
Consequently I+R0(A_t-A0) is invertible on Z by a small-norm Neumann
series. Its inverse agrees with the V solution by uniqueness. Hence
R_t:X->Z is uniformly bounded and C1 in the compact C6 metric family.
In particular u_t=R_t rho_t is continuous in Z, including the full tails.
The required small neighborhood depends on fixed n and K, not uniformly n.

## D5. An actual difference-quotient proof retaining delta G

For phi in Z the transport identity extends from compact smooth tests:
<rho_t-rho_s,phi>=integral_s^t [<eta_l,phi>+<j_l,grad phi>] dl.
Use density, rho/eta in L^(6/5), and j in L^(3/2). Equivalently on a
compact set containing the moved support, the derivative is continuous
in W^(-1,3/2), paired with W^(1,3); globally it is continuous in Z*.
This does NOT imply continuous differentiability into V*=dot H^-1.
Compact tests are dense in Z: cutoff at infinity uses u in L6, cutoff
near the Dirichlet boundary uses the Lp Hardy estimate for p=2,3,
then mollification. No rough sample trace or per-label Green derivative is used.

Set I_t=<rho_t,R_t rho_t>. Exactly,
I_(t+d)-I_t=<rho_(t+d)-rho_t,R_t(rho_(t+d)+rho_t)>
            +<rho_(t+d),(R_(t+d)-R_t)rho_(t+d)>.
Insert the integrated transport identity in the first term. Its test
converges in Z to2u_t, while eta_l,j_l converge in their stated norms.
Divide by d and pass to the limit. For the second term use the C1 form
resolvent identity and rho_(t+d)->rho_t in V*. The result is

I'_t=2<eta_t,u_t>+2<j_t,grad u_t>-dot b_t(u_t,u_t).

The first TWO terms are the two original endpoint/preparation variations
in the fixed sqrt(U) field convention. The last is the FULL covariance
variation delta G, including the scalar action's metric and volume factors.
It is not discarded even though the source movement is compact. Since
2eta u+2j.grad u corresponds to both variations of sqrt(U)u(E), this
formula is exactly the original physical-scalar chain rule, with no
extra density factor and no second preparation term.
All terms depend continuously on t; therefore this proves genuine C1
closed-mean dependence along the declared smooth compact metric curves.

## D6. Banks, centers, topology and exact scope

Both original gapped banks remain separately labelled; their densities
are summed only with the inherited source placements. For finitely many
integer cells, transport a cell by its fixed target isometry T. If its
Euclidean conformal scale is lambda=U(TY)/U(Y), then Jac T=lambda^3 and
the flat source transforms as rho'(TY)=lambda^(-5/2)rho(Y).
Its L^(6/5) norm is invariant. The L^(3/2) integral gains lambda^(-3/4).
For a fixed hyperbolic isometry lambda^-1<=C(1+U^2+|X|^2); CF4's bounded
height and Gaussian tails, with only compact fold singularities, control
this polynomial factor. Thus each cell is still in X in one common
target chart, without assuming a common Gaussian envelope there.
The finite sum and cross terms obey the same estimates. Moved currents
have compact interior support after any of these fixed isometries.

For fixed n and a fixed compact interior K, a sufficiently small C6
metric neighborhood and C1 parameter curves in that topology suffice.
The proof gives |I'[h]|<=C_(n,K,source)||h||_C6 and a derivative continuous
along those curves. It retains every Gaussian tail and the original
C1 tau, fixed boundary representative, source centers and radial endpoints.
Uniform center bounds allow the original finite compact center measure
to pass through the limit. For W=(I-C0)/sqrt(2), W'=I'/sqrt(2), with
delta C0=0. Polarization gives the corresponding two separately labelled
scalar rows. No factor of2 or endpoint is removed.

ACCEPT actual smooth closed-mean differentiability on this topology,
assuming the faithful forward-label definition already fixed in CF1--4.
The preceding estimates verify the moving-fold step left open there;
they do NOT assert a strong H^-1 source derivative or a finite-variance
differentiated open scalar row. They do NOT extend the metric dual to
proper H1 metric perturbations. No integer-uniform/noninteger bounds,
physical BRST/state, graviton cut, entropy or full selected graph follows.

Parent JF1--3 read in full at hash
5f5cc74c20b8fc3ed2cd9a2a3d756ca412c6397c2b5a093e10816c633121fdfc.
D5 justifies its TWO-endpoint smooth transport variation together with
delta G. Its Jacobi tensor coefficient and proposed rough-metric
obstruction are the separate reviewer's scope, not certified here.

Direct guards08:30:23.153426,08:31:37.179221,08:32:53.660406:60%;
08:35:15.097740:59%. The08:32:53->08:35:15 gap141.437334 s VIOLATED
the120 s requirement. The live watcher does not cure it; lapse recorded.
Other preceding gaps114.440904,74.025795,76.481185 s were within120 s.

Final input receipts: FN hash
3fa403fa688ac516d51322cff5ffde4e0047ea8804b14c93fe3f737d74ab63e0;
source-naturality hash
57c9dc51a98e0ca245d477296f346d317684ec13f3f4b1513aceb6dc3310e559.
Only the stated passages were reread; no near-one injectivity theorem was
extrapolated to integer n. No external literature, agents, numerical
campaign, or other file writes were used.
Direct08:37:31.426334 UTC:59%. Its gap136.328594 s also VIOLATED120 s.
Both cadence violations are recorded; no research is excused by the watcher.
Mathematical proof complete. Monitor shutdown and final guard follow.

Final direct08:39:02.537121 UTC:59%, gap91.110787 s. Watcher69883
stopped with confirmed exit130; all remaining samples through08:38:24
were inspected, all59%/continue. No pause/unknown occurred. Maximum direct
gap141.437334 s, with the two violations stated above. Shutdown/final guard
completed about2.5 seconds after08:39; this deadline lapse is recorded.
Only this essential operational receipt followed; no further research.
No agents or owned monitors remain. Final hash announced separately.
