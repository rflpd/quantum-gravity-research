# Original raw density moments: base regularity and replica secant

2026-10-28. Independent sidecar; only this new file owned; no agents.
Started19:59:08UTC at63%; own45s watcher25992 confirmed live. Partial20:05,
physics stop20:10. Current413-hash checkpoint/results read before candidate.
Candidate read SHA256:
`64cc87e756301ca1ca401f342752e948c84bbbddcfca40e5a73747b2bc318fe2`.
Primary scope: original-coordinate moment coefficients and their secant.
Optical frame derivatives and the compactified infinity/cusp are assigned
to the complementary reviewer; no global optical conclusion is assumed here.

## RM1. Actual source and finite derivative order

Let C=sqrt(2pi), kappa=sqrt(2)C, F_c(z,X)=tau(z)f_c(X), q_c=C G_D F_c.
The original f_c is the capped Gaussian of width ell=.16, with endpoint
gap g=tanh(.25)/2 and original compact center set. Its cap is C-infinity
and flat at its lateral joins. For every fixed finite m there are b>0 and
C_m, uniform in those centers and both reflected banks, such that

    sum_(|alpha|<=m)|partial_X^alpha f_c(X)|<=C_m exp(-b|X|^2).

Indeed differentiating the Gaussian gives a finite polynomial in X-c;
|X-c|^2>=|X|^2/2-|c|^2 and bounded centers absorb it into a slightly
weaker Gaussian. Derivatives of the fixed cap are bounded on its finite
transition strip. No plane decay of the propagated q itself is asserted.

The ACTUAL w=A exp(-z/epsilon)c_R(z), epsilon=.04,R=.4, has the quintic
c_R=1-10t^3+15t^4-6t^5 on R/2<z<R, t=2z/R-1. Thus tau=-w' is C1
and W2,infinity on the positive half-line, zero above R. Tau'' has finite
jumps; no C-infinity radial profile or third weak tau derivative is used.
Tau(R)=tau'(R)=0, tau(z)=O((R-z)^2), and tau(0)=A/epsilon is NONZERO.
The original w(0)=A is also nonzero. No zero extension through z=0 is made.

For |alpha|<=3, horizontal integration by parts gives
partial_X^alpha q=C G_D[tau partial_X^alpha f_c]. The first normal
kernel derivative is bounded by the sum of direct/image C|p-p'|^-2
kernels, integrable in three dimensions. Split at distance1: the near
part uses a source supremum, the far part its L1 norm on the radial slab.
Consequently, uniformly on 0<=z<=R and ALL X,

    |partial_z partial_X^alpha q|<=M_3,
    |partial_X^alpha q|<=M_3 z,                         (RM1)

with M_3 uniform in centers. The second inequality uses the actual zero
Dirichlet trace. In particular q_ijk/z and q_zi are bounded; the former
moves THREE horizontal derivatives onto F before using the first normal
kernel derivative. No nonintegrable second kernel derivative is invoked.
Kernel splitting/translation gives uniformly continuous first-normal
potentials, including their positive-side boundary traces. Therefore
q_Xalpha/z=int_0^1 q_zXalpha(tz,X)dt extends continuously to z=0.

## RM2. Exact tail derivatives and Gaussian bounds

Set Ar=-kappa tau f(q_z+q/(2z)), Ai=-kappa tau f q_i,
Ti(z)=int_z^R Ai(r)dr. At the base n=1,

    B0=Czz/z=(1/2)int_z^R r Ar(r)dr
                         +(1/2)partial_i int_z^R u Ti(u)du,
    Bi=Czi/z^2=Ti(z),
    partial_z B0=-(z/2)[Ar(z)+partial_i Ti(z)],
    partial_z Bi=-Ai(z).                              (RM2)

For a horizontal derivative indexed j the exact formulas are

    partial_j B0=(1/2)int_z^R r partial_j Ar(r)dr
                      +(1/2)int_z^R u partial_j partial_i Ti(u)du,
    partial_j Bi=int_z^R partial_j Ai(r)dr,
    partial_j Ar=-kappa tau[f_j(q_z+q/(2z))
                                     +f(q_zj+q_j/(2z))],
    partial_j partial_i Ak=-kappa tau[
                  f_ij q_k+f_i q_kj+f_j q_ki+f q_kij]. (RM3)

