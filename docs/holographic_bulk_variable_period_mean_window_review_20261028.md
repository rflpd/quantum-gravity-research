# Variable-period scalar-closed mean-row window

2026-10-28. Independent bounded sidecar; only this file owned; no agents.
Started19:40:20UTC, allowance67%; own45s watcher47952 confirmed live.
Partial checkpoint19:47; physics stop19:52. Frozen404-file checkpoint read.

## VW1. Derivation from the finite-regulator logarithm

Assume the SAME admitted faithful finite free-product realization as EM1--3.
At each n let B_n=2pi n, rho_n=exp(-B_n H_n)/Z_n and K_n=-log rho_n.
H_n generates physical angular evolution; K_n generates dimensionless
modular evolution. Write [H_n,b_nu]=nu b_nu. For a single insertion b at
physical relative-cut angle 0<theta<B_n the DENSITY insertion is

    A_theta=Z_n^-1 exp[-(B_n-theta)H_n] b exp[-theta H_n],
    (A_theta)_ij=p_i exp(theta nu)b_ij, nu=E_i-E_j.

The logarithmic divided difference is (log p_i-log p_j)/(p_i-p_j).
Since p_j=p_i exp(B_n nu), direct multiplication gives

    Dlog_rho(A_theta)_ij
       =B_n nu exp(theta nu)/expm1(B_n nu) b_ij=-F_n,theta(nu)b_ij,
    F_n,theta(nu)=-B_n nu exp(theta nu)/expm1(B_n nu), F_n,theta(0)=-1.

For the action convention I+lambda Q, delta rho_row=-A_row+rho a_row,
a_row=Tr A_row. Therefore delta K_row=Dlog_rho(A_row)-a_row I.
The Frechet sign is MINUS F. Closing the original two scalar slots gives
b=-P_c:h/2, so the modular mean has PLUS P_c:Fh/2 minus a_row I, exactly
EM3. A constant identity insertion cancels against centering since F(0)=-1.
Fixed C0 has zero direct-row derivative; its other state-transport terms
are not deleted. Two geodesic rows/sqrt(2) and symmetric metric factors stay.

The free-product mean is the state-weighted operator expectation over the
scalar factor, equivalently Dlog on the partial trace of the DENSITY tangent.
Ordinary unweighted partial trace does not commute with joint Dlog.
Closing the stationary scalar pair leaves zero total scalar frequency in
each ORIGINAL word W. Thus exp[(theta0-m)nu]F_n,m(nu)=F_n,theta0(nu).
The retained metric angle is its geodesic-path angle theta0, not theta_j.
No metric slot crosses another metric slot. Keep D_W and G11--12 contacts.

## VW2. Exact Fourier kernel, frequency conventions and density measure

With physical real-time flow exp(it H_n)b exp(-it H_n), the exact kernel is

    W_n,theta(t)=1/[4n sinh^2((t+i theta)/(2n))],
    int_R W_n,theta(t) exp(i nu t)dt=F_n,theta(nu).

Indeed t=n tau reduces the integral to the n=1 identity at frequency n nu
and angle theta/n. Independently int W dt=-1 follows from the primitive
-(1/2)coth((t+i theta)/(2n)). The kernel is 1/(4n), NOT 1/(4n^2).
The positive real Frechet kernel for rho^-1/2 A rho^-1/2 is
1/[4n cosh^2(t/(2n))], whose multiplier is B_n nu/[2sinh(B_n nu/2)].
This is the variable-period version of G13 and fixes the Fourier sign.

If omega=B_n nu is frequency for K_n and s=t/B_n is modular time, then

    F=-omega exp[(theta/B_n)omega]/expm1(omega),
    W(t)dt=(pi/2)csch^2(pi[s+i theta/B_n])ds.

There is no explicit n dependence at fixed omega and theta/B_n. Confusing
omega with physical nu loses a factor B_n. If H_n varies noncommutatively,
spectral vectors/flow vary too; differentiating only the displayed scalar
F at fixed nu is not the derivative of that general operator family.

