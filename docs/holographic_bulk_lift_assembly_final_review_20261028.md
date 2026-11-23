# Final lift/assembly review — 2026-10-28

New bounded batch; previous review remains frozen. Parent checkpoint 17:40,
stop 17:42 UTC. No nested agents. Initial guard 89% at 17:33:45;
own 45-second watcher 74678 confirmed live at 17:33:51. Stop <=35%/unknown.
Full parent read in this batch, sections 1--4, SHA256:
`2e4a39583a555d664872ae9e452aeb2d9bf9b727137d87d7ce958549a0a23b36`.
Gamma identification is reused from the frozen prior review, sections 1--2.

## 1. Chiral localization — ACCEPT

Write A(T,x)=(a_ch,b_ch,0,0,0); a_* in H_x^1 suffices.
q=z^2 A has q0=z^2(a_*,0,0,0,0), q1=z^2(0,a_*',0,0,0).
These are ordinary T jets; scalar reflection does not set q1 to zero.
Translations give ||q||_L6(z^-3 dT dx dz) <= C ||a_*||_H1 on the wedge.
Choose chi(z)=1 through z<=2a+epsilon for |T|<=a,z<=a, with smooth
compact upper support. For the inherited L convention, its exact residual
is R=L(chi q)=(-z^2 chi''-3z chi')A, supported beyond the causal past.
Green's radial form against the original advanced phi is O(z^2 log^M z)
uniformly in T after x pairing; the worst initial connection density is
also O(z^2 log^M z). Keep C_L including B_T q0/z and the original signs.
Thus chi q-D R=U_H(chi q0,chi q1) by transposition; D R vanishes on the
observation by causal support. For H1 coefficients this local assertion
follows by smooth H1 approximation and the integrable tested identity;
it does not assume R belongs to the stronger J_sigma forcing completion.
No lateral cutoff is needed. If one is used, retain its commutator too.
The upper cutoff is an auxiliary evolution comparison, not a source edit.

## 2. Full trace H_nu^(9/2) — ACCEPT with explicit finite norm

Use the localized actual tau0, tau1=0, retaining gamma, B and r_tau.
A sufficient norm M_tau is gamma H_x^6 + B H_x^6 plus
||z^(-5-eta) r_tau||_(H_b^6 H_x^6) in a fixed collar and the ordinary
H^6 norm of z^(-1/2)tau0 on the remaining fixed interior/transition band.
Here H_b uses dz/z and D=z partial_z; cutoffs and their derivatives are
included. Frozen remainder-domain section 6 supplies the needed interior
regularity in the preparation gap; a boundary expansion alone would not.
For dyadic h=2^(-j), f_h=theta(z/h)z^alpha F, let A_h bound
its rescaled radial-six/ordinary-x-six Sobolev norm. Interior graph
estimates give ||f_h||_Hnu^0 <= C h^(alpha+1/2)A_h and
||f_h||_Hnu^6 <= C h^(alpha+1/2-6)A_h. Spectral interpolation yields
||f_h||_Hnu^(9/2) <= C h^(alpha-4)A_h, including all cutoff derivatives.
For B, alpha=9/2 and A_h<=C||B||_H6, so sum_h h^(1/2) converges.
For the remainder alpha=9/2+eta and (A_h) is square summable; Cauchy--
Schwarz sums h^(1/2+eta)A_h. Hence the annular sum converges in the
CLOSED Friedrichs graph space and in L2 to the actual normalized datum.
The gamma fast root uses its separate domain proof, not these annuli.
Consequently ||z^(-1/2)tau0||_Hnu^(9/2) <= C M_tau.
Since 9/2>nu+2, saved LC1 controls separately H_x^1 values, one Euler
radial derivative and one ordinary T derivative. Thus tau=O(z^Delta)
in H_x^1 and tau_z=O(z^(Delta-1)) in L2_x, uniformly on the slab.
The integral z^(6Delta-3) proves L6 and the original tensor Green flux
is O(z^Delta log^M z). Keeping C_L identifies eta tau/3 with the SAME
kernel's trace evolution, including both actual jets. Bounds hold for
differences. No all-orders graph claim for B or the full trace is needed.

## 3. Exact assembly and finite source topology — ACCEPT

Fix 0<sigma<eta<sqrt(5)-2, N=10 and common upper cutoffs as above.
Use slots (a,b,v_T,v_x,U), c=c_x(0,x), e=partial_y c_y(0,x),
h=partial_y^2 c_x(0,x), k=partial_y^2 u(0,x), D=e+partial_x c.
The compulsory integer vectors are I0=(0,0,0,c,u0),
I1=((c_x-e)/4,0,0,u0_x/2,-D), J0=0,
J1=(0,0,-e,0,0), J2=(0,-(h+e_x)/4,-k/2,0,0).
I_n multiplies z^(3+n) in the value; J_n multiplies z^(2+n) in
ordinary T velocity. Retain J2 and independent h,k; never replace them
by x derivatives. Higher auxiliary I/J can be zero, with differences
left in r0,r1. This is the complete U+c family: no second Proca c peel.
Subtract the EXACT two jets of each lift. Gamma's scalar velocity zero
does not make its tensor velocity zero. Its Delta+1 differences remain
in r0,r1 since Delta+1>4+eta. The full trace keeps B and tau1=0.

A concrete sufficient finite norm M is a_* H_x^12 + gamma H_x^14 +
M_tau + sum ||I0,I1,J0,J1,J2||_H_x^24 + R_eta, where
R_eta=sum_(j=0,1)||z^(-4-eta)r_j||_(H_b^10 H_x^10) in the collar,
plus their ordinary H^10 norms on the fixed interior/transition band.
The stronger a/gamma orders safely control these residual norms after
exact subtraction (at most three x derivatives occur in gamma's jets);
their individual tail bounds only need H1/H8. All band norms are kept.
For the integer bound, F_n uses at most n x derivatives of its assigned
coefficient list. BC6--7 use at most N+3 in P5; L adds at most two.
Thus residual coefficient H_x^6 requires at most N+11=21 derivatives;
H24 is a conservative sufficient choice, not a claimed minimal order.
The inherited front H^(5+sigma), conormal-six and finite-profile bounds
then control ||Q_app||_L6 + integral J_sigma(LQ_app). R_eta controls the
complete induced I_sigma ledger by the frozen remainder-domain proof.
Consequently N_tail(m) <= C M on the fixed fold, also for differences.

Use paired center partition sums of the SAME completed K_E,c, preserving
radial/heat/cap profiles, conservation and P once. RD9/RD10 section 7
provides continuity of the weighted inverse/source norms and each fixed
finite coefficient, ordinary-y-jet and remainder norm just specified;
Gaussian center derivatives and compact finite center measure give their
Banach-valued quadrature convergence. Generic X2 convergence is insufficient.
Linearity of the original Cauchy transposition identifies the sum with the
localized ACTUAL two jets, and finite propagation identifies its field on
the observation. Recompute every Ward/scalar row from that SAME tensor
sum: retain the normal Ward root, Z and the B_T q0/z contact. No scalar
initial data are reset. This proves tail convergence for these quadratures.

## 4. Final decision and scope

YES to parent sections 3--4 at the exact hash above, relative to the
inherited reflecting-kernel, finite-profile and cascade results. No new
analytic identification or finite-order norm gap remains in this scope.
Original TD8 is explicitly a TAIL norm (tensor-energy domain section 5);
it does not prove compact physical pairing, full cap membership or entropy.
The fixed negative-fold pullback gives the same bound, not equal fold values.
Read inputs: boundary-completion argument and source ledger; fractional-
multiplier domain proof; front review sections 1--3; RD9/RD10 section 7;
original TD8 definition. Gamma proof reused; no new algebra run was needed.
Operational correction: direct guards 17:36:19--17:38:38 were 139 seconds
apart, exceeding two minutes; the live watcher does not cure this lapse.
Latest direct quota 88%. This batch does not alter the previous lapse record.
Final mathematical review saved UTC: 2026-10-28T17:39:25.863645+00:00
Own watcher 74678 stopped; exit 130 confirmed, final sample 88% at 17:39:14.
