# Labelled original sources in the full harmonic reduction

2026-10-25, interval10. **Completed bounded source-saturated review.** Only this new
review is owned; all preceding reviews and parent candidates are frozen.
No numerical campaign, source-bank replay, new source, or agent.

The full harmonic pairing reduces to explicit trace, divergence and TT
source functionals. A complete conserved cap removes the vector-square
pairing, but it does NOT remove the scalar Hessian correction against a
windowed fold. A banked cap has an additional, computable seam source.
Thus the old complete-conserved-source pairing equivalence is not an
identity of the original labelled E/L contraction. The difference is
given below without introducing an unspecified missing kernel.

The compact result is L24–L26: four cap functionals built from the
original trace and both regular-bank seam fluxes determine the correction
through the actual fold trace and divergence. Their physical placement
and qualified limits are sections 7–10. No integrated nonzero remainder
or equality with the physical charged-sector covariance is claimed.

## 1. Conventions and the actual source-saturated identity

Use the complete Euclidean H3 realizations and kappa=8piG. Write
`L0=-Box_scalar`, `G_m=(L0+m)^-1`, `A_v=-Box_vector+2`, and

```text
H f=nabla_a nabla_b f,       R_g v=2nabla_(a v_b),
B=g-H G4,                  R_g^dagger J=-2 div J,
H^dagger J=div div J.
D_H=4kappa U_TT-2kappa B G3 B^dagger
                         +2kappa R_g A_v^-2 R_g^dagger.   (L1)
```

Mass labels are mass SQUARED. All products and daggers in L1 first refer
to the matched complete-space Euclidean realization. The unrestricted
identity and its domains are [resolvent review R5–R9, lines 131–219](holographic_bulk_harmonic_resolvent_review_20261025.md).
The interval9 target is [state-sewing results, lines 184–212](holographic_bulk_state_sewing_results_20261025.md),
including [replica review RS4 and RS12, lines 110–138 and 477–501](holographic_bulk_replica_right_sewing_review_20261025.md).

For each labelled source J define the explicit projections

```text
tau_J=tr J,          d_J,b=nabla^a J_ab,
sigma_J=nabla^b d_J,b,
b_J=B^dagger J=tau_J-G4 sigma_J.                           (L2)
```

The letter b_J here is a scalar projection, not a source-center label.
Let J_TT be its orthogonal TT projection, made explicit in section 2.
For two labelled sources E,L the exact Euclidean bilinear form is

```text
F_H(E,L):=<J_E,D_H J_L>
 =4kappa <J_E,TT, L_TT^-1 J_L,TT>
  -2kappa <tau_E-G4 sigma_E, G3(tau_L-G4 sigma_L)>
  +8kappa <d_E,A_v^-2 d_L>.                              (L3)
```

The vector coefficient is +8kappa because each R_g^dagger supplies -2.
The pairing is bilinear on continued sources, not an inserted Hermitian
norm. The tensor contractions retain both copies of a mixed index.
The original selected half-vertex amplitude has the convention
`D_EL=-F(E,L)/4`; its corresponding coefficient changes must therefore
be multiplied by -1/4. L3 by itself is not a positive metric covariance
or a physical-cut construction.

## 2. Explicit TT source: trace and divergence BEFORE elimination

Define the tracefree symmetrized gradient and its positive vector operator

```text
C v=R_g v-(2/3)g div v,
M=A_v-(1/3)d div,
div(C v)=-M v,             C^dagger C=2M.
e_J=d_J-(1/3)d tau_J,
J_TT=J-(1/3)g tau_J+C M^-1 e_J.                           (L4)
```

Indeed the trace vanishes, and the divergence is e_J-M M^-1 e_J=0.
The subtracted part lies in the trace plus conformal-gradient ranges,
orthogonal to TT. This is the actual TT source, rather than an unchanged
physical-mode overlap assigned after dropping the other sectors.

The inverse in L4 is also explicit in the existing scalar/vector family.
With `delta=-div`, `P_L=d G0 delta`, `P_T=1-P_L`,

```text
M^-1=A_v^-1 P_T+(3/4)d G3 G0 delta.                       (L5)
```

On exact vectors, `M d=(4/3)d(L0+3)`; on co-closed vectors M=A_v.
The scalar gap L0>=1 fixes G0 and excludes an adjustable massless zero
mode. These are complete-H3 projections, not a selection of initial-slice
harmonic forms. For a conserved source L4 simplifies to

```text
J_TT=J-(1/2)[H+g(L0+2)]G3 tau_J,             d_J=0.       (L6)
```

Multiplying a tensor by a cap/fold window does not commute with L4.
Apply L2–L5 to the windowed ORIGINAL tensor, retaining its divergence
distributions, not to a projected source subsequently truncated by hand.
The projected fields generally spread outside their original support.
The pairings in L3 are global after projection; the E/L subscripts retain
the original vertex provenance. Restricting the projected fields again
to E or L would apply a second window and change the calculation.

