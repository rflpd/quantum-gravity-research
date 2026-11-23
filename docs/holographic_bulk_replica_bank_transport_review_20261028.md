# Replica transport of the actual metric banks

2026-10-28. Independent sidecar; only this new file owned; no agents.
Started20:33:11UTC at57%; own45s watcher8360 confirmed live. Partial20:40,
physics stop20:45. Current429 checkpoint/results and prepared-domain D1--11
read, together with actual bank assignment CB1/CD1 and original half-cap Ward.

## BT1. These are the actual metric banks, not source-center labels

The continued-cap argument CB1 and its domain review CD1 specify

    E_epsilon={epsilon y>0}, epsilon=+1 or -1,
    J_epsilon=1_Eepsilon K_E, K_E=sqrt(2)S(L,L)-P=-T,
    Sigma={y=0}, n_E=z partial_y, n_out,epsilon=-epsilon n_E.

Both banks occur even for ONE ket source b: they split its METRIC vertex.
The complete initial slice contains theta=0 on x^2+z^2<a^2 and theta=pi
on the complement. RT is the intervening circle, not another bank wall.
The cap-filter gap is in the preparation source, not in propagated K_E.

Let I_n=D_(1/n) R_delta^a, delta=pi(1-1/n), send the common-cut chart
to the normalized target. Its generator is V=-Dilation+pi K_mod,E.
On Sigma,

    V^y=pi(a^2-x^2-z^2)/(2a),
    v_out,epsilon=g(V,n_out,epsilon)
               =-epsilon pi(a^2-x^2-z^2)/(2az).          (BT1)

It is nonzero on open patches inside and outside RT, with opposite signs;
it vanishes on RT itself. Pure dilation is tangent to Sigma, but the actual
I_n includes the Euclidean rotation and does NOT preserve the old banks.

## BT2. Actual nonzero source restriction at the moving interface

