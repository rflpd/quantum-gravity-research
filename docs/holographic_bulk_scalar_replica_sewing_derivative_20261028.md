# Fixed-background scalar replica sewing derivative — 2026-10-28

New sidecar only; all older files remain frozen. No nested agents.
Start18:09:58 UTC; parent checkpoint18:17, physics stop18:20.
Initial live quota81% at18:10:00; own watcher2194 confirmed live and inspected.
Reserve30%; stop<=35% or unknown. This is a fixed optical-background result.

## 1. Exact covariance and its period derivative

Keep h=sqrt(-Delta_opt-1/4) in the inherited odd/Dirichlet H2 realization,
beta=2pi, and every source endpoint at its ORIGINAL angle in [0,beta].
Write tau=|theta1-theta2| and L=beta n; first assume 0<=tau<L.
The normalized free Gaussian trace with period L, or the inverse of
-partial_theta^2+h^2 with periodic sewing, has spectral covariance

    C_n(tau)=[exp(-h tau)+exp(-h(L-tau))]/[2h(1-exp(-L h))]. (S1)

For each frequency omega>0, both exponentials solve the homogeneous
ODE away from coincidence. Periodicity and the derivative jump
C_n'(0+)-C_n'(L-)=-1 fix its coefficient. Equivalently, summing the
positive image kernels exp(-omega|tau+kL|)/(2omega) gives S1.
There is no extra factor n and no 1/n source rescaling: both endpoints
remain on the specified positive sheet. This is the normalized covariance,
not its unnormalized determinant-weighted numerator.

Let b_n(omega)=(exp(beta n omega)-1)^(-1). Then
C_n(omega,tau)=exp(-omega tau)/(2omega)+b_n(omega)cosh(omega tau)/omega.
At fixed h,tau, spatial coordinates and source density,

    dot C(omega,tau)=-beta cosh(omega tau)b_1(omega)(1+b_1(omega))
                   =-beta cosh(omega tau)/[4sinh^2(beta omega/2)]. (S2)

The sign is negative; the zero-temperature/image-free term has zero
period derivative. This is an explicit new sewing insertion, not a
metric variation of the minimally coupled scalar stress operator.
For fixed finite regulator it is also -beta times the connected
insertion of the free angular Hamiltonian into the normalized ordered
scalar two-point trace. The connected subtraction differentiates Z_n.

## 2. Threshold, ultraviolet behavior and actual-source admissibility

At omega->0, dot C=-1/(beta omega^2)+beta/12-tau^2/(2beta)+O(omega^2).
Likewise C_n=1/(beta n omega^2)+beta n/12-tau/2+tau^2/(2beta n)+O(omega^2).
There is no finite scalar value at omega=0. The fixed H2 Dirichlet
realization has continuous threshold and NO added zero eigenprojection.
A finite-volume regulator with an actual zero eigenmode would require
its inherited treatment; it cannot be covered by assigning S2 a finite value.
For tau<=beta-epsilon and omega>=1, every fixed finite tau derivative
of dot C is bounded by C_k omega^k exp(-epsilon omega). At tau=beta,
its high-frequency limit is instead -beta/2; at tau=0 it decays as
-beta exp(-beta omega). Coincident endpoints do not spoil the derivative;
the problematic ultraviolet limit is opposite sides of a period seam.

