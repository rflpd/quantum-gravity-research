# Actual ordered window: initial gauge value, jet and completed Ward test

2026-10-30. FINAL SCOPED REVIEW; physical gauge-current cancellation open.
Sole owned file; no agents. Stop11:45UTC.
Direct start11:36:04.623755UTC42%; own45s watcher80765 confirmed live.

## WN1. Density and orientation fix both time-face signs

Use ds^2=-N^2 dt^2+gamma_ij dx^i dx^j, future n=N^-1 partial_t,
dV=N dt dSigma, q_t^b=n_a K_C,12^ab and K_C,12^tb=-q_t^b/N.
The two original scalar angles, same-center densities and fixed C0 are
kept in K_C,12=i sqrt(2)[S(W_>,+,W_<,+)-S(W_>,-,W_<,-)].
Set J=w_s chi_r K_C,12, w_s(t)=int_0^s delta(t-u)du. Then EXACTLY

 div J=-chi_r q_0 delta_Sigma0+chi_r q_s delta_Sigmas
       -w_s m_a K_C,12^ab delta_T+w_s chi_r div K_C,12. (WN1)

Here delta_Sigmat=delta(t-t0)/N, outward spatial m defines the tube,
and its measure is N dt dA. Each extra outer cutoff has its own such
face; smooth cutoffs give their literal gradient instead. Both signs
hold also for s<0, with oriented time/spatial integrals. There is no
endpoint half-delta. This is the inherited W15 specialized without any
point-primary substitution or independently altered source.

## WN2. The initial value loses the lower face; its jet does not

Let A=Box_vector-2 and C_A=A_ret^-1-A_adv^-1, as in C7. All source-slot
integrals use the preceding invariant measures and vector bitensors.
Write V_lat=C_A[-w_s m K delta_T], V_int=C_A[w_s chi_r div K].
At one matched regulator F R0=2kappa C_A div J plus its explicit Ward
defect if the regulator fails F C_H=2kappa C_A R^dagger.
For the exact causal difference on the slice,

 F R0|0=2kappa[C_A(0,s)chi_r q_s+V_lat|0+V_int|0].       (WN2)

The omitted lower term is -2kappa C_A(0,0)chi_r q_0=0. The upper sign
is PLUS with future-normal q=n K; a minus applies instead to the
coordinate density j=N K^t=-q. This distinction fixes the proposed
sign without changing C_A. Switching to the inverse of -A also changes
its causal difference. Do not mix either convention.

For A with principal part -partial_n^2, the observation normal jump is
nabla_n C_A(0,0)=-Id delta_Sigma (with fiber identity). Therefore

 nabla_n F R0|0=2kappa[chi_r q_0+(nabla_n C_A)(0,s)chi_r q_s
                                +nabla_n V_lat+ nabla_n V_int]|0. (WN3)

At s=0 the two time faces coincide and cancel, including their jets;
one cannot keep only the isolated lower-jet formula in that case.
At a regulator these statements use its matched projected jump, or
retain the jump defect. Connection terms do not change the equal-time
value zero. No scalar equation, trace projection or graviton phase
contact has been discarded in deriving the vector-kernel identity.

## WN3. Actual cap saturation and the completed root

For the SUMMED original n=1 full cap M_h, D16 already establishes
F M_h|0=0 and nabla_n F M_h|0=2kappa q_M. These are distinct: the second
is generally nonzero. Put eta^b=n_a bar M_h^ab on the initial right
slice (indices contracted with the original fiber pairing). Then

 Omega_gf(M_h,R0)=<eta,F R0|0>/(2kappa)
   =<eta,C_A(0,s)chi q_s+V_lat|0+V_int|0>,               (WN4)

up to the explicit matched-regulator Ward defect. This is the original
bare-spine functional, not a proof it vanishes. The general finite
formula retains -(1/(2kappa))<n_a F_b(M_h),bar R0^ab> if the cap
regularization has not preserved its initial Ward value.

