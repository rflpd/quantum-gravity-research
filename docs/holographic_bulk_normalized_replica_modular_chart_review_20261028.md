# Normalized replica modular chart, flow and cut transport

2026-10-28. Independent sidecar; only this new file owned; no agents.
Started19:41:40UTC; parent partial checkpoint19:48, physics stop19:54.
FINAL scoped review: exact target isometry and induced bulk chart established below.
No physical gravitational cut or full tensor-kernel identification follows.

## NC1. The normalization is exactly dilation plus Euclidean rotation

Let P_a(rho,u,theta) be the ORIGINAL bulk modular chart
z=a/D, x=a rho sinh(u)/D, y=a sqrt(rho^2-1)sin(theta)/D,
D=rho cosh(u)+sqrt(rho^2-1)cos(theta). Let R_delta^a be its Euclidean
isometry theta->theta+delta and D_c the Poincare dilation p->c p.
For b=a/n and delta_n=pi(1-1/n), the normalized boundary function obeys

    h_n(zeta)=b tanh[(w/n+i delta_n)/2],
    I_n=D_(1/n) o R_(delta_n)^a
       =R_(delta_n)^b o D_(1/n).                      (NC1)

Indeed R_delta^a has boundary action
a[zeta cos(delta/2)+i a sin(delta/2)]/[a cos(delta/2)+i zeta sin(delta/2)].
This is exactly the COMMON Mobius normalization relating the old
f_n=a tanh(w/(2n)) to h_n. Its bulk isometry is therefore NC1, with
no additional endpoint-dependent operation. Writing c=cos(delta/2),
s=sin(delta/2), r^2=z^2+x^2+y^2 and D_delta=a^2 c^2-2a c s y+s^2 r^2,

    R_delta^a(z)=a^2 z/D_delta,
    R_delta^a(x)=a^2 x/D_delta,
    R_delta^a(y)=[a^2 cos(delta)y+(a/2)sin(delta)(a^2-r^2)]/D_delta.

This agrees with the chart shift, including its sign. It fixes the RT
semicircle pointwise. The subsequent dilation sends its radius a to b.

## NC2. Exact induced BULK coordinates on actual geodesic labels

Write Psi_n(p)=(U,X,Y), p=(z,x,y) the ORIGINAL FG source labels. The
target chart q_b=P_b^-1 has the exact formulas

    C_b=b^2+U^2+X^2+Y^2, L_b=sqrt(C_b^2-4b^2 X^2),
    hat rho_n=L_b/(2bU),
    hat u_n=(1/2)log[(C_b+2bX)/(C_b-2bX)],
    hat theta_n=Arg[b^2-X^2-Y^2-U^2+2i bY],
    alpha_n=hat theta_n-delta_n.                       (NC2)

Use a continuous lift of Arg carrying the ORIGINAL banks and seam.
alpha_n is the angle RELATIVE TO THE TRANSPORTED CUT; neither hat theta_n
nor alpha_n is the old theta(p) at finite n. The path metric point remains
p0=(s,X_j) before applying Psi_n and NC2; it is not placed at a scalar's
angle or at the source-center angle.

Let B_n=I_n^-1 o Psi_n be the unnormalized Roberts embedding, and let
Gamma_n(p)=(rho_rep,u_rep,theta_rep) be its coordinates in the original
RS5 smooth replica chart. Then EXACTLY

    hat rho_n=n rho_rep, hat u_n=u_rep/n,
    hat theta_n=theta_rep/n+delta_n,
    Gamma_n=(hat rho_n/n,n hat u_n,n alpha_n).          (NC3)

At the conformal boundary u_rep+i theta_rep=w, so the proposed boundary
identity follows. In the BULK Gamma_n differs from the original n=1 chart
q_a(p): it includes the change from actual FG geodesic labels to the RS5
coordinates. It is incorrect to substitute old theta(p)/n for alpha_n.

At n=1 let xi=V-V_res be the previous GT geodesic displacement. The FG
label adjustment has velocity -xi, so

    dot Gamma_n|1=-dq_a(xi),
    dot alpha|1=-theta(p)-xi.partial theta(p),
    dot hat theta|1=pi-theta(p)-xi.partial theta(p).    (NC4)

The derivative is taken at fixed original source labels. It retains the
metric-path and scalar-slot distinctions and the original branch lift.

## NC3. Killing transport, cut origin and tensor time identification

The Euclidean unit-angle vector for interval radius b is

    K_E,b=(XY/b)partial_X+(b^2+Y^2-X^2-U^2)/(2b)partial_Y
                                      +(UY/b)partial_U.