RM1 and the explicit unsmeared f factors imply, for one Gaussian E(X),

    |Ar|+|partial_X Ar|<=C E,
    |Ai|+|partial_X Ai|+|partial_X^2 Ai|<=C z E,
    |B0|+sum_i|Bi|+|partial_X B0|+sum_i|partial_X Bi|<=C E,
    |partial_z B0|+sum_i|partial_z Bi|<=C z E.         (RM4)

All derivatives in RM2--3 are continuous on the CLOSED positive collar.
Finite-order bounds suffice: q needs horizontal order3 and first normal
order with horizontal order1; the uniform RM1 bound is a convenient common
stronger bound. Only f derivatives through2 occur outside q in RM3.

## RM3. Joins, bottom traces and original tensor

Near R put d=R-z. Tau=O(d^2), so Ar,Ai and the needed horizontal
derivatives are O(d^2 E). Hence B0,Bi and their horizontal derivatives
are O(d^3 E), while their radial derivatives are O(d^2 E). Thus their
ORIGINAL zero extensions above R are C1. At R/2 the continuous tau and
potentials make all RM2--3 derivatives continuous; the jump of tau''
does not enter them and produces no delta. Flat cap factors similarly
give C1 zero extensions across the lateral support edges.

At z=0 keep B0(0,X),Bi(0,X); they need not vanish. RM4 gives their
one-sided radial derivatives zero. The fixed reference tensor is exactly

    P_eff,zz=-2B0, P_eff,zi=-z Bi, P_eff,ij=0,
    partial_z P_eff,zz=O(z E),
    partial_z P_eff,zi=-Bi-z partial_z Bi=O(E).        (RM5)

The last derivative generally has nonzero bottom trace -Bi(0,X); deleting
it would be incorrect in a subsequent frame conversion. The coordinate
tensor and all first derivatives have a common Gaussian envelope. On the
closed half-collar they are uniformly continuous: local continuity plus
uniform Gaussian decay controls the unbounded plane. One may extend B0,Bi
evenly and P_eff,zi oddly across the bottom as an auxiliary C1 extension;
this is not a zero extension or a change of source/Dirichlet covariance.

## RM4. Continuous replica derivative and the strong coefficient secant