## 3. Difference from the original scalar-trace representative

Write the earlier Landau/conserved-source expression as

```text
D_0=4kappa U_TT-2kappa g G3 tr.                           (L7)
```

This is the old D_E trace/TT representative on its qualified conserved
sources. Its displayed expression is well defined on the full Euclidean
source space, but its Einstein-response identity was not an unrestricted
unconserved-source inverse theorem. Comparing the two expressions gives

```text
Delta F:=<J_E,(D_H-D_0)J_L>
 =2kappa{<tau_E,G3 G4 sigma_L>
          +<sigma_E,G4 G3 tau_L>
          -<sigma_E,G4 G3 G4 sigma_L>}
   +8kappa <d_E,A_v^-2 d_L>.                             (L8)
```

All scalar products use the SAME inverse family. In particular
`G3G4=G3-G4` and `G4G3G4=G3-G4-G4^2` are combined smoothing resolvents;
their Hessian-differentiated pieces must not be extended separately.
The metric vector square is the full rough-vector inverse square, not
only a transverse physical polarization and not the square of a causal
commutator. These qualifications are essential to L8.

For a complete original cap source K_E,b with d_E=0, put

```text
chi_b=G4 G3 tau_b.
Delta F_fullcap=2kappa <chi_b,sigma_L>
              =-2kappa <d chi_b,d_L>
              =2kappa <H chi_b,J_L>,
(D_H-D_0)K_E,b=2kappa H chi_b.                            (L9)
```

The vector-square term and the terms involving sigma_E disappear. The
remaining scalar Hessian does NOT disappear unless the actual fold
divergence annihilates d chi_b. For two complete conserved sources it
does vanish, recovering the old pairing equivalence. For a full cap and
an open fold it is a specific root/terminal/lateral/ordered source
functional, not an uncomputed kernel difference. A vanishing value for
a special labelled pairing would require proving that functional zero.

In the selected amplitude convention,

```text
D_EL,H-D_EL,0=-(1/4)Delta F,
full cap: D_EL,H-D_EL,0=(kappa/2)<d chi_b,d_L>.             (L10)
```

These equations compare the same labels and sources. They do not declare
that a gauge-dependent piece of an incomplete selected diagram is a
nonzero physical entropy or that a full-contour completion cannot cancel
it. They identify exactly what has to be transported or accounted for.

## 4. Original cap tensor and the cap-bank seam

Keep the finite original normal weight, heat width, cap, fixed C0 and
same-b definition `Q_b=(O_w(f_b)^2-C0_bb)/sqrt(2)`. With
`L_b=<phi O_b>`, mass squared -3/4,

```text
K_E,b=sqrt(2) S_m(L_b,L_b)-P_bb,
tau_b=sqrt(2)[-(1/2)(grad L_b)^2+(9/8)L_b^2]-z^2 P_bb,zz,
div K_E,b=0.                                             (L11)
```

P_bb has only zz and zi components; the factor z^2 in the trace is the
background inverse metric. Its ACTUAL geodesic tail is

```text
P_bb,zz=-sqrt(2)N{f_b U_b+(1/2)partial_i[f_b partial_i W_b]},
P_bb,zi=-sqrt(2)N z f_b partial_i V_b,      P_bb,ij=0,
U_b(z,X)=integral_z^R dr w'(r)[r partial_r psi_b+psi_b/2],
V_b(z,X)=integral_z^R dr w'(r)psi_b,
W_b(z,X)=integral_z^R dr (r^2-z^2)w'(r)psi_b,
psi_b=L_b/sqrt(z), N=sqrt(2pi).                           (L12)
```

These are [source-vertex review, lines 117–207](holographic_bulk_source_vertex_review_20261024.md).
The source equation of the prepared leg is inhomogeneous; the preparation
divergence cancels the bulk stress divergence. It is incorrect to discard
P because its tangential components vanish, to assume w(0)=0, or to add
its row derivative again to a complete K_E response.

Let chi_E be the ORIGINAL labelled regular-region/bank metric-vertex
window, held fixed in this particular derivative, and set
`J_E=chi_E K_E,b`. For a sharp Euclidean bank with outward unit normal nu,
write `q_E,b=nu^a K_E,ab` and normalized surface delta delta_Gamma. Then

```text
tau_E=chi_E tau_b,
d_E=(d chi_E).K_E,b=-q_E delta_Gamma,
<sigma_E,f>=integral_Gamma dSigma q_E^b partial_b f,
G4 sigma_E(Y)=integral_Gamma dSigma_X q_E^b(X)
                                             partial_b^X G4(Y,X),
b_E(Y)=chi_E(Y)tau_b(Y)-G4 sigma_E(Y).                    (L13)
```

Sum all bank faces with their own outward normals. A smooth window uses
`d_E=(d chi_E).K_E` directly. The seam flux is explicit:

```text
q_E,b=sqrt(2){(nu^a partial_a L_b) partial_b L_b
          -(1/2)nu_b[(grad L_b)^2-(3/4)L_b^2]}-nu^a P_ab. (L14)
```

