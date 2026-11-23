# Finite replica scalar source-family review

2026-10-28. Independent sidecar; only this new file owned, no agents.
Started19:11:51UTC; parent checkpoint19:17, physics stop19:20.
Exact parent read hash (complete text read, targeted audit FN3--5):
`3fa403fa688ac516d51322cff5ffde4e0047ea8804b14c93fe3f737d74ab63e0`,
`docs/holographic_bulk_finite_replica_family_argument_20261028.md`.
FINAL scoped verdict: FN3--5 pass, conditional on the separate actual
embedding/domain theorem FN1--2. Exact pushforward, weighted covariance
bound, strong first derivative and agreement with GT are established below.

## SF1. Precisely the geometric input needed

Assume a common n interval with actual boundary-normal embedding Psi_n,
injective on the two source banks together, with a common inverse
neighborhood from the enlarged banks/radial slab. Require Psi_1=identity,
U=z lambda_n with lambda_n uniformly positive. Require uniform C2 bounds
on Psi_n-I, C1 bounds on partial_n Psi_n, and uniform first coordinate/n
derivative bounds on lambda_n and J_n=det D Psi_n, with continuous dependence
on n; require J_n uniformly positive. Uniform bounded inverse horizontal displacement,
U<=2R on source support, and preservation of the z=0 boundary are used.
These are consequences claimed in FN1--2, NOT proved by this sidecar.
Local metric nondegeneracy alone would be insufficient.

Also retain identification with the original smooth-replica scalar kernel
on its transported normalizable domain, not merely some local FG metric.
All source endpoints must use the SAME target isometry and the inherited
unwrapped banks and source labels. These are required family inputs.

## SF2. Exact change of variables, including the physical field factor

Let C=sqrt(2pi), F_c(z,X)=tau(z)f_c(X), tau=-w_radial'. In geodesic labels
the original row is C int F_c(z,X) phi(Psi_n(z,X))/sqrt(z) dz d2X.
Writing the target field as phi(Y)=sqrt(U) psi(Y), then changing variables,
gives exactly

    O_c,n=C int F_c,n(Y) psi(Y) dY,
    F_c,n=[F_c sqrt(lambda_n)/J_n] o Psi_n^-1.        (SF1)

Thus FN6 has the correct square root, Jacobian and direction of inverse.
There is no extra sqrt(g) in this ORIGINAL coordinate density, nor a
second inverse-embedding row to add to the already embedded operator.
The unsmeared physical kernel is sqrt(U U')G_D(Y,Y'), so the covariance
is C^2 B_D(F_c,n,F_d,n). C is absent from F_c,n itself.

The original radial integration by parts uses Dirichlet psi at z=0 and
w_radial(R)=0, not w_radial(0)=0. Its fixed C0 includes the old normal
contact; the flat Dirichlet representation does not delete that contact.

## SF3. Weighted Schur bound on the full Gaussian plane