Use the accepted404-checkpoint's L-norm derivative of the ACTUAL q_n:
L(q)=sup[sum_|alpha|<=2 |partial_X^alpha q|/z+|q_z|]. The following also
checks continuity of its limiting jets, rather than inferring continuity
from a bare supremum bound. Let p=G_D F, sigma=Re(vhat'),
W^z=z sigma, W^i=vhat^i-z^2 partial_i sigma/2 for the normalized embedding.
Its smooth coefficients and required derivatives are bounded on the source
banks; all stated estimates are uniform in the original compact centers.

    dot F=-div(FW)+sigma F/2
       =-z sigma tau' f-tau W^i f_i-(5/2)sigma tau f,
    dot q=C[sigma p/2+W.partial p+G_D dot F].          (RM6)

Dot F and its horizontal derivatives through2 are continuous with a
Gaussian envelope: they use tau,tau', not tau''. Thus G_D dot F and its
first-normal/horizontal-order2 potentials have the same continuity and
Dirichlet quotient control as RM1. Differentiating RM6 twice horizontally
uses base q_XXX/z and q_zXX, already bounded and continuous by RM1.
Differentiating once radially uses q_zz=-C F-Delta_X q, q_zX and the
first normal derivative of G_D dot F. The PDE right-hand side is continuous,
including at R/2, R and the positive-side bottom. Consequently
dot q_Xalpha/z (|alpha|<=2) and dot q_z are continuous on the closed collar.
No normal derivative of dot F is needed for this conclusion.

To retain the actual geometry term, set E_n^{ij}=gamma_n^{ij}/z^2,
E_1=delta_ij, dot E^{ij}=z^2 S_ij, S_ij=partial_i partial_j sigma.
Original and normalized sigma differ by an affine function, so S is unchanged.
With Ar_n,Ai_n,Ti_n formed from q_n as in RM2, the exact finite coefficients are

    Bi_n=E_n^{ki}(z)Tk_n(z),
    B0_n=(1/2)int_z^R r Ar_n(r)dr
                     +(1/2)partial_j int_z^R u E_n^{ij}(u)Ti_n(u)du.

Dot Ar,dot Ai are obtained by replacing q by dot q; dot Ti=int dot Ai.
Their derivatives at1 therefore are exactly

    dot Bi=dot Ti+z^2 S_ki Tk,
    dot B0=(1/2)int_z^R r dot Ar(r)dr
                +(1/2)partial_j int_z^R u[dot Tj(u)+u^2 S_ij Ti(u)]du. (RM7)

All terms in RM7 are continuous and bounded by a common Gaussian E(X).
The derivative in the last line acts on S as well as T. It uses dot q_ij,
not a third horizontal derivative of dot q. Dot B0,dot Bi vanish at R;
the explicit cap factors give continuous zero extensions laterally, and
their actual bottom traces remain. No C1 claim about dot B is required.

The finite tail map above is a bounded linear map from L(q) to the Gaussian
coefficient supremum norm, with smooth n dependence in operator norm:
E_n and partial_X E_n have uniform n Taylor bounds on the banks. Thus

    |(B0_n-B0_1)/(n-1)-dot B0|
       +sum_i |(Bi_n-Bi_1)/(n-1)-dot Bi|<=epsilon_n E(X),
    epsilon_n->0, uniformly in original centers.                 (RM8)

This independently verifies the required consequence of the404 L-norm
theorem and identifies its continuous limit. It is differentiability AT1,
not a claim of global C1 dependence in n or convergence of spatial derivatives
of this secant. The fixed original tensor has the corresponding Gaussian
secant via P_eff,zz=-2B0 and P_eff,zi=-z Bi. Original center integration with
its finite-variation measure preserves every bound; no new independent
endpoint centers, extra P, normal-contact subtraction or C0 variation occurs.

## RM5. Targeted assembly receipt and precise acceptance scope

Read the complete parent assembly, with targeted audit of sections TM3--4:
`holographic_bulk_transport_mean_row_argument_20261028.md`, SHA256
`88a2cf5b05e380ca7bf03b5cb8f32a6b2f13222ce8d2560d11d76a5907a93ad0`.
Its mean functional and error bound follow once the weighted optical raw
density hypotheses and chart/frame hypotheses are supplied. The row sign
is minus the scalar-closed density, and its fixed gapped W is bounded by
C exp(-|tau|); a uniform weighted-density error therefore gives precisely
epsilon_n N_EP(H). No classical derivative of the rough metric is required.

The scope is correctly a functional of the SAME transported reference H.
A varying prepared b-cap would add its own derivative and domain problem;
TM3--4 does not claim to solve that. For a centered free reference metric,
this LINEAR metric row has a_n=0 at every n under the transported reference
realization. A noncentered direction retains its trace derivative and the
separate centering remainder displayed in TM5. Fixed C0 is not recentered.
The normalized-time and fixed-physical-time window formulas are two
representations of one row; their derivatives must not be added together.

ACCEPT the candidate's ORIGINAL-COORDINATE base moment C1 assertion and
continuous Gaussian-weighted strong coefficient secant, by RM1--8 above.
This supplies the input to a fixed optical conversion, not its proof.
DR1's frame orientation, first frame/Jacobian derivatives, the singular
inverse chart, cusp at optical infinity and resulting K_raw C1/secant
extension remain the complementary reviewer's scope. TM3--4 is accepted
conditionally on that completion and the already reviewed transported chart.
No independent full moving-row/physical-cut theorem is asserted here.

Exact in-memory checks completed20:04:32: tau,tau' vanish at R and match
the inner exponential at R/2; the actual leading coefficient is
tau(z)=240 A exp(-R/epsilon)(R-z)^2/R^3+O((R-z)^3).
These independently verify the join/vanishing inputs used above. No script
or report was written. The normal-potential and tail bounds are analytic
proofs, not conclusions inferred from numerical sampling.
Base core saved20:01:32; continuous-secant core saved20:03:24, both before
the20:05 partial checkpoint. The original candidate hash remains the exact
read target; this review does not edit or relabel that frozen candidate.

Final physics/monitor stop20:06:28UTC, before20:10. Candidate and assembly
hashes rechecked unchanged. Direct guards19:59:08,20:00:33,20:02:01,
20:03:24,20:04:27,20:05:35 all stayed below90seconds apart; no120s lapse.
Last direct allowance62%; watcher25992 inspected through20:06:04 at62%,
then stopped, exit130. No agents or calculation sessions remain. Only this
new review file was written; no frozen file was edited.