Exactly I_n,* K_E,a=K_E,b. The original replica coordinate vector satisfies
Psi_n,* (partial_theta_rep)=(1/n)K_E,b after the FG coordinate change;
the unit dimensionless modular vector n partial_theta_rep maps to K_E,b.
Thus the period2pi n and coordinate frequencies must be rescaled together.
Use either theta_rep with period2pi n, or alpha=theta_rep/n with period2pi.
If nu denotes unit-angle frequency, its theta_rep frequency is nu/n.

The physical transported cut is hat theta=delta_n (with its opposite bank
at delta_n+2pi), not hat theta=0. At fixed source labels relative angles
are alpha_n in NC2. For a midpoint/window all constituent angles are
shifted relative to THIS cut; a mere shift of a window while retaining
old metric positions is incomplete. Branch lifts and crossing contacts
are retained rather than independently wrapping endpoints.

Euclidean R_delta is NOT a real Lorentzian modular translation. Wick
rotation about the transported cut is hat theta=delta_n+i tau, with
theta_rep=i t_rep and t_rep=n tau. In the cut-adapted real chart,

    K_L,b=(b^2-T^2-X^2-U^2)/(2b)partial_T
                                  -(TX/b)partial_X-(TU/b)partial_U.

For the convention Y=iT, K_L=i K_E under continuation. A real Euclidean
delta becomes an imaginary shift relative to the OLD Lorentzian contour;
it cannot be applied as real-time flow to a rough real metric. Choosing
the new cut first gives real tau and the displayed real Killing vector.

A convenient common-radius description is D_n o Psi_n, then q_a, followed
by angle subtraction delta_n. Since q_a(D_n P)=q_(a/n)(P), this is EXACTLY
NC2's relative chart. D_n o Psi_n grows like n p at infinity rather than
being a bounded-displacement map; a uniform Gaussian still survives for
n in a compact neighborhood of1. No need to use a singular unnormalized
Poincare chart just to subtract the angle: do that in optical coordinates.

For the complete coordinate map Q_n:p->q=(rho,u,alpha), a covariant metric
is transported with BOTH Jacobians. Equivalently a coordinate tensor
density C_n^{ab}(p) pushes to

    S_n^{AB}(q)=[J_Q^-1 C_n^{ab}(partial_a Q_n^A)
                           (partial_b Q_n^B)]_(p=Q_n^-1(q)). (NC5)

Divide by the reference optical measure density if S is defined relative
to that measure. Time-index Wick factors are those of the cut-adapted
continuation (one factor i for each covariant d alpha=i d tau), not old
Poincare-time components reused unchanged. Differentiate the density and
these chart factors together; differentiating a rough metric itself is
not justified by N_EP. Metric order within the original word is preserved.

## NC4. Infinity point: a source-supported extension, not a global FG claim

An open optical neighborhood of p_infinity=(v,u,theta)=(0,0,pi) includes
Poincare points with arbitrarily large z. The original finite-FG theorem
only controlled z<=2R, so it does NOT directly control the actual Roberts
map on such a full neighborhood. A fixed cutoff at z=2R is also inadequate
for a C1 claim about the normal ratio: its cutoff derivative can survive
under the singular inverse optical chart. Here is a better extension.

Use the SAME analytic germ of h_n at complex infinity on both banks.
For r=|zeta| large, the full Roberts formulas, not just the boundary map,
give uniformly in the cone 0<=z<=2r, with epsilon=n-1,

    U=z(1+A_n), Z=zeta+B_n,
    A_n=O(epsilon r^-2), partial_p A_n=O(epsilon r^-3),
    B_n=O(epsilon r^-1), D_p B_n=O(epsilon r^-2),
    D_p^2(Psi_n-Id)=O(epsilon r^-3).                  (NC6)

Indeed h_n-zeta=O(epsilon/r), h_n'-1=O(epsilon/r^2),
k_n=h_n''/h_n'=O(epsilon/r^3), and H_n=1+z^2|k_n|^2/4.
Differentiating these rational formulas proves NC6; all first/second
n derivatives satisfy the corresponding estimates without epsilon.

Choose a smooth cutoff chi(z/r), equal1 for z/r<=1 and0 for z/r>=2,
and use Id+chi(Psi_n-Id) in this exterior region. The cutoff derivatives
cost r^-1, so NC6 remains valid. It equals the ACTUAL map on the whole
source collar z<=R for all sufficiently large r. On the remaining finite
part use the enlarged-bank extension and patch with identity away from
the source. The far exterior uses the common analytic germ, with NO
fixed-y bank cutoff at infinity. Choose n sufficiently close to1.
This gives a smooth boundary-preserving auxiliary diffeomorphism, identical
to the actual map wherever the original row density is supported.
It is not claimed to be a physical FG embedding off that support.