Thus L3 and L8 have completely specified cap-side trace and vector
arguments. In particular the vector term becomes
`-8kappa integral_Gamma q_E.(A_v^-2 d_L)`; the scalar seam uses the
derivative of G4 in L13. Neither is removed by global conservation of
the unwindowed ancestor.

At the bank, the source for L4 is explicitly

```text
e_E=-(1/3)chi_E d tau_b
              +[-q_E+(tau_b/3)nu]delta_Gamma.             (L15)
```

This is a concrete effective TT source with a scalar/vector seam
correction. It is not chi_E times the complete-source TT projection.

For comparison, retaining an explicit face instead of extending the
window distributionally gives exactly

```text
integral_E J:H f
 =integral_E (div div J)f
  +integral_Gamma [nu_a J^ab partial_b f-nu_b(div J)^b f],
integral_E J:R_g v
 =-2integral_E (div J).v+2integral_Gamma nu_a J^ab v_b.    (L16)
```

For conserved K_E the first face in L16 is q_E.df and the second
bulk-divergence face is zero. L13 is the same identity with the face
included in sigma_E. One must choose one bookkeeping convention, not
add both copies of the seam.

### 4.1 The original REGULAR region has two faces, not a full closed cap

For the primary regular/excess split the cover has angular period
`beta=2pi alpha`, the regular vertex lies in `0<theta<2pi`, and the
second vertex initially lies in the excess part. Let nu_inc point in the
increasing theta direction and `q_inc=nu_inc.K_E`. Then L13 specializes to

```text
d_E=q_inc|0 delta_Sigma0-q_inc|2pi delta_Sigma2pi.          (L16a)
```

The outward flux q_E in L13 is -q_inc at the lower face and +q_inc at
the upper face. In particular every seam integral in L23 below is the
UPPER MINUS LOWER bank value, for example

```text
Theta_E(Y)
 = integral_Sigma2pi q_inc^a nabla_a^X Q34(X,Y)
    -integral_Sigma0 q_inc^a nabla_a^X Q34(X,Y).            (L16b)
```

These are the actual labelled currents of
[concurrent labelled-contour review LC5–LC6, lines 103–144](holographic_bulk_labelled_contour_reduction_review_20261025.md),
read for the scope of this audit, not altered here. On a genuinely closed
periodic Euclidean test the faces identify and cancel as alpha goes to
one. On the opened cap-first E/L banks the kernel values in L16b keep
their separate orders. One cannot cancel them before taking those
boundary values and the source/modular integrals.

The finite original gap applies to both endpoints AND their geodesic
metric paths, so P has no direct support near these seams for the
admitted finite replica transport near alpha=1. It does not make the
propagated bulk stress vanish there. For example the original image-kernel
jet `L_b(z,x,0)=z^(3/2)l_b(x)+O(z^(7/2))`, with l_b>0, gives

```text
K_E(nu_E,nu_E)=-3sqrt(2) z^3 l_b(x)^2/4+O(z^5)            (L16c)
```

on the open initial right disk with nu_E=z partial_y. This follows from
the already qualified initial jet and the canonical stress in L11; it
agrees with the concurrent review's LC7–LC8. Thus the normal seam source
is demonstrably present for the actual positive source. This does NOT
prove that the complete signed L25 correction is nonzero: its continued
kernels, terminal/ordered terms and source integrals can still cancel.
Reflection of the full J is not used to delete an individual b bank or
a selected c endpoint pair.

## 5. The actual two-angle fold trace and divergence

For the SAME c endpoint pair, with its inherited internal order, write

```text
W_1,+(Y)=<phi(Y) A_s>,       W_2,+(Y)=<phi(Y) B_s>,
W_1,-(Y)=<A_s phi(Y)>,       W_2,-(Y)=<B_s phi(Y)>,
A_s=alpha_s(Phi_E(Delta/2,Y_>)),
B_s=alpha_s(Phi_E(-Delta/2,Y_<)),
Delta=theta_>-theta_<,
K_C,ab=i sqrt(2)[S_m,ab(W_1,+,W_2,+)
                                  -S_m,ab(W_1,-,W_2,-)]. (L17)
```

The original integrations are `dmu_c(p1)dmu_c(p2)` and dJ(c), with
`dmu_c=N[-w'(r)]f_c(X)dr d2X/sqrt(r)`. There is no new independent
bilocal source and no replacement of the two angles by the center angle.
The original modular midpoint weight acts on the complete expression
afterwards. These are [Ward W11–W13, lines 251–289](holographic_bulk_ordered_source_ward_review_20261025.md)
and [original assignment A12–A14, lines 310–375](holographic_bulk_original_modular_assignment_review_20261025.md).

The trace entering L2 is explicitly

```text
tau_C=i sqrt(2){-(1/2)[grad W_1,+ . grad W_2,+
                                  -grad W_1,- . grad W_2,-]
                +(9/8)[W_1,+ W_2,+-W_1,- W_2,-]}.         (L18)
```