The actual original endpoints have theta in [theta_g,beta-theta_g],
with theta_g=2 atan(g/a)>0 and g=tanh(.25)/2. Hence tau<=beta-2theta_g.
For |n-1|<theta_g/beta the same high-frequency margin remains positive.
No endpoint/source coordinates are divided by n, and no density is changed.
Keep the actual Q_c,theta=sqrt(2pi)(a/D_theta)^(5/2)(-w'(z))f_c(x,y).
OS3 gives common CLOSED optical compact support C, including v=0.
Its odd extension has only H_D^s, s<1/2, generally not H_D^(1/2).
The established angular integral I0(c)=int_0^beta ||Q_c,theta||_2^2 dtheta
is finite, uniformly on the original compact center set. No stronger
unevolved scalar boundary condition or arbitrary source graph order is used.

The frozen optical spectral kernel e_omega^D(X,Y) is O(omega^2) on
C times C, with every fixed local spatial derivative. Its explicit
reflection formula extends this bound to the closed boundary v=0.
Multiplying S2's O(omega^-2) therefore gives an integrable O(1) threshold
kernel. Removing 0<omega<mu costs O(mu) in the local bilinear operator
norm L2(C) times L2(C), also with any fixed local endpoint derivatives.
This is NOT the global assertion Q in D(h^-2) or dot C Q in L2(H2).
High frequencies are bounded operators, and the actual angular gap makes
the derivative arbitrarily smoothing there. The resulting uniform bound is

    |<f,dot C(tau)g>|<=C_C,gap ||f||_2 ||g||_2, supp f,g subset C. (S3)

Thus the ORIGINAL same-center covariance derivative exists as a form:

    dot C_cc=int_0^beta dtheta1 dtheta2
       <Q_c,theta1,dot C(|theta1-theta2|)Q_c,theta2>,
    |dot C_cc|<=C beta I0(c).                              (S4)

Use the original real bilinear covariance pairing (polarize for other labels).
Uniform bounds near n=1 justify differentiation and infrared removal under
the actual angular integral; finite-variation center integration follows.
Source-center differences obey the same bound. The frequencywise negative
sign in S2 is not a claim of a sign for every two-angle smeared quadratic form.
An in-memory symbolic differentiation, after rewriting cosh in exponentials,
checks S2 exactly; the infrared series above was checked independently.

## 3. Concrete source and endpoint insertions this variation supplies

Let Q_c^source=(O_c^2-C0_cc)/sqrt(2), distinguished from the optical
linear density Q_c,theta. Fixed C0_cc=C_1,cc is NOT varied or recentered:

    partial_n <Q_c^source>_n|1=dot C_cc/sqrt(2).             (S5)

For an off-diagonal source use its ORIGINAL two labels and polarization;
no independent endpoints or new bilocal preparation have been introduced.
In physical scalar variables dot G(X,Y)=N(X)^(-1/2) dot C(X,Y)N(Y)^(-1/2),
with lapse and coordinates held fixed. Set dot L_c(p)=int dmu_c(p')dot G(p,p').
The derivative of the DIRECT endpoint attachment is the explicit linear row

    dot R_c[h]=-sqrt(2)int dmu_c(p)xi^mu[h](p)partial_mu dot L_c(p)
              =-<dot P_cc,h>/2.                            (S6)

Both original normal/geodesic rows, fixed labels, density and radial path
are retained. In the old P formulas replace psi_c=L_c/sqrt(z) by
 dot psi_c=dot L_c/sqrt(z) in U_c,V_c,W_c, holding f_c,w' fixed. Explicitly,

    dot P_zz=-sqrt(2)N{f_c U[dot psi_c]+(1/2)div(f_c grad W[dot psi_c])},
    dot P_zi=-sqrt(2)N z f_c partial_i V[dot psi_c], dot P_ij=0. (S7)

This is a new insertion obtainable from the period derivative, not an
additional copy of the original preparation P. Mixed zi/iz counting stays
unchanged. Formula S6 first holds on the inherited smooth regulated domain;
S2--3 supply local endpoint-derivative limits. A uniform pairing against an
arbitrary noncompact/rough metric direction is NOT proved by S3 alone.
Original normal-contact terms are kept in G and C0; changing the period
does not remove the canonical jump or authorize w(0)=0.

More generally, on a common finite regulator and a FIXED original vertex
window, NQ13's attachment J_A,n has the explicit sewing derivative

    sqrt(2) dot J_A = ell_1,A dot G ell_2^T+ell_1 dot G ell_2,A^T
       -ell_1 dot G K_phi,A G ell_2^T-ell_1 G K_phi,A dot G ell_2^T. (S8)

Here ell, ell_A and K_phi,A are held fixed in the original labels; their
variation and moving-window terms belong to a different derivative below.
This includes both propagator positions in the bulk row, not only an
endpoint trace. Equivalently, at a fixed smooth local metric background,

    dot K_c=2sqrt(2)S(L_c,dot L_c)-dot P_cc,                (S9)

where S is the ORIGINAL minimal polarized stress and its metric is fixed.
The physical full attachment keeps its original half factor. S8--9 are
regulated insertion identities; full vertex integration requires its
own spatial/source domain, not just the scalar two-point form bound.

In the per-sheet marginal construction the scalar circle is closed with
period beta on EACH sheet, so this covariance/attachment period derivative
is absent (C_1 and J_A,1 are used). Scalar sheet counting, determinants and
normalization can still have n derivatives. S5/S8 isolate a concrete
cyclic-sewing contribution missing from that covariance replacement; they
do not identify the complete joint-minus-marginal entropy coefficient.

## 4. Missing derivatives for the complete replica problem

S1 varies only the period of ONE FIXED optical operator/domain. In the
original physical geometry this is a fixed-background thermal/conical
variation, not automatically the smooth gravitational replica saddle.
The reference h has not acquired a reflecting RT wall or a new zero mode.
The scalar coincidence jump is independent of n; its derivative vanishes.
Period/seam identification still varies, so dot C need not be a beta-periodic
kernel on a fixed circle. The source's strict gap avoids the moving join.

The complete derivative requires the following additional, labelled terms:

1. Geometry/operator: if h_n^2 changes, differentiate its functional calculus
   (a Frechet derivative, not a commuting scalar derivative), as well as the
   lapse factors N_n^(-1/2), volume, index raising and the MINIMAL stress.
   Formula S9 omitted dot S intentionally. Covariance-domain/gauge choices
   and moving interfaces can contribute beyond a bulk differential operator.
2. Source/angle transport: differentiate both density/embedding rows ell_i,
   their geodesic metric rows ell_i,A, endpoint angles and the original measure.
   In a common optical description the source covariance derivative has
   <dot Q1,C Q2>+<Q1,C dot Q2> in addition to <Q1,dot C Q2>;
   a moving separation adds dot tau partial_tau C. Fixed C0 remains fixed.
   Original Gaussian, collar, cap, centers and reflected banks are transported,
   never replaced by an n-rescaled point-primary source or independently wrapped.
3. Attachment/window: S8 gains dot ell, dot ell_A and dot K_phi,A terms
   whenever these objects vary. Moving angular integration limits, extra sheets,
   original E/X vertex tags and metric-path/cut contacts must be differentiated.
   An insertion on one specified sheet is not multiplied by n without a ledger.
4. Metric/cut response: NQ13 additionally requires the derivative of C_g and
   rho_g and its centering, with the same metric propagator/current, constraint,
   gauge/ghost and interface blocks. In NQ13 notation Y_A=C_g[J_A]-rho_g a_A,
   a_A=Tr C_g[J_A], so dot Y_A=dot C_g[J_A]+C_g[dot J_A]
   -dot rho_g a_A-rho_g Tr(dot C_g[J_A]+C_g[dot J_A]) in a fixed cut space.
   A moving cut basis carries its own induced identification/connection terms.
5. Determinants/normalization: S1--2 already include the scalar thermal Z_n
   subtraction. For a finite Gaussian block, dot log Z=-Tr(K^-1 dot K)/2,
   with measure and sewing-map terms if its integration space changes. This
   statement belongs on a common finite regulator; the continuum determinant
   need not exist without its original normalization. Keep scalar determinant,
   metric/ghost factors, Schur normalization and all NQ1--4 state/source jets.
   A normalized two-point derivative alone cannot compute their entropy terms.

The frozen smooth-saddle comparison RS5 uses g_n=F_n^*g_1 with
F_n(rho,theta,u)=(n rho,theta/n,u/n). RS6 gives the pulled-back kernel
only with the transported FULL domain; RS8 gives dot s-Lie_V s for the
source density. Its seam jump and induced joint/constraint contributions
are retained. This is a DIFFERENT parameterization from holding h and all
labels fixed while changing the period. Do not add S2 again if the same
sewing change is already contained in the transported-domain derivative.
A bulk identity away from the seam does not settle the complete cut kernel.

## 5. Decision, scope and read receipt

S1--4 establish an admissible original-source covariance sewing derivative;
S5--9 give explicit useful source/endpoint/bulk insertions at fixed background.
No full joint-minus-marginal entropy, selected E/L equality or physical
replica sewing theorem follows. In particular an actual N_EP estimate for
 dot P needs the physical boundary factors and joint closed-rectangle kernel
bounds; S3 alone does NOT prove it. That follow-up is not performed here.
Read scope: scalar spectral conventions/contact formulas; OS1--7; compact
fold IR1--8; compact Sobolev CS1--2; NQ12--13 and its marginal warning;
replica sewing RS2--9a, including its geometry/source transport qualifications.
Exact principal inputs: NQ SHA256
`814f84b4fcc6454aea53098e049b7e4193290478a9e0481ccc690114ce915c55`;
replica sewing SHA256
`9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933`.
No endpoint draft was re-reviewed, no nested agents or extra files written.
Operational correction: 18:11:31--18:13:34 was about124 seconds between
direct guards, exceeding120 seconds; background monitoring does not cure it.
Final mathematical save UTC: 2026-10-28T18:17:52.348440+00:00

Closeout: S1--9 were saved by18:15:06, before the18:17 partial checkpoint.
The requested geometry/source/cut/determinant ledger was saved18:17:52.
Own watcher2194 stopped; exit130 confirmed. Latest direct quota80%.
FINAL, no further edits after this receipt. Closed UTC: 2026-10-28T18:18:26.142275+00:00