Set Omega=(0,2R) times R2, omega_b(Y)=exp(-b|Y_parallel|^2), b>0,
and ||F||_b=||F/omega_b||_L2(Omega). The positive image kernel obeys
0<=G_D(Y,Y')<=1/(4pi|Y-Y'|). For K_b=omega_b G_D omega_b,

    sup_Y int_Omega K_b(Y,Y') dY'
       <=(1/(4pi))(int_(|r|<1) |r|^-1 d3r
                    +int_Omega omega_b(Y') dY')
       =1/2+R/(2b).                                  (SF2)

Here omega_b(Y)<=1, the first integral is2pi, and the second is2R*pi/b.
The reversed bound is identical by symmetry. Schur therefore gives
|B_D(F,G)|<=(1/2+R/(2b))||F||_b||G||_b, proving FN8 with an explicit
sufficient constant. The bound is uniform down to U=0 and does not need
a vanishing source trace, an unweighted inverse-Laplacian bound, or an
artificial reflecting wall at2R. The slab restricts sources, not G_D.

## SF4. Moving images, original C1 regularity and strong differentiation

There is a harmless analytic way to make the parent's common-inverse
statement precise. Multiply Psi_n-I on each enlarged bank by fixed smooth
cutoffs which are1 on the original source support, vanish before the
enlarged lateral edge, and vanish above the enlarged radial interval.
Extend the result by zero and add identity. For a smaller n interval this
is a globally C1-small, bounded-displacement diffeomorphism of the half-space;
its normal component is still z times a positive factor. It agrees with
the actual embedding wherever F or its first derivatives are supported.
This extension is solely a change-of-variables proof device, not a new
physical embedding outside the source. It makes F_c,n a composition on one
fixed half-space and gives the identical zero-extended transported source.

Alternatively the common inverse neighborhood plus the strict source
margins gives the same result. At the lateral edges the original cap is
zero with its first derivatives. At the upper support end tau(R)=tau'(R)=0,
so its zero extension is C1; the R/2 join also has matching tau,tau'.
At the BOTTOM, tau(0) need not vanish. There is no moving-boundary delta
because U=0 is preserved and the normal velocity is O(z). No extension
by zero across a moving negative-z interface is being differentiated.

For a_n=sqrt(lambda_n)/J_n and X_n=Psi_n^-1, the ordinary derivative is

    dot X_n=-(D Psi_n)^-1 dot Psi_n,
    partial_n F_c,n(Y)=[(partial_n a_n)F_c
              +grad(a_n F_c).dot X_n]_(X=X_n(Y)).       (SF3)

Here dot X_n in the brackets is evaluated along the inverse point; all
coefficients are uniformly bounded by SF1. The only source derivatives
are tau', grad f_c. Neither tau'' nor a second n source derivative occurs.
The original C2 w_radial supplies exactly tau in C1 with these support
joins; no replacement by an infinitely smooth radial profile is used.

Let all original centers satisfy |c|<=M and let the inverse horizontal
displacement be at most D0. Gaussian decay and bounded cap derivatives give

    |F_c,n(Y)|+|partial_n F_c,n(Y)|
       <=A(1+|Y_parallel|) exp(-alpha|Y_parallel|^2) 1_(0<U<2R),
    alpha=1/(4 ell^2).                                (SF4)

A depends on SF1, M,D0, ell, cap C1 and ||tau||_C1([0,R]), uniformly in n,c.
This follows from |X_parallel-c|^2>=|Y_parallel|^2/2-(M+D0)^2.
Choose ANY 0<b<alpha, for example b=1/(8 ell^2). Dividing SF4 by omega_b
leaves an L2 dominating function on the finite slab. Pointwise continuity
of the first derivative in n and dominated convergence make partial_n F_c,n
continuous in ||.||_b. Integrating that derivative between1 and n proves
FN7 as a strong derivative. This is stronger than a merely formal trace
or distributional moving-boundary argument. No quadratic remainder follows.

Center derivatives only insert further finite Gaussian polynomials; uniform
center continuity and the original finite-variation integration are valid.
For source exhaustions choose smooth cutoff families compatible with these
C1/Gaussian bounds. Their transported sources AND first derivatives converge
in ||.||_b, so differentiation commutes with that controlled exhaustion.
An arbitrary discontinuous moving cutoff is not licensed by this statement.

## SF5. Actual covariance derivative, original GT coefficient and C0

SF2--4 prove FN9 under SF1: C_cd(n)=C^2 B_D(F_c,n,F_d,n) is C1 and

    dot C_cd=C^2[B_D(dot F_c,F_d)+B_D(F_c,dot F_d)].      (SF5)

No pointwise derivative of the singular covariance is needed for this step.
At n=1 let W=dot Psi_1. Differentiating SF1 gives

    dot F_c=-div(F_c W)+(W^z/(2z))F_c.                 (SF6)

The last term is essential: it comes from phi=sqrt(U)psi, not a choice
of stress-tensor improvement. For W^z=z sigmahat and
W^i=vhat^i-z^2 partial_i sigmahat/2, it reads

    dot F_c=-{f_c sigmahat(z tau'+tau/2)+tau div(f_c vhat)
                          -(z^2 tau/2)div(f_c grad sigmahat)}.

This agrees exactly with GT3's coefficient after removing its prefactor
C z^-1/2, with v,sigma replaced by vhat,sigmahat. The sign, radial half,
ordinary source derivatives and both same-c scalar endpoints are retained.

The difference k=vhat-v=-zeta-i pi(zeta^2-a^2)/(2a) is one common quadratic
holomorphic generator. Its PBH lift is an H3 Killing vector because
Re(k')=-1+pi y/a is affine, so the Hessian of its Weyl factor vanishes.
It is the SAME generator on both original unwrapped banks, not a bankwise
negative-angle replacement. Physical-kernel invariance can be checked
directly from FN5: setting chi=1+|Y-Y'|^2/(2UU'),

    G_phi(Y,Y')=(1/(4pi)){[2(chi-1)]^-1/2-[2(chi+1)]^-1/2}.

Here chi is the hyperbolic distance invariant. Thus the two endpoint
Killing derivatives cancel in the covariance. Importantly G_D by itself
is NOT invariant under a general target H3 isometry; its sqrt(UU') field
factors are precisely why SF6 contains the half term. One common
n-dependent target isometry therefore preserves the finite covariance
and makes SF5 agree with the original GT first-variation functional.
Independent endpoint or bank isometries would not justify this cancellation.

Equivalently, the infinitesimal Ward identity can be paired with the
Gaussian sources: the Killing generator grows at most quadratically,
the first source derivatives remain polynomial times Gaussian, normal
velocity is O(U), and first derivatives of the 3D Coulomb singularity are
locally integrable. There is no new diagonal contact from a FIRST derivative.
The original Dirichlet normal contact in C0 is retained as noted in SF2.

For the original quadratic source Q_c=(O_c^2-C0_cc)/sqrt(2),

    partial_n <Q_c>|_1=dot C_cc/sqrt(2)
                     =sqrt(2) C^2 B_D(dot F_c,F_c).     (SF7)

C0 is fixed, with no n-dependent recentering. The source center measure,
same-center pairing, cap/reflection labels and normal/radial profile remain
the original data. Controlled paired center quadratures and source limits
commute with this derivative by SF2--4. No separate GT row or fixed-cone
period insertion is added to the already transported smooth-family response.

## SF6. Verdict and remaining logical boundary

YES: FN3--5 pass in the stated conditional scope. The moving-image step
can be made rigorous by SF4; tau in C1 is sufficient; the weighted Schur
bound is valid; and the exact first derivative has the stated sign/factors.
The required source norms and topology are explicit, not just formal.

This upgrades the previous regulated scalar first-variation functional to
an actual finite-family covariance derivative IF the separately reviewed
Psi_n is the original global geodesic family and has SF1's fixed inverse
coverage and transported scalar domain. If only a local FG metric/map were
available, SF5 would instead describe a surrogate family and that upgrade
would not follow. This review does not independently certify FN1--2.
The parent reports at19:16 that the separate embedding review accepts them;
that report is recorded, not substituted for an independent geometry audit.

No metric-mixed source derivative, Q_AB, physical graviton kernel/cut,
ordered E/L value, determinant or full entropy is established here.

## Exact read receipt and closeout

The full parent text was read at the hash at the top, with FN3--5 audited
and FN1--2 used only as hypotheses. Its hash was rechecked unchanged at
19:18. Targeted inherited reads (not full re-audits):

- Original ordered geodesic row G1/density prescription:
  `1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a`.
- Endpoint source review ES1 normalization/contact and nearby context:
  `959dc8e738be4a242253f48e51f91b2f5dfb545e49ae7e12646b281c40789920`.
- Prior actual geodesic review GT4--6 source bound/first-variation scope:
  `3a428b60f365776018bd125d03f53c49f80bd2e7b74339dfa1558002b57f2660`.
- Scalar spectral review section1 and its state-wording addendum:
  `4241c523b1642964dce27261690828d1a51d3bea720a2130322018af9f5d2690`,
  `b12994ab82f4f4bbea5c0856f37eb5df8ceff26eb66a3a35c121b1681db714bf`.

The separate normalized embedding review, including its reported NE6
inverse coverage, was reported accepted by the parent; it was not read or
re-audited here. The complementary reviews must be composed at their actual
read hashes. No new external claims, nested agents, algebra scripts or test
reports were created. The parent's algebra controls are separate evidence.

FINAL/stable closeout19:19UTC, before the19:20 physics deadline. Partial
source/Schur results were saved19:14 and differentiation bounds19:15,
before the19:17 partial checkpoint; final conclusions were saved19:17:16.
Direct guards:19:11:52 (73%),19:14:05 (72%),19:15:17 (72%),19:17:16 (72%),
19:19:03 (71%). The first interval was133.4seconds and exceeded120seconds;
later intervals complied. The live45s watcher was confirmed and inspected
but did not cure that first lapse. Watcher16715 stopped19:19:03, exit130.
Physics is stopped; only this file was changed; no edits after final hash.