For each sign define `e_j,+/-=(Box+3/4)W_j,+/-` on its actual ordered
contour. On a smooth ordering domain the unwindowed divergence is

```text
u_C,b=(i/sqrt(2))[
   e_1,+ partial_b W_2,+ + e_2,+ partial_b W_1,+
 - e_1,- partial_b W_2,- - e_2,- partial_b W_1,-].          (L19)
```

The four terms are the sum for the + ordering minus the sum for the -
ordering. L19 follows directly from
`div S_m(F,G)=[(Box-m^2)F dG+(Box-m^2)G dF]/2`.
It vanishes on an open domain if the supplied contractions are exact
homogeneous scalar bisolutions there. It does not assume that a finite
projected transfer preserves the equation, nor remove stress-ordering
contacts when two contour slots meet.

There is an entirely explicit weak prescription at those meetings that
does not introduce an unknown contact functional. For a compact vector
test v in the open integration region define

```text
U_C[v]:=<v,div K_C>
 =-i sqrt(2) integral dvol (nabla_a v_b)
        [S_m^ab(W_1,+,W_2,+)-S_m^ab(W_1,-,W_2,-)].        (L20)
```

Evaluate all W and differentiated products in the SAME finite contour
precision/order prescription; for example their field contractions are
the actual field rows times G_C times the appropriate endpoint rows.
Their T-star derivatives retain
`(partial theta_j)delta(theta_j-theta_k)[B_j,B_k]`, and the
derivative-delta versions for two independent slot derivatives, exactly
as [ordered-row G11–G12, lines 300–355](holographic_bulk_ordered_geodesic_row_review_20261025.md).
Thus L20, or that finite matrix differentiation, fixes the complete
u_C including its ordered/regulator contacts. L19 describes its strict
ordering-domain part. Neither a product of scalar commutators nor a
bare homogeneous-mode assumption replaces L17–L20.

Use the actual fold weight and spatial window,

```text
w_s(lambda)=integral_0^s dt delta(lambda-t),
J_L=w_s chi_r K_C,
tau_L=w_s chi_r tau_C,
q_lambda^b=n_a K_C^ab|Sigma_lambda,
delta_Sigma_lambda=delta(lambda-lambda_0)/N,
grad chi_r=-m delta_T,

d_L=-chi_r q_0 delta_Sigma0+chi_r q_s delta_Sigmas
                 -w_s (m.K_C)delta_T+w_s chi_r u_C.        (L21)
```

Here n is future directed, m is outward spatial, and
`K_C^(lambda b)=-q_lambda^b/N`. These conventions fix the root MINUS,
terminal PLUS and lateral MINUS, including s<0. They are the established
[W15–W16, lines 334–374](holographic_bulk_ordered_source_ward_review_20261025.md),
not a second derivation of the parent's fold-root Ward map. If a tube
or outer spatial window is smooth, keep its actual gradient before the
sharp limit. The ordered contacts are already inside u_C/L20.

The remaining projection inputs are now fixed without unspecified data:

```text
<sigma_L,f>=-<d_L,df>,
b_L=tau_L-G4 sigma_L,
e_L=d_L-(1/3)d(w_s chi_r tau_C),
J_L,TT=w_s chi_r K_C-(1/3)g tau_L+C M^-1 e_L.              (L22)
```

For example, differentiating the trace in e_L produces its own root,
terminal and spatial delta terms, in addition to q in d_L. They are
fixed by the actual tau_C of L18 and must not be omitted by taking the
window outside the TT projector. The double divergence is understood
weakly as displayed, retaining normal derivatives of the face delta.

## 6. A concrete bank-to-fold correction functional

L8 can be reduced further to known scalar/vector kernels acting on the
ACTUAL cap trace and its seam. This is useful for the labelled E/L
placement because it eliminates all derivatives on the fold distribution
before its initial/terminal faces are evaluated.

First in Euclidean signature set

```text
Q34=G3 G4=G3-G4,
Q344=G4 G3 G4=G3-G4-G4^2,
V2=A_v^-2.
```

At observation Y define the four cap functionals

```text
Phi_E(Y)=integral_E dX tau_b(X) Q34(X,Y),
Theta_E(Y)=integral_Gamma dSigma_X q_E^a(X) nabla_a^X Q34(X,Y),
Psi_E(Y)=integral_Gamma dSigma_X q_E^a(X) nabla_a^X Q344(X,Y),
V_E,b(Y)=integral_Gamma dSigma_X q_E^a(X) V2_ab(X,Y),
a_E,b(Y)=nabla_b^Y[Phi_E(Y)-Psi_E(Y)]+4 V_E,b(Y).           (L23)
```

For smooth chi_E replace each seam integral by its equivalent signed
divergence pairing. In particular `Theta_E=Q34^T sigma_E`,
`Psi_E=Q344^T sigma_E` and `V_E=-V2^T d_E`; the signs agree with L13.
The superscript T denotes the bilinear placement of kernel slots, not
complex conjugation after continuation. Formula L23 retains source
point X as its first, cap-labelled slot.