The Oct25 review ALREADY proves the final-face cancellation when both
internal imaginary branches and both original geodesic rows are added
with their original ordered contour factors. It gives
 Gamma_tree[v]=-<q_0,v|0>+Gamma_lat[v]+Gamma_reg[v]+Gamma_mismatch[v].
This is not a new result here, nor a statement about the spine alone.
Its imaginary kernels must remain the corresponding continued contour
kernels; replacing them by causal kernels at artificial real endpoints
would not prove this identity. Once the matched contour Ward identity
transposes to the root, that root is on the REAL initial interface and
uses -2kappa C_A(q_0 delta_Sigma), not a Euclidean inverse.

The cap-saturated vector test is v_eta=(C_A,contour)^t(eta delta_Sigma)
on each actual branch. On the real root v_eta|0=0. Thus the known root
has ZERO initial gauge-current pairing with this actual cap; its normal
constraint jet remains +2kappa q_0. This is the application of W19,W29,
W33 and D16, not a newly proved root regularity theorem. At a finite
cutoff B_Lambda=C_A,Lambda|0,0 the root pairing is instead
-<eta,B_Lambda q_0>; jump J_Lambda=-nabla_n C_A,Lambda|0,0 gives the
known +2kappa J_Lambda q_0 jet. No inference places the actual quadratic
source in the projector's range. The normal-jet defect is not a second
graviton phase contact; A delta-SDS^t remains counted once.

Consequently the completed initial gauge current reduces, at the same
regulator and in its specified bulk contraction, to
 Gamma_lat[v_eta]+Gamma_reg[v_eta]+Gamma_mismatch[v_eta]
 -<eta,B_Lambda q_0>-(1/(4kappa))<eta,Delta_H,Lambda T_eff>, (WN5)
plus the displayed cap-Ward defect when present. A separate state/cut
variation must be added according to its actual observation map; it is
not an automatic cancellation of WN5. This is smaller than an unknown
continued RT trace but its continuum vanishing is still unproved.

## WN4. What actually cancels at the scalar precision level

For the two DIFFERENT endpoint rows ell_1,ell_2 on the same finite
ordered contour, G=mathsf K^-1, set
 e_j=delta ell_j+ell_j B,
 J_v=delta mathsf K+B^t mathsf K+mathsf K B.
The original scalar-closed Ward derivative is exactly
 [e_1 G ell_2^t+ell_1 G e_2^t-ell_1 G J_v G ell_2^t]/sqrt(2). (WN6)
All row measures, source paths, angular words and precision-domain
variation enter these matrices. Fixed C0 has zero derivative. This
checks the actual both-endpoint cancellation under a CONTINUOUS proper
coordinate transformation with e_j=J_v=0. It does not change the source
to a point primary. For a segmentwise transformation with a jump at the
midpoint or root, J_v includes its interface insertion, and e_j includes
the geodesic path crossing term. They cannot both be set zero by invoking
the full-contour congruence. This is precisely why the cancellation must
first telescope the original internal branches, not only the trunk.

In an open real branch away from insertion/ordering collisions,
div S(f,g)=((Box-m^2)f grad g+(Box-m^2)g grad f)/2.
Thus the unfiltered free Wightman Wick products have zero interior
divergence there. The integrated actual source still retains contacts
at the angular diagonals, contour joins and any finite regulator failure
of the wave equation. A fixed finite projected or heat-smoothed field
does not inherit the local equation by name alone. Neither this open-
branch statement nor equal real-time configuration commutativity proves
q_s=0 for the displaced two-angle product. No nonzero continuum q_s is
claimed either: its only meaning here is the original integrated finite
word followed by its admitted common limit. No oscillator counterexample
is substituted for those source integrals.

The remaining interface is concretely tested by
 B_Gamma[v]=delta I_Gamma+G_after I_Gamma-I_Gamma G_before,