No 1/B_n angular averaging comes from Dlog. The original source is a fixed
geodesic-label density. When expressed as int dtheta j_n(theta), it retains
that unnormalized density measure. Under theta=n vartheta the new density
is n j_n(n vartheta), plus its independently required spatial/tensor factors.
A source defined with dtheta/B_n would be a different convention and must
declare that factor in its input; it cannot be inserted to repair a window.

## VW3. Derivative, gap and the norm the window actually requires

At fixed physical t and theta, put zeta_t=t+i theta. Then

    dot W_theta=W_theta[-1+zeta_t coth(zeta_t/2)].

For moving theta_n add dot theta partial_theta W, where
partial_theta W=-i coth(zeta_t/2)W. Take theta in [gamma,2pi-gamma] and
|n-1|<=delta<gamma/(4pi), shrinking further if needed. Both seam distances
stay positive. For k=0,1,2 the n derivatives obey

    |partial_n^k W_n,theta(t)|<=C_k(1+|t|)^k exp(-c|t|),
    c=1/(1+delta); at n=1, |dot W|<=C(1+|t|)exp(-|t|).

This follows directly from |sinh((t+i theta)/(2n))|^2
=sinh^2(t/(2n))+sin^2(theta/(2n)). Angle derivatives have analogous bounds.
The uniform second-n bound controls the first-window secant remainder.

The old N_EP alone does NOT bound dot W or finite n>1 windows. A counterexample
is H(t,Y)=1_(t>1) exp(t)/(1+t)^2 chi(Y), with chi compact inside B away from
v=0. Its old N_EP is finite, whereas the dot-window tail diverges logarithmically
at any fixed gapped theta; the n>1 window tail diverges exponentially.
This is a norm counterexample, not a counterexample to the actual cap.

The ACTUAL cap's stronger H^sigma representation supplies the needed margin.
Define N_c,m=int dt (1+|t|)^m exp(-c|t|)int_B v^-1|H|dmu_opt.
For H_weak<=C z_L^(1/2)|w|, r=6/(3-2sigma), p=r/(r-1)=6/(3+2sigma),
the same EM6 coordinate change gives the dual weight estimate

    K_c,m^p J <= C v^(-p/2)(1+|t|)^(mp)
                         exp([(5/2-c)p-3]|t|).

Hence N_c,m(H_weak)<=C||Ext(w)||_H^sigma for EVERY finite m and
c>1-sigma. The v integral is finite since p<2. Good pieces
O(z_L^2(1+|log z_L|)^M) also belong to these norms. Choose delta so that
1/(1+delta)>1-sigma. Thus the differentiated window and uniform nearby
windows pair with the actual cap without new field regularity, though
their bound is stronger than an estimate purely in old N_EP.
At fixed reference source/frame/angle and fixed cap this proves window
differentiation by domination, with O(|n-1|) first-secant error using m=2.
It does not yet control the other moving geometric/source identifications.

## VW4. Normalized time and the actual moving cut

Exactly, n W_n,theta(n tau)=W_1,theta/n(tau). If theta_n=n vartheta_n,

    int dt W_n,theta_n(t) H_n(t,Y)
      =int d tau W_1,vartheta_n(tau) H_n(n tau,Y).

At fixed physical theta, the normalized kernel derivative is
-theta partial_theta W; at fixed vartheta it is zero. For a genuinely
moving angle it is dot vartheta partial_vartheta W. These statements
include the dt Jacobian. They do not remove the metric's time transport:
for arbitrary fixed H, H(n tau) cannot be differentiated classically from
N_EP membership. A finite change of variables or an adjoint-density limit
can avoid differentiating H, but its density domain must be proved.

For time dilation alone that adjoint step is explicit. The formal derivative
of the normalized-time integral with fixed physical H contains tau H_tau;
move it onto the smooth window to get

    -theta partial_theta W-partial_tau(tau W)
      =-W-tau partial_tau W-theta partial_theta W=dot W.