Substitution into L8 and one weak integration by parts on the fold gives

```text
Delta F=2kappa[<Theta_E,tau_L>-<a_E,d_L>].                 (L24)
```

This single expression contains the scalar cross terms, scalar-square
term and full vector-square term with their exact coefficients. In
particular its vector factor is FOUR inside a_E and hence +8kappa in
L8. It is a concrete source functional of L11–L23, not a notation for an
uncomputed Schur block.

Inserting the actual oriented fold divergence L21 makes it

```text
Delta F/(2kappa)
 = integral_0^s dlambda integral_r N dSigma Theta_E tau_C
   +integral_r0 dSigma a_E.q_0
   -integral_rs dSigma a_E.q_s
   +integral_0^s dlambda integral_partial_r N dA a_E.(m.K_C)
   -<a_E,w_s chi_r u_C>.                                 (L25)
```

The last pairing is evaluated by the inherited L20 prescription on its
open domains and contacts, with the same cutoff and oriented fold. No
endpoint half-delta is selected independently. L25 is also an explicit
prescription for the correction to the selected diagram: multiply the
whole right side by `-kappa/2` to obtain `D_EL,H-D_EL,0`.

For a complete conserved Euclidean cap with no bank interface, Theta_E,
Psi_E and V_E vanish, leaving `a_E=d(G4G3 tau_b)` and only the fold
functional in L9. A banked cap instead has the volume term involving
Theta_E tau_C as well as its altered a_E. Keeping only the full-cap root
term would miss those pieces. For two complete conserved sources all
these corrections vanish. Actual sources with nonzero trace or interface
flux do not fall into that sufficient vanishing class.

The full harmonic scalar/vector part itself, if it is required rather
than its difference from D_0, is already fixed by L3. Thus the constraint
contribution in the labelled source-saturated calculation is not inferred
from on-shell boundary-mode overlaps. It is evaluated with the actual
trace/seam/fold functionals just displayed.

## 7. Labelled continuation: what the Euclidean simplification does not do

The original E/L comparison needs the cap-first order of
[cut assignment lines 10–29](holographic_bulk_original_source_cut_assignment_20261025.md):
X remains on its specified Euclidean bank, and Y on the oriented real
fold. A Hilbert adjoint that exchanges them or complex conjugates one
source is not this selected graph.

For an admitted matched analytic kernel family denote its labelled
boundary value by a subscript cfr (cap-first regular/excess prescription).
The continued correction kernels needed in L23 are explicitly

```text
Q34_cfr(X,Y)=G3_cfr(X,Y)-G4_cfr(X,Y),
G4^[2]_cfr=-partial_m Gm_cfr|m=4,
Q344_cfr=G3_cfr-G4_cfr-G4^[2]_cfr,
V2_cfr=-partial_mu Vmu_cfr|mu=2,
Vmu=(-Box_vector+mu)^-1.                                 (L26)
```

These are continuations of the entire Euclidean resolvent products, with
the same boundary realization, normalization and source slots. They are
NOT products or squares of two Wightman/causal functions integrated over
a fabricated real intermediate time. The vector derivative includes its
longitudinal part and mass-dependent normalization, as established in
[resolvent review R13–R18, lines 287–395](holographic_bulk_harmonic_resolvent_review_20261025.md).
The Ward vector `A=Box-2` is the negative of A_v; changing that convention
midway through L26 would change the causal signs.

Using L26 in L23 supplies an explicit labelled cap functional a_E,cfr
and Theta_E,cfr. L24–L25 then remain the candidate equality to be tested
on the SAME admitted ordered domain, with every differential transpose
and face taken before a source limit. This is the specific correction to
an alleged replacement of the original D_0 by D_H on the labelled
placement. It is not an argument that their separately named real-time
kernels have already been identified.

The rigorous status is precise. The identities hold for the complete
Euclidean operators on the domains below. Their compact, matched
continuation holds wherever the full inverse family and labelled
continuation have been admitted. Extending them to the assembled original
fold still requires the same common contour limits as that fold. Neither
an arbitrary spectral truncation nor differentiating a separated-time
formula automatically preserves the inverse, projector and contact
identities. At a finite realization one must use its actual continued
kernel and derivative, or retain the calculable finite Ward/projection
defects; no continuum local jump is imposed on a truncation by fiat.

An especially tempting invalid step is to evaluate the WHOLE Euclidean
response chi_b=G4G3 tau_b at a real point and call it the cap-first
Wightman convolution. The full K_E bulk stress is nonzero near the
initial slice even though its preparation density has a Euclidean gap.
Its analytic Euclidean response is sourced there. Its homogeneous
cap-Cauchy evolution shares the first jets but differs by the zero-data
action-observation particular. This distinction was established in
[actual prepared-domain review section4, lines 259–422](holographic_bulk_actual_prepared_domain_review_20261025.md).
L26 retains the labelled kernel before the cap integral; it does not
assume those two continuations are the same.