Let I be true H3 inversion, I(z,zeta)=(z/(z^2+|zeta|^2),
conjugate(zeta)/(z^2+|zeta|^2)), and let q=I(p). In the cone |p|~r;
outside the cone the extension is identity. NC6 and the inversion chain
rule yield for j=0,1,2,

    D_q^j[I o Psi_ext,n o I^-1(q)-q]
                          =O(epsilon |q|^(3-j)).     (NC7)

The same holds for first n derivatives without epsilon. The normal
ratio is also controlled directly, writing eta=I(p)^z:

    eta'/eta=(U/z) (z^2+|zeta|^2)/(U^2+|Z|^2)
            =1+O(epsilon |q|^2),
    D_q(eta'/eta)=O(epsilon |q|).                     (NC8)

Thus the extension is C2 through q=0, including first-n C2 bounds, and
its normal ratio is C1, positive and bounded. The old and target optical
charts are smooth boundary coordinates in this inversion patch. Composing
with q_b and subtracting delta therefore gives a C2 optical extension
of the ACTUAL source-supported Q_n, with first-n C2 bounds and

    vhat=v l_n, l_n>0 bounded with first derivatives,
    l_n(p_infinity)=1/n,
    Q_n(p_infinity)=(vhat,hat u,alpha)=(0,0,pi/n).     (NC9)

On the remaining compact optical source region these bounds follow from
the frozen smooth inverse theorem; a smaller n interval gives one common
inverse neighborhood. Standard optical orthonormal frames have lapse
csch(v), so their relative factors use csch(vhat)/csch(v), which extends
as1/l_n. Together with the C2 map this bounds the first spatial/n frame
and measure Jacobian factors. This proves the geometric bounds USING the
source-supported extension; it does not validate the raw tensor density's
regularity at infinity merely by asserting that a Gaussian is flat.

## NC5. Targeted parent receipt and what remains conditional

Read the parent at SHA256
`5bcd23a3d4647537826d63cbb89d9d8a0279e5fa809d6c2a0c73c6c81a198e0f`,
`docs/holographic_bulk_modular_density_transport_argument_20261028.md`.
DT2 ACCEPTED exactly, including radius a/n, delta, relative-cut angle,
physical replica-coordinate scaling and NC4's derivative. DT1's Frechet
window is the other reviewer's scope; it was not independently re-audited.

DT4 geometry has the source-supported C2 extension construction NC6--9.
It is legitimate for pushing this supported density, since it changes no
source point. A claim about the unextended actual Roberts map on a whole
optical neighborhood would still be too strong. The raw K=v D_raw base-C1
regularity, uniform continuity of its derivative, and all conversion/seam
terms must still be checked in the common chart. Those hypotheses were
NOT proved here, so the final global weighted-density theorem DT5 remains
conditional. No rough metric derivative, physical cut or full entropy is
inferred from the chart construction.

## Provenance and closeout

Frozen inputs read: complete normalized-embedding review
`5a700c228e5f6239c50dd2483b674d17c5e242e7657e21bbba048e9481307ff1`;
original modular-source chart/transfer convention
`98ef6b781ecbd23f3e4d223f827fb8cba05a25adc98837a2cb9cef7791f8cac0`;
ordered-row G5--G8 chart/slot convention
`1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a`;
smooth-replica map ST3--5
`f8b22a54ef8b38a576d56aaf03db5245837a609def2e6bfae51e0b7a47740f67`.
The RS5--8 global-domain convention is inherited from the previously read
right-sewing review
`9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933`.
Checkpoint tops395/404 were read as context, not re-audited. The current
parent was read completely, with targeted disposition only as NC5 states.
No new external source, algebra test, or nested agent was used.

NC1--2 partial saved19:47:06 before the19:48 checkpoint. NC3--5 saved
by19:52:56. Physics stopped at final closeout before19:54; watcher2520
stopped with exit130. Latest direct guard19:52:56,65% remaining.
Direct checks:19:41:41,19:42:33,19:43:37,19:47:06,19:49:23,
19:51:14,19:52:56. The209s and136s gaps exceeded120s; the inspected45s
watcher did not cure those lapses. All other listed intervals complied.
Only this owned file was changed. FINAL/stable; no edits after hash notice.