The rigorous statement uses VW3's dominated density secants, not a derivative
of rough H or an assumed pointwise boundary term. If instead H_n(t)=H_1(t/n)
under the transported identification, H_n(n tau)=H_1(tau) exactly. Then
only dot vartheta partial_vartheta W remains from the window, with exp(-|tau|)
decay and no polynomial-time factor, provided the angle velocity is controlled.

RS5 identifies physical theta,t with unit-period target theta/n,t/n.
For a metric family transported by that exact isometry, normalized time
removes the time rescaling from the target field; spatial/tensor transport
still remains. For a different declared fixed direction this is not automatic.

The normalized target chart has its OWN angular cut. The parent's geometry
caveat is retained explicitly: if its angle is hat theta_n, interval scale
is a/n and seam displacement delta_n=pi(1-1/n), then the unit-period
relative-cut angle is vartheta_n=hat theta_n-delta_n, and the physical
angle entering VW1--3 is theta_n=n vartheta_n. At1,
dot vartheta=dot hat theta-pi=dot theta-theta.
Neither the old theta nor hat theta may silently be held fixed for an
actual original-label geodesic metric point. This coordinate identification
is supplied by the separate geometry review, not proved by the window.
The normalized-time derivative retains its moving-angle term even when
the explicit period scale disappears. Seam/word transitions and their
contacts are retained rather than independently wrapped or normalized away.

## VW5. Additional exact checks and limits of the conclusion

The Fourier identity also follows without scaling the inherited identity:
let C_n(t)=1/[4n cosh^2(t/(2n))]. Then
W_n,theta(t)=-C_n(t+i(theta-B_n/2)); the shift stays inside the pole-free
strip for0<theta<B_n. The Fourier shift multiplies by exp[(theta-B_n/2)nu],
giving VW1 from the positive Frechet multiplier in VW2.
As a normalization control, int_0^B F_n,theta(nu)dtheta=-B for EVERY nu.
Thus a constant angular action insertion gives delta K=B(b-<b>I), exactly
the variation of -log[exp(-B(H+lambda b))/Z_lambda]. An extra1/B would fail.
For fixed physical nu,theta, dot F=F[1-beta nu/(1-exp(-beta nu))], beta=2pi,
with dot F(0)=0 by continuity. Inherited EM2's nu is frequency of H;
calling it modular frequency does not make it frequency of K=B H+log Z.

At each n the exact row contains -a_n I. Differentiating retains -dot a_n I,
including its actual reference-state dependence; centering is not frozen
merely because C0 is fixed. Any moving H_n flow/projectors, source measure,
tensor map, metric slot, scalar coefficient and angle contribute separately
unless an exact transported-family identification has already combined them.
This review proves the period/window piece and its fixed-reference cap-dual
bound. It does not replace that full combined derivative by a fixed-angle
formula or establish an interacting physical gravitational cut.

In-memory checks at35-decimal precision:27 Fourier integrals at n=.93,1,1.07,
theta=.7,2.4,5.3 and nu=-.8,0,1.1 agree within2.11e-35;18 finite-matrix
divided-difference checks agree within2.26e-36. The differentiated kernel
identity agrees within4.21e-37. These are normalization/adverse-sign controls,
not continuum proofs; those are VW1--4. No test script or report was written.
Core saved19:45:25 before19:47 checkpoint. A direct-guard gap19:43:17.997--
19:45:32.320 lasted134.323seconds and violated the120second requirement.
The live watcher did not cure it; the lapse was reported immediately.

Read scope/provenance: current404-hash checkpoint and metric-mixed results;
EM1--3 and inherited EM4 cap estimates at parent hash
`65c1a25ec6ec2894ffa46ff107c1ff187f2f0f488ff932ad371292fb5a1e411d`;
G13/order-preserving qualifications at
`1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a`;
RS5--8 at `9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933`;
and the frozen endpoint-placement review's weighted-mean qualification.
The parent's newly reported moving-cut geometry is explicitly conditional
input in VW4; no new geometry-sidecar draft was read or certified here.