### 7.1 A useful actual trace identity, with its ordering contact intact

For the complete Euclidean cap let
`j_b=(Box+3/4)L_b=N z^(5/2)w'(z)f_b=-s_b` and `p_b=L_b^2`.
The actual trace can also be written

```text
tau_b=(sqrt(2)/4)(L0+3)p_b+r_b,
r_b=(sqrt(2)/2)j_b L_b-z^2 P_bb,zz,
G4G3 tau_b=(sqrt(2)/4)G4 p_b+G4G3 r_b.                   (L27)
```

Here r_b is a scalar remainder, not a radial coordinate or region. It is
the explicit inhomogeneous scalar source plus geodesic trace, with the
original lower radial endpoint. The third line uses the COMPLETE
Euclidean inverse and the admitted p_b domain. The existing radial and
plane bounds put p_b in H2(H3), so `G3(L0+3)p_b=p_b` is legitimate there.
It is not a cancellation of the prepared r_b or a tracefree-source
assumption.

With a bank window, even this algebra acquires a fixed seam:

```text
chi_E (L0+3)p_b=(L0+3)(chi_E p_b)+c_E[p_b],
c_E[p]=2 d chi_E . d p+(Box chi_E)p,
G4G3(chi_E tau_b)
 =(sqrt(2)/4)G4(chi_E p_b)
   +G4G3[chi_E r_b+(sqrt(2)/4)c_E[p_b]].                 (L28)
```

The sharp-window version includes both delta and derivative-delta
distributions. The same strict-domain identity for the fold has

```text
Z=W_1,+ W_2,+-W_1,- W_2,-,
E_pair=e_1,+ W_2,+ + W_1,+ e_2,+
                   -e_1,- W_2,- - W_1,- e_2,-,
tau_C=(i sqrt(2)/4)[(L0+3)Z+E_pair].                     (L29)
```

Multiplying by w_s chi_r gives the identical commutator c_[w_s chi_r][Z]
if one moves L0+3 off Z. For the actual ordered product its T-star
contacts accompany that operation as in L20. These identities explain
why a scalar-trace factor cannot simply be canceled against a propagator
after discarding the labelled ordering. A Wightman homogeneous kernel
satisfies its homogeneous equation away from contact, while the full
Euclidean inverse has a delta source. L27–L29 may be used across a
continuation only with those contact and seam pieces transported too.

## 8. The geodesic row stays at its actual metric-slot position

The cap K_E already includes both variations of its same-b quadratic
source. Its local tensor P in L12 is obtained from the actual path
variation, not from an independent scalar trace term. Before radial
interchange the row is

```text
delta O_b[h]=-integral dmu_b(r,X) integral_0^r ds {
 (r s/2)h_zz(s,X) partial_r phi(r,X)
 +s^2 h_zi(s,X) partial_i phi(r,X)
 -s(r^2-s^2)/4 [partial_i h_zz](s,X) partial_i phi(r,X)}. (L30)
```

The corresponding two-endpoint variation has one row on each endpoint
and the single coefficient 1/sqrt(2). Its metric point is (s,X_j), not
the endpoint (r_j,X_j); its angular position can interlace with the
other endpoint. The three-slot ordering and tensor coordinate Jacobians
are fixed in [ordered-row G3–G9, lines 68–260](holographic_bulk_ordered_geodesic_row_review_20261025.md).

For the selected cap metric window apply L30 to chi_E h. In particular

```text
partial_i(chi_E h_zz)=chi_E partial_i h_zz
                                      +(partial_i chi_E)h_zz. (L31)
```

The second term is a prescribed path/window contact. Integrating the
FULL L30 by parts and interchanging its original radial integrals gives
`-<chi_E P_bb,h>/2` in the Q derivative, so `J_E=chi_E K_E` used in
L13 is justified for a metric-slot window. Multiplying a preprocessed
endpoint row by chi_E(endpoint), or suppressing L31's gradient, does
not produce that tensor. Restricting the source-center measure or its
endpoint density is also a different operation from labelling the
metric vertex. The fixed original w, heat/cap profiles and C0 are not
changed in any of these manipulations.

For the selected real fold, the source is L17–L21. Its internal imaginary
Duhamel branches and its own two geodesic rows are separate labelled
terms. In a common covariant ordering their Ward variations cancel the
bare terminal term, leaving the initial charge and lateral/join/regulator
terms. They cannot be substituted by simply replacing K_C with the
complete Euclidean K_E in L3. That would change the real-fold source and
would double count preparation contributions wherever they were already
included. The precise cancellation and residual are
[Ward W15–W17, lines 349–401](holographic_bulk_ordered_source_ward_review_20261025.md).

