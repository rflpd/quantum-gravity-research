# Actual geodesic source under smooth replica transport

2026-10-28. Independent sidecar; owns only this file. Started18:43:10UTC;
parent-assigned partial checkpoint18:47, physics stop18:50. No agents.
GT1--5 were saved by18:46:38UTC. Final scope: YES for the exact displacement,
residual charged boundary source, and its continuum FIRST-VARIATION functional;
no proof here of a global finite-n family of the original geodesic regulator.

## GT1. The original row, without extra measure transport

Write C=sqrt(2pi), tau=-w_radial', mu=C z^(-1/2) tau(z) f_c(X).
G1 holds the ORIGINAL coordinate density mu dz d2X fixed and gives
delta O[h]=-int mu xi[h].partial phi. G10's div(mu xi) is the SAME
variation after changing variables, not another preparation term.
No separate delta sqrt(g), heat-kernel variation or variation of C0 is added.
Both endpoints of (O_c^2-C0_cc)/sqrt(2) retain the same original c label.

## GT2. Exact radial identity for h=Lie_V(z^-2 delta)

For V^z/z -> sigma(X), V^i -> v^i(X), put W=V^z/z. Then
h_zz=2 z^-1 partial_z W and h_zi=z^-2(partial_z V^i+partial_i V^z).
The G1 radial integrals give, without equations of motion,

    xi^z=z int_0^z partial_s W ds=V^z-z sigma,
    xi^i=V^i-v^i+(z^2/2)partial_i sigma.

For the second line, integrate
-(1/2)int_0^z (z^2-s^2)partial_s(partial_i W) ds;
its lower face is +(z^2/2)partial_i sigma, and its remaining integral
cancels +int_0^z partial_i V^z ds from h_zi. Consequently

    xi=V-V_res,
    V_res^z=z sigma,   V_res^i=v^i-(z^2/2)partial_i sigma.       (GT1)

This retains the lower integration constant; discarding it would wrongly
turn a boundary-charged transformation into a proper gauge cancellation.

## GT3. Actual unwrapped boundary data

Use z=a sinh(vopt)/D, x=a cosh(vopt)sinh(u)/D, y=a sin(theta)/D,
D=cosh(vopt)cosh(u)+cos(theta). At vopt=0, set zeta=x+i y and
w_cyl=u+i theta, with ORIGINAL 0<theta<2pi on both banks. Then

    zeta=a tanh(w_cyl/2),
    v^zeta=-(a^2-zeta^2)w_cyl/(2a),
    sigma=-1+(x u-y theta)/a=Re(partial_zeta v^zeta). (GT2)

Indeed V=-sinh(vopt)cosh(vopt)partial_vopt-theta partial_theta
-u partial_u gives V(log z)->-1+(u sinh(u)-theta sin(theta))/D(0).
Holomorphic differentiation gives partial_zeta v^zeta=-1+zeta w_cyl/a.
Thus partial_i v_j+partial_j v_i=2 sigma delta_ij: the leading fixed
Poincare boundary metric is preserved. V^z=z sigma+O(z^3), V^i=v^i+O(z^2)
locally away from y=0, so the original G1 integrals converge.
The residual vector has (Lie_Vres g)_zz=(Lie_Vres g)_zi=0 and
(Lie_Vres g)_ij=-partial_i partial_j sigma. It is not generally Killing.

For zeta in the upper bank, the lower-bank value at conjugate zeta obeys

    w_cyl(conjugate zeta)=conjugate w_cyl(zeta)+2pi i,
    v^zeta(conjugate zeta)=conjugate v^zeta(zeta)
                         -pi i(a^2-conjugate zeta^2)/a.

In particular sigma(x,-y)=sigma(x,y)+2pi y/a for y>0.
The extra vector is the boundary value of -2pi partial_theta and cannot
be discarded by reflecting to a negative angle. Crossing theta=pi is
harmless in the unwrapped chart; crossing the replica seam is not.