Final: the candidate physical-frequency multiplier/kernel and derivative
are accepted with the conventions above. Old N_EP alone is insufficient;
the actual H^sigma cap supplies a sufficient stronger time-weight domain.
Normalized time preserves a moving relative-cut angle and tensor/source
transport. No full moving-row or physical-cut completion is claimed.
Physics and own watcher47952 stopped19:49:18UTC, exit130, before19:52.
Final direct allowance66%. Other direct guards19:40:20,19:41:53,19:43:17,
19:45:32,19:46:50,19:48:17; only the documented134.323s interval exceeded120s.
All calculation sessions exited; no agents and no other files changed.

## Targeted parent density receipt, resumed19:50:45UTC

Read complete `holographic_bulk_modular_density_transport_argument_20261028.md`
at verified SHA256
`5bcd23a3d4647537826d63cbb89d9d8a0279e5fa809d6c2a0c73c6c81a198e0f`.
Accept DT1 and DT5's window statements. Since C=-P/2, DT1's -C:Wh gives
the correct +P:Wh/2. It retains a_n, physical H_n frequency, physical
relative-cut theta and the density measure without an extra period average.

Accept DT3's change-of-variables identity and DT4's theorem CONDITIONAL on
their uniform finite-n geometry/regularity hypotheses. Here the coframe
must be dual to the SAME physical-frame H_hat entering N_EP. The definition
by pairing then includes every frame factor and both tensor indices.
For dmu3=m(v)dalpha dvdu, m=cosh(v), the measure Jacobian is exactly

    J_mu(X)=m(Q_n^v(X)) det(DQ_n(X))/m(v),
    div_mu V=partial_alpha V^alpha+partial_v V^v
                            +tanh(v)V^v+partial_u V^u.

After absorbing Q_1 and the baseline frame, Q_1=Id and B_1=I. The derivative
of J_mu^-1 B G B^T composed with Q_n^-1 is
dot G-div_mu(VG)+Omega G+G Omega^T, exactly DT3; if a nonidentity baseline
frame is kept, its corresponding relative Omega must be used instead.
The minus divergence is the PUSHFORWARD sign. Angular integration by parts
turns -partial_alpha(V^alpha D) into +V^alpha D partial_alpha W inside
the pairing, reproducing the directly differentiated moving-angle window.
The external minus in delta K remains on both expressions.

In particular Q_n^v=v l_n implies TARGET v/source v=l_n, so
v T_n(K_raw/v)=[(l_n/J_mu)B_n K_raw B_n^T] composed with Q_n^-1.
Writing ell=dot l=V^v/v, its derivative is

    dot K_raw-V.partial K_0+(ell-div_mu V)K_0
                                      +Omega K_0+K_0 Omega^T.

Thus neither 1/l_n nor omission of l_n is correct. As an exact control,
take Q^v=l v, B=1 and K_raw=1: weighted output at target v is
cosh(v/l)/cosh(v), with derivative -dot l v tanh(v). The formula above
agrees, including the measure term. Boundary preservation makes ell regular
at v=0; a nonzero weighted source trace there is permitted.

Uniform differentiability of Q_n/inverse/J_mu/B_n, a common support collar,
the stated C1 uniformly continuous base K_0 and continuous dot K_raw give
the uniform composition remainder in DT5. The exterior zero extensions
must obey those same regularity assumptions; a jump cannot be hidden there.
Its error <=epsilon_n/v, with fixed angular gap, pairs with the actual cap
with error <=C epsilon_n N_EP. No derivative of the rough metric is used.

This accepts the CONDITIONAL density theorem, not the actual DT2 geometry,
compactified-infinity/cusp estimates, frame bounds, or base-density C1 proof.
The parent explicitly leaves those obligations open. The separate window
and coefficient results are not a completed moving-source theorem.

Receipt close19:53:13UTC, before the assigned19:55 stop. Fresh direct guards
19:50:45,19:51:45,19:53:04 complied with120s cadence on this resumed review;
last allowance64%. Own restarted watcher77023 was confirmed, inspected
through19:53:04 and stopped19:53:13, exit130. Only this review was appended.