If those additional terms are assigned, apply L2–L3 to each ACTUAL
labelled vertex and sum with its original contour weight. A cancellation
of all label-summed gauge variations is not permission to erase L25
from the selected regular-region E/L term alone. The initial trace/basis
and matching variations derived in interval9 likewise enter once in
their actual slots; they are not another copy of P_bb.

## 9. Actual source limits: what interval8 already controls

The original finite widths and cap are not being removed. The admitted
whole-space bounds from
[actual prepared-domain D1–D11, lines 34–240](holographic_bulk_actual_prepared_domain_review_20261025.md)
give, uniformly on the original compact center set,

```text
w=z^(-a_w) cosh(r_o)^d_w,
a_w>=0, d_w>=0, a_w+d_w<1, d_w<1/2,
w K_E in H2(H3),
||w D_H J||_H^(s+2) <= C|kappa| ||w J||_H^s, 0<=s<=2.    (L32)
```

The subscripts distinguish these weight parameters from the physical
interval radius and the scalar projection b_J. In particular the leading
frame source at z=0 is O(z^2), governed by the nonzero P_zz lower moment,
not by a falsely excised preparation tail. The large-radius scalar image
and plane-moment estimates control the full noncompact source.

Smooth compact approximations K_E,n converge in this weighted H2 norm.
They need not be conserved: their divergence is the actual cutoff flux
`d chi_n . K_E`. It tends to zero in the weak derivative norm for the
complete source. With a fixed bank window the limit is instead L13 or
L16a; its finite interface is not another tail cutoff to discard.

The projection expressions in L2–L5 have a direct distributional meaning
on L2 tensors:

```text
tau_J in L2,       d_J in H^-1,       sigma_J in H^-2,
G4 sigma_J in L2,
A_v^-1 d_J in H1,
M^-1[d_J-(1/3)d tau_J] in H1,
J_TT in L2.                                              (L33)
```

The Euclidean gaps, complete-space elliptic regularity and the bounded
scalar/vector Hodge projections give these maps. Thus the scalar pairing
in L3 is an L2-resolvent pairing. Its vector form can equivalently be
read as `<A_v^-1 d_E,A_v^-1 d_L>`, with bilinear transpose when appropriate.
This is a well-defined smoothing form, not a pointwise product of two
surface deltas. L8 and the seam formulas inherit that definition. Finite
faces are reached by the controlled smooth-window approximation.

For a fixed controlled bank, `chi_E K_E` belongs to weighted H^s for every
`0<s<1/2`. Smoothing a proper normal layer of width eta gives error
`O(eta^(1/2-s))`. Consequently

```text
w D_H(chi_E K_E)|Sigma       in H^(s+3/2),
w nabla_n D_H(chi_E K_E)|Sigma in H^(s+1/2),
w D_H(chi_E K_E)|RT          in H^(s+1),
w nabla D_H(chi_E K_E)|RT    in H^s.                       (L34)
```

The approximations converge in these trace norms. The actual boundary
coefficient and outer-radius rates are those already proved in interval8;
no new numerical campaign or homogeneous-source theorem is substituted.
The RT statement needs s>0; plain L2 convergence alone is critical for
the first-derivative codimension-two trace. ADM data are the prescribed
linear maps of the first two Sigma jets. These are statements about the
FULL Euclidean response, not a physical gravitational state assignment.

Use L32–L34 on the assembled expression. In particular the independently
expanded Hessian-G0-Hessian pieces of a TT representation are not all
separately order-minus-two inverses; their massless and scalar3 contacts
cancel only in the proper combination. The resolvent products Q34 and
Q344 in L23/L26 keep their required combined smoothing order. The older
weighted theorem was not a license to take RT limits of every split
term in isolation or of a raw FG representative with upper-end growth.

For the actual replica bank this yields fixed-regulator, fixed-controlled-
geometry statements. It does NOT assert estimates uniform in a joint
limit of shrinking tip tubes, alpha->1, opened-bank boundary values and
angular/spectral cutoffs. The source's endpoint gap does not remove
K_E's propagated stress at the seam or at RT. Such joint limits must be
justified using the actual transported bank geometry, not inferred from
a generic density argument.

On the fold side L17–L25 are kept at the common ordered cutoff through
the SAME endpoint, source, midpoint and oriented-fold integrations.
The interval8 cap theorem does not prove that an individually displaced
W_1,+ W_2,+ is a continuum distribution, nor does it provide the required
integrated fold-source Sobolev norm. The already derived modular
divided-difference kernel has only a 1/omega tail at fixed other
frequency. This prevents borrowing the full modular-log exponential
bound for a standalone labelled E/L term; see
[original assignment section9, lines 583–774](holographic_bulk_original_modular_assignment_review_20261025.md).

The actual initial scalar charge bounds and the interval9 nonlinear
source-space Gaussian/OS family remain useful, accepted inputs. They
prove particular assembled scalar functionals, not this unproved exchange
of the fold, bank, metric and RT limits. No established cap limit or
normal scalar state is discarded by retaining that narrower obligation.

## 10. Consequence for a physical charged-mode reduction