## GT4. Combined scalar endpoint and effective coordinate density

For the transported smooth scalar kernel, its endpoint Lie_V phi term
plus the ORIGINAL geodesic row -xi.partial phi is V_res.partial phi.
After integration by parts in the ORIGINAL Poincare source labels,

    delta O_combined=int mu V_res.partial phi=int s_eff phi,
    s_eff=-div_(z,X)(mu V_res)
      =-C z^(-1/2){f sigma(z tau'+tau/2)+tau div_X(f v)
                              -(z^2 tau/2)div_X(f grad_X sigma)}. (GT3)

The sign in the proposed density is correct. Equivalently RS8 gives
dot(mu)-Lie_V(mu)=div(mu xi)-div(mu V)=-div(mu V_res).
One may use this combined expression OR the fixed-density transport plus
the geodesic row, never both. A separate fixed-cone period derivative is
also not added to the smooth-domain pullback derivative RS5--6.

## GT5. Boundary faces and the actual finite regularity

All integrations first use the inherited smooth scalar/domain regulators.
At z=epsilon the residual flux is mu V_res^z phi
=C epsilon^(1/2) tau f sigma phi=O(epsilon^2) for the original
normalizable phi=O(z^(3/2)); the corresponding source-paired Dirichlet
leg has the same vanishing boundary factor. This uses Dirichlet behavior,
not the false claim w(0)=0. For the geodesic row alone xi^z=O(z^3)
gives an even smaller face. At R, tau(R)=0; at R/2, tau and tau' are
continuous, so there is no internal surface delta. The cap and its
derivatives vanish at |y|=g. Gaussian decay removes spatial-infinity
faces against smooth regulated fields of at most polynomial growth.
The later source-domain extension uses a bounded covariance form, not
a claim about arbitrary unsmeared operator values on those faces.

On each closed bank |y|>=g, the inverse cylindrical branch is smooth:
|v|<=C(1+|X|)^2, |sigma|<=C(1+|X|), |grad sigma|<=C,
and Delta_X sigma=0. The constants depend on a,g, not X.
These follow directly from bounded u, 0<=theta<=2pi, and
partial_zeta w_cyl=2a/(a^2-zeta^2), whose poles lie outside both banks.
Let B_c denote the braces in GT3 and let

    R_tau^2=int_0^R (|tau|^2+z^2|tau'|^2) dz,
    W_8(f)^2=int_R2 (1+|X|)^8 (|f|^2+|grad f|^2) d2X.

Both are finite for the ORIGINAL C2 radial profile and capped Gaussian;
no extra smooth collar or source replacement is required. In optical
variables the effective source is

    Q_eff=-C(a/D)^(5/2) B_c,
    ||Q_eff||_L2(dtheta dmu_opt)^2
       =pi/(2a^2) int P |B_c|^2 dxdydz
       <=C_(a,g,R) R_tau^2 W_8(f)^2,                  (GT4)
    P=(a^2-|X|^2-z^2)^2+4a^2 y^2.

This is an explicit sufficient finite norm. The leading bracket at z=0
need not vanish, so Q_eff is NOT assigned a Dirichlet H^(1/2) domain.
Its support stays in the same closed optical source rectangle and strict
angular gap. The L2 source-covariance form used by the parent's fixed-density
proof therefore admits the combined first-variation insertion. No second
derivative or quadratic finite-n remainder is inferred from this argument.

## GT6. Fixed C0, exact factor, and the finite-family limitation

Let mathcal B be the original symmetric real scalar covariance form on
the positive-sheet angular L2 source class, with the inherited common
IR/domain prescription. The smooth-kernel PLUS geodesic-source first
variation constructed above is

    delta C_cc=mathcal B(Q_eff,c,Q_c)+mathcal B(Q_c,Q_eff,c)
              =2 mathcal B(Q_eff,c,Q_c),
    delta <(O_c^2-C0_cc)/sqrt(2)>
              =sqrt(2) mathcal B(Q_eff,c,Q_c).            (GT5)

C0_cc is the ORIGINAL fixed reference, so delta C0_cc=0. No replica
recentring is made. Both banks use their ORIGINAL f_c and unwrapped theta;
there is no assumption that the transported bra is reflection paired on
the variable-period cover. Apply the same replacement separately at each
already-present scalar endpoint; no new independent source labels occur.
The covariance bound gives |delta C_cc|<=2 C_B ||Q_eff,c||_2 ||Q_c||_2,
uniformly on the original compact center set. Center integration against
the original finite-variation measure and its paired quadratures is allowed
by the same Gaussian estimates. No center-dependent C0 derivative is added.

Precisely what is proved: at fixed spatial/source/domain regulators the
declared geodesic row has GT1--3, and its COMBINED scalar first variation
has the unique continuous source-form extension GT4--5 as regulators are
removed in the inherited order. On regulated scalar test fields the surface
terms above vanish. The bounded form and L2 convergence of the sources then
define the continuum first-variation functional. This does not exchange
an n-difference quotient with an unproved global geodesic-family limit.

Outstanding finite-family obligation: construct the actual geodesic
embedding for g_n at all original boundary labels, keep its defining
function and bank/seam prescription, control possible caustics/chart poles
and Gaussian tails uniformly in n, and prove that its transported source
difference quotient converges to Q_eff in the covariance form (strong L2
would suffice). The parent's controlled finite-n F_n map on optical B
alone does not prove this statement for the metric-defined geodesic map.
Accordingly GT5 is a continuum first-variation insertion, not an asserted
derivative theorem for that as-yet-uncontrolled complete finite-n family.

The residual PBH vector is generally nonproper and carries boundary data;
the preparation response need not vanish. This calculation does not dispose
of seam/joint charges, vary a physical gravitational cut, or establish a
metric-mixed attachment or Q_AB response. It is not an entropy calculation.

## Read receipt and operational record

Targeted reads, not blanket audits; SHA256 at18:44UTC:

- Original G1--4 and G10 source/row prescription, ordered_geodesic_row_review:
  `1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a`.
- RS5--8 geometry, seam and source transport, replica_right_sewing_review:
  `9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933`.
- Original interior_normal_results_20261015 (including xi/boundary conditions):
  `89b7be662a413ca47f36adeb3bbb13d5b2de98a75cc5438618fb7d5558be7d6a`.
- OS1--3 chart/source domain, optical_source_domain_20261026:
  `22d37445b60190322bcc8cd29f65ff65cc1f1dedbaf8ee4e229fe37ce92c26df`.
- Complete smooth_replica_transport_candidate_20261028, contextual only:
  `70f54cd2f016a5e9c6c1caf8c303b0a1fd943c67d02c4228947cd3de7dfb9bd7`.
- CS1--2 weighted source norms, compact_sobolev_argument_20261028:
  `3a9f2d4b01b265d32da8314d0c98db51db7a66ef3daaadc66d910e8d9ef38637`.

The parent's new smooth_replica_transport_argument hash
`f8b22a54ef8b38a576d56aaf03db5245837a609def2e6bfae51e0b7a47740f67`
was supplied in the task but is NOT a read/audit receipt here. Its separate
domain review supplies the fixed-density finite-map theorem; this sidecar
checks the disjoint actual geodesic/source first-variation ingredients.
No external claims or extra algebra scripts were needed. Parent tests of
GT1 and transport formulas remain independent of this handwritten proof.

FINAL/stable closeout18:49UTC. Fresh direct guards:18:43:11 (77%),
18:43:59 (77%),18:45:11 (76%),18:46:38 (76%),18:48:50 (75%).
The last direct interval was about132s, exceeding the120s requirement;
the live45s watcher did not cure that lapse. Its output was inspected
during work and it was stopped at18:48:50, exit130. Physics is stopped;
no further derivation or edit after the final hash notification.