In the open initial strip P=0 by its explicit outer cap/Gaussian factors.
For the original positive source tau f, the image-kernel formula gives

    L_c(z,x,0)=z^(3/2) l_c(x,0)+O(z^(7/2)),
    l_c(x,0)=C/(2pi) int dr r tau(r) int dX' f_c(X')
                            [(x-x')^2+y'^2+r^2]^(-3/2)>0.

The minimal m^2=-3/4 stress therefore has

    (K_E,c)_yy|Sigma=-(3sqrt(2)/4) z l_c(x,0)^2+O(z^3). (BT2)

Thus the TENSOR RESTRICTION to Sigma is nonzero on a compact patch with
0<z<<a and x near0, where BT1 is also nonzero. This is not a claim that
the algebraic tensor trace is nonzero at the same leading order. The
original positive center measure and its reflected bra do not cancel the
displayed square; arbitrary signed/modular combinations would need a separate
check. The Lorentzian normal charge has the opposite Wick sign, agreeing
with prepared-domain D19's positive leading charge. Fixed C0 does not
subtract this complete scalar-closed source. The argument uses the actual
propagated leg, not an arbitrary nonzero test tensor.

## BT3. Exact interface derivative, sign and local Sobolev obstruction

In FIXED normalized-target coordinates define
Jhat_n=1_(I_n E) Khat_n. Assume the established local continuous source
secant; it has no delta on Sigma. Let delta_Sigma be normalized by dV so
int dV delta_Sigma f=int_Sigma dSigma f; here delta_Sigma=z delta(y).
Then distributionally

    dot 1_(I_n E)=v_out delta_Sigma=-V.partial 1_E,
    dot Jhat=1_E dot Khat+v_out (K_0|Sigma)delta_Sigma. (BT3)

For E_+ a translation y->y+epsilon b gives Theta(y-epsilon b), whose
derivative is -b delta(y); this independently fixes the outward-normal sign.
Equation BT3 is for a covariant tensor. Its interface coefficient is the
whole tensor restriction, not merely n^a K_ab. A coordinate tensor density
has its density coefficient on that delta; it must not be treated as a scalar
with its Jacobian dropped. Intrinsic volume is preserved by the isometry.

In a compact smooth interface chart flatten to normal coordinate r and
take a nonzero smooth tangential factor b. The step displacement has

    ||b[Theta(r-epsilon)-Theta(r)]||_H^s
                       asymp |epsilon|^(1/2-s), 0<=s<1/2,
    ||difference/epsilon||_H^s asymp |epsilon|^(-1/2-s). (BT4)

For 0<s<1/2 the squared normal Fourier integral rescales as
|epsilon|^(1-2s) int |eta|^(2s-2)|1-exp(-i eta)|^2 d eta;
that integral is finite and strictly positive. The L2 case is the layer
width directly. For s>=1/2 even the nonzero jump itself is not locally H^s.
A compact patch where v_out K_0 is nonzero gives the same lower bound;
smooth geometry and bounded positive weights do not change the threshold.
Thus the ACTUAL individual moving banks have no strong tangent in D10's
positive H^s, or even L2, in fixed normalized coordinates. The source's
vanishing near z=0 does not help: choose the patch at a fixed positive z.

The step quotient instead converges locally to its delta in H^r for
r<-1/2, and not at r=-1/2 for nonzero smooth surface amplitude. This follows
by Fourier domination of (exp(-i epsilon xi)-1)/(epsilon xi), bounded by1.
This gives a distributional alternative, not the old positive-H^s cap domain.

## BT4. Exact common-cut pullback, including both tensor indices

For covariant tensors the finite identity is

    I_n^* Jhat_n=1_E I_n^* Khat_n=:J_com,n,
    dot J_com=1_E[dot Khat+Lie_V K_0],
    (Lie_V K)_ab=V^c partial_c K_ab
                       +(partial_a V^c)K_cb+(partial_b V^c)K_ac. (BT5)

Thus the indicator is fixed in the common-cut chart, and its strong
derivative can exist there. Conversely dot Jhat=dot J_com-Lie_V J_0
as distributions. The Lie derivative of the step in this last expression
reproduces exactly BT3, not an omitted new contact. All statements use the
actual common-cut/normalized-target I_n, including dilation AND rotation.

For clarity the paired CONTRAVARIANT density is mathfrak J^{ab}=sqrt(g)J^{ab}.
Its pullback generator in coordinate components is

    Lie_V mathfrak J^{ab}=partial_c(V^c mathfrak J^{ab})
             -(partial_c V^a)mathfrak J^{cb}-(partial_c V^b)mathfrak J^{ac}.

The covariant-tensor formula and this density formula are not interchangeable.
The finite density pullback includes det DI_n and two inverse Jacobians;
the invariant metric/volume isometry accounts for these when using covariant
tensor pairing. Omitting the two index terms changes the transported source.

## BT5. Actual two-bank cancellation and retained roots

At every n, Jhat_+,n+Jhat_-,n=Khat_n. Their two interface deltas cancel
because their outward velocities are opposite and the source restriction
is the SAME tensor. This holds per original b, not by pairing ket/bra centers.
The saved CB1/CD2 Euclidean initial-data map is linear and uses the same
full inverse on both banks; hence their summed data are the data of K_E.
The individual-bank obstruction must NOT be promoted to a failure of that
summed Euclidean source or cap. Whole-source strong secants may suffice for
the summed initial data, once their global norm has actually been proved.

The two continued D_W,+/- kernels still carry different inherited order/bank
labels. The cancellation above does not authorize replacing them by one
arbitrary continued kernel. It applies before continuation to the common
Euclidean inverse and matched value/normal-jet map, as in CB7a--8.
If the two interface coefficients are paired with different one-sided
continued kernels, their sum involves the difference of those kernels,
not zero automatically. Its meaning uses the original common regulator and
sewing jump prescription; no product of a sharp delta with an unspecified
discontinuous kernel is being defined by this review.

For an individual bank, conservation gives

    div(1_E K_E)_b=-n_out^a K_E,ab delta_Sigma.         (BT6)

The known constraint/gauge root records this flux or the sourced-versus-
homogeneous continuation distinction; it is not a free tensor delta added
to cancel BT3. In particular prepared-domain D16--19's nonzero homogeneous
cap root can persist even for summed conserved Euclidean data. Its source
particular cancels it through a second jet, not by setting K_E|Sigma=0.
The original normal contact and fixed C0 likewise do not erase BT2.

## BT6. Full inverse naturality and moving trace identification

For the DECLARED complete-H3 auxiliary realization, P_E=-Box_tensor-2+2g tr
is a natural connection-Laplacian operator with P_E>=1; trace reversal is
parallel. Isometry pullback is unitary on geometric L2, maps its smooth
compact core to itself, and preserves the closed/Friedrichs domain. Uniqueness
of the inverse therefore gives I_n^* D_H,E=D_H,E I_n^*. This is a proof for
that full auxiliary inverse, not for isolated projector summands or an
unconstructed physical gravity/constraint covariance.

Let Sigma_n=I_n Sigma, RT_n=I_n RT and n_n=(I_n)_*n_E. Exact tensor naturality
gives, for hhat_n=(1/2)D_H,E Jhat_n,

    I_n^*hhat_n=(1/2)D_H,E(1_E K_com,n),
    I_n^*(hhat_n|Sigma_n)=(I_n^*hhat_n)|Sigma,
    I_n^*(nabla_n_n hhat_n|Sigma_n)
                               =nabla_n_E(I_n^*hhat_n)|Sigma. (BT7)

RT restrictions obey the same rule. Normals, all tensor slots and the Wick
frame must be transported; keeping a fixed normal on the moving surface
would be a different jet. A Euclidean isometry is not asserted to be a real
Lorentzian time shift. This identifies the pulled-back EUCLIDEAN initial data.

The D1 weight U^-alpha c_o^eta is not invariant under the whole Mobius map;
near identity alone does not give its global uniform equivalence. One may
transport it as what_n=w composed with I_n^-1, or prove the common-chart
weighted source estimates directly. The distance moment c_o^beta has a
bounded ratio under nearby isometries because their reference points stay
in a compact set; this is distinct from the U^-alpha factor.

## BT7. Targeted GS5 receipt and a sufficient next domain

Targeted read of heading GS5, formula GS7, and its GS4 identification in
`holographic_bulk_replica_global_source_candidate_20261028.md`, SHA256
`4484bf7c25e57738da15db23f23f9601971eb14ed0f654818c5b1e50bbbc9e27`.
GS1--4's actual global source estimates are the other reviewer's scope.

ACCEPT GS5/GS7 CONDITIONAL on its strong complete-source Z_beta^1 secant.
Here beta=alpha+eta<1, alpha,eta>=0, eta<1/2. Explicitly

    w/c_o^beta=(2/(1+U^2+X^2+Y^2))^alpha.

This quotient and its geometric first derivatives are bounded, so a strong
Z_beta^1 secant implies strong unweighted and w-weighted H1 secants.
For the ACTUAL E_+/- above, multiplication by the fixed indicator maps H1
continuously to H^s,0<s<1/2. In a normal collar the cross-interface fractional
term is bounded by int_0^1 |u(r)|^2 r^-2s dr, controlled by the H1 trace/normal
norm exactly when s<1/2; bounded geometry and a partition give the global
bound. Since w commutes with the indicator, the same holds with the weight.
Thus the precise source derivative is

    dot J_com=1_E[-dot That-Lie_V T_0],
    dot M_E,bank=(1/2)D_H,E dot J_com.                 (BT8)

The existing D9 bound then gives strong H^(s+2) response secants and D11
gives value H^(s+3/2), normal jet H^(s+1/2) on Sigma; value H^(s+1) and
first derivative H^s on RT, with the same weights. All norms include the
unweighted component. BT7 identifies these with the ACTUAL transported-bank
and moving-surface Euclidean data, rather than a newly chosen bank.

A concrete sufficient next source domain is therefore the parent's C1-at1
curve of complete T_com,n in Z_beta^1, including the base Killing-generator
domain. Alternatively weighted L2 convergence of its material secant plus
a uniform weighted H1 bound on that secant yields strong H^s by interpolation.
The propagated minimal stress AND transported P must be included before
restriction/inversion. The singular moving-bank tangent BT3 is not required
to belong to positive H^s after making this exact common-cut identification.

If one instead retains fixed normalized coordinates, the delta route requires
a negative-Sobolev/source-layer inverse theorem. Order-two elliptic smoothing
of H^(-1/2-epsilon) gives only H^(3/2-epsilon); the ordinary first-normal
trace theorem used in D11 no longer applies. One-sided layer/jump traces
would need a separate proof. This is a genuine domain change, not GS7.

Conditional GS7 supplies the auxiliary Euclidean cap and initial/RT data
derivative only. It does not prove LC4's extracted coefficients/conormal
remainders, the Lorentzian cap/N_EP derivative, physical cut admissibility,
ordered E/L attachment or entropy. No root/interface flux has been discarded.

## Read receipt, controls and checkpoint

Prepared-domain D1--11 and D12--19 were read at SHA256
`8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377`.
Actual bank assignment/continuation CB1--8 was read at
`190b0a2cda2f6655b8f2bbe54068b9db5f47d99eaa7c4792c35cf4e0c87dd4f9`,
with its CD1--4 independent domain qualification and the original half-cap
Ward source convention. The429 receipt contains429 frozen hashes.
The GS5 target hash above was rechecked unchanged at20:42:55; source proofs
GS1--4 were not independently audited or approved by this sidecar.

Two exact in-memory controls reproduce V^y|Sigma and the actual Euclidean
K_yy/z limit -3sqrt(2)l^2/4. The step sign and Sobolev power were derived
analytically in BT3. No script/report or other file was written.
Core BT1--3 saved20:37:43 before20:40; transport/cancellation addition
saved20:40:17. A direct-guard interval20:38:14.926--20:40:17.604 was
122.678seconds and violated120s. It was reported; the live watcher did
not cure it. Subsequent direct guards20:41:53 and20:42:54 complied.

Final physics/monitor close20:43:47UTC, before20:45. Fresh direct guard54%;
own watcher8360 inspected through20:43:10 and stopped, exit130. All calculation
sessions exited; no agents or other owned sessions remain. Parent reports
the complementary TW5 source review accepts the Z_beta^1 secant conditional
on this bank identification, so the two stated scopes compose to GS7.
That is a complementary-review composition, not my independent audit of
GS1--4. No further physics was performed after this closeout.