The result is an actual-source reduction of the fixed harmonic
quadratic form, not a generic Schur witness:

* L4–L6 give its TT source with the explicit trace/divergence correction.
* L3 fixes its scalar projection and full vector-square contraction.
* L11–L22 supply those projections for the original same-b cap and same-c
  two-angle fold, including their finite preparation and interface data.
* L23–L26 give the exact bank/trace/face correction relative to the old
  scalar-trace representative, with the original E/L coefficient -1/4.

For complete conserved Euclidean source pairs this reproduces the old
pairing equality. For a complete cap paired with the actual open fold it
requires L9's explicit functional to vanish or to be assigned elsewhere
with its derived coefficient. For the regular bank it instead requires
the full L25 combination, including both cap faces. No current result
proves that combination zero or computes its actual fully integrated
value. Its nonzero source factors alone also do not prove a nonzero
physical remainder.

The parent's concurrently constructed INITIAL York/maximal charged
representative addresses the homogeneous physical oscillator block and
its admissible Cauchy data. This review neither reruns that work nor
identifies the spacetime TT inverse U_TT with that block by name. Initial
York projection, the covariant spacetime projector L4, and elimination
of the original contour's nonpropagating variables are distinct maps.
The boundary-mode current and source overlaps alone do not contain
L23's trace/seam kernels. Conversely a proper conversion of a complete
physical representative does not invalidate this source calculation;
its nonzero RT/source-volume terms must be retained in the comparison.

The concrete next comparison is therefore to insert the parent's
physical-block sources and identify the remaining scalar/vector/contact
functional with L3/L25 on the ORIGINAL labelled contour, including any
terms transferred by that reduction. Until that match, substituting a
charged-mode resolution for D_H or replacing D_0 by D_H inside only the
selected graph is not an established equality. This does not claim a
defect in the primary paper or an extra free edge parameter.

In particular U_TT cancels from the difference L8. The specific correction
does not demand a new fitted TT kernel: L26 uses the already specified
scalar and full-vector analytic families. What remains is their labelled,
same-source contraction and its admitted limits, followed by comparison
with the action-derived physical reduction.

At fixed b and c the equations above precede the original center and
modular assembly. For the source-induced modular insertion that linear
assembly has precisely the old measure

```text
integral dJ(b) integral dJ(c) integral dmu_c(p1)dmu_c(p2)
          integral ds [-W_m(s)] F(b;p1,p2;s),
m=(theta1+theta2)/2, W_m(s)=1/[4sinh^2((s+i m)/2)].        (L35)
```

Each reflected bank is included once as in the original dictionary.
Apply the chosen diagram's already assigned external factors, not new
factors inferred from this reduction. L35 is not a new entropy formula.
Keep the common contour regulator until the whole specified combination
has been assembled; no relation proved only for a fully reflected J is
used to erase an individual labelled cap/fold term.

## 11. Verification and input receipt

This is an analytic derivation. The coefficient checks were direct:
`div C=-M` fixes the PLUS in L4; the two -2 adjoints fix +8kappa in L3;
expanding the scalar product in L3 gives L8; substituting all four cap
functionals in L23 gives L24 and its factor four; the future-normal
fold convention then fixes every face sign in L25. The trace product
rule gives L27–L29 with the actual inhomogeneous source. These checks
use the source labels and faces in this task, not a generic Schur
example or a rerun of the old inverse-contact or free-current tests.
No numerical or symbolic campaign, source sampling, external lookup or
additional file mutation was performed.

Frozen input SHA256 values read for this review:

| Input | SHA256 |
|---|---|
| state_sewing_results_20261025 | `0bd3ad6678c1563910455fe4c9b244727490b9e8a60534f3fcb621e562cf943b` |
| replica_right_sewing_review_20261025 | `9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933` |
| harmonic_resolvent_review_20261025 | `0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39` |
| harmonic_resolvent_candidate_20261025 | `b387f0624769d409ff5f2558d66643e722331917f895772e6c42b7754a9c514c` |
| actual_prepared_domain_review_20261025 | `8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377` |
| original_source_cut_assignment_20261025 | `adbeea3ca3fa915d903595b35a54fb7b8f8039320019f993b3b65fe9b7c7d478` |
| ordered_source_ward_review_20261025 | `dac583b02184f941f7e977779a77274abe2020d50f44a56551aef22893cbd55f` |
| ordered_geodesic_row_review_20261025 | `1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a` |
| source_vertex_review_20261024 | `dfebd02b870ecf93adecaa7bbadae43897b89cc97b1013c47f1d91cde6c13691` |
| original_modular_assignment_review_20261025 | `0df3a2bea9c40c6c9068642424ff51eb4d13704e11b2978559fa9a44a594de3e` |

The concurrent labelled-contour review was read only through its
LC1–LC8 core, lines 1–177, as available at 14:31 UTC. Its later work is
not certified by this receipt. Only this new owned review was written;
all preceding notes and parent candidates were left unchanged.