with its induced conditional source P_c(y), including BOTH conditional
mean squared and covariance as in W22--23. If v_eta vanishes at the root,
its derivatives need not; variation of matching deltas, normal frames,
joint angle or a fixed spectral projector can still contribute. Root
value zero therefore does not annihilate this cut-matrix insertion.

## WN5. A precise common-heat Ward check, with its domain limitation

There is a sufficient differential identity for a complete Euclidean
scalar heat regulator; it is not a construction of a new contour.
Represent scalars as half densities in a fixed reference L2 space. For
a smooth compact proper coordinate flow, its generator is skew adjoint,
B=v.partial+(div v)/2, and the transported self-adjoint scalar precision
and its domain obey K_e=U_e K U_e^-1. Therefore delta K=[B,K].
For the SAME heat function G_epsilon=exp(-epsilon K)K^-1, functional
calculus or Duhamel differentiation gives exactly

 delta G_epsilon=[B,G_epsilon]=B G_epsilon+G_epsilon B^t.

Together with delta ell_j=-ell_j B, the derivative of
ell_1 G_epsilon ell_2^t is zero, at every positive epsilon. The actual
finite radial profile and Gaussian/cap rows can be used directly: no
extra radial smoothness or modification of their weights is needed
for this finite smoothed pairing and its coordinate congruence.
The source half-density conversion and its inverse must be made once
on BOTH rows. Original boundary heat preparation is part of ell_j and
is not replaced by this propagator heat function.

The shortcut delta G_epsilon=-G_epsilon(delta K)G_epsilon is false.
The correct derivative integrates exp(-uK)delta K exp(-vK) over
u,v>=0,u+v>=epsilon, with a minus sign (W7), not u,v>=epsilon.
For the coordinate commutator it reduces to the displayed exact Ward
identity. This discharges the heat-differentiation defect on the stated
complete, transported Euclidean domain. It does NOT discharge a fixed
projector's leakage, a fixed untransported cut, nor a Lorentzian contour
kernel: e^(-epsilon K_E) cannot simply be treated as a causal cutoff
with the canonical equal-time jump. The actual v_eta continuation and
cut realization still require their WN5 remainder comparison. No such
identification has been proved in this batch.

## WN6. Disposition and provenance

Accepted: the exact actual-source face decomposition and future-normal
upper sign; the distinct initial value/normal-jet formulas; and the
explicit cap-saturated remainder WN5. Final-face telescoping and the
root value/jet are inherited results, not new discoveries. No actual
nonzero upper-face coefficient or full gauge-current cancellation was
established. The smaller outstanding assertion is that the original
assembled lateral/regulator/cut functional in WN5 vanishes or has the
specified physical correction, with its own domain estimate. Cap X
membership alone is not a bound for these vector contour tests.

Read: ordered-source Ward W1--33 and finite defect definitions,
dac583b02184f941f7e977779a77274abe2020d50f44a56551aef22893cbd55f;
original-cut C6--10,
adbeea3ca3fa915d903595b35a54fb7b8f8039320019f993b3b65fe9b7c7d478;
internal preparation1--4 and source-placement qualifications,
320c3c035848cb7257c3b135d68aec73225413c3f6b50a8065bbe424a87687a6;
actual-prepared D16--19,
8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377;
ordered-geodesic G11--14 targeted contact/source passages,
1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a.
No agents, numerical campaign, new literature or frozen-file edits.

Direct quota cadence:11:36:04.623755 (42%),11:36:45.228965 (41%),
11:38:21.072427 (41%),11:38:33.845915 (41%),11:40:40.742846 (41%),
11:41:33.298517 (41%),11:42:50.209178 (41%),11:43:25.196016 (41%).
The11:38:33--11:40:40 interval was126.896931s, a direct-cadence LAPSE.
All other listed intervals were<=120s. The live45s watcher was inspected
repeatedly; it does not excuse the lapse. Mathematical work is now done.
Watcher80765 stopped with confirmed exit130; last report
11:43:46.162348UTC41%. Final direct11:43:47.701946UTC41%, continue.
Frozen before the assigned11:45UTC deadline.
