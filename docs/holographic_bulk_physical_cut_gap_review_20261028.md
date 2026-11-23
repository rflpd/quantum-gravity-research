# Physical cut gap: a constrained null-sector identity

2026-10-28. FINAL bounded review; sole owned file; physics stopped21:30:31UTC.
The454 auxiliary cap/domain result is inherited, not re-reviewed.
Original scalar, source centers, banks, fixed C0 and half vertex retained.

## PC1. Compact scalar-generated conserved source: exact identity

Let f be real C_c^infinity(H3), Ric=-2g, E=delta(G-g), and define
J[f]=Hess f-g Box f+2gf. Then
div J[f]=0, tr J[f]=-2(Box-3)f=2 A3 f,
E(gf)=-J[f]/2, A3=-Box+3, Gm=(-Box+m)^-1.
The signs follow directly from div Hess f=d Box f-2df and the
three-dimensional conformal variation of the Einstein tensor.

The conserved-source Landau response R_L[T]=D_L T/2 is
-kappa gG3 tr T+2kappa U_TT T. Compact integration by parts gives
P_TT J[f]=0. Therefore R_L[J[f]]=-2kappa gf, with
E R_L=kappa J[f]. This keeps the canonical factor1/2 in the vertex.

The inherited harmonic projection is P=1+R A_v^-1 F,
R v=2nabla_(a v_b), F=div-d tr/2, A_v=-Box_vector+2.
Its established identity P(gf)=Bf=gf-Hess G4 f gives the FULL result

    R_H[J[f]]=D_H J[f]/2=-2kappa (gf-Hess G4 f).

The correction is R v with v=kappa dG4 f in the proper complete-H3
Sobolev gauge domain. F(Bf)=0, since F(gf)=-df/2 and
F(Hess G4 f)=-df/2. No boundary-changing vector or physical oscillator
is added. The sourced response is NOT pure gauge: its Einstein tensor
is kappa J[f]. The gauge term only changes the representative.

For any conserved smooth compact T, self-adjointness and proper-gauge
decoupling give the local saturation identities

    <J[f],R_H[T]>=-2kappa <f,tr T>,
    <J[f],D_H J[g]>=-8kappa <f,A3 g>.

Thus the Euclidean same-source quadratic form is negative for nonzero f
and kappa>0. This is a CONTACT equation-of-motion sector, not by itself
a negative-norm physical graviton. If f and g have disjoint supports,
the last pairing is zero, despite the harmonic representative's nonlocal
Hess G4 term. More generally the first identity vanishes if supp f and
supp T are disjoint. Compact support is essential to this simple statement.

## PC2. Reflected-bank test and physical meaning

Let theta be the original Euclidean reflection across the initial slice,
with tensor index pullback, and f supported strictly in one open bank.
Covariance of J under this isometry gives theta^*J[f]=J[theta^*f].
The reflected supports are disjoint, hence

    <theta^*J[f],D_H J[f]>=0,
    <theta^*J[f],D_H T>=0

for conserved compact T supported in the same bank as f. Thus this
sector is null in the reflected conserved-test pairing. Its negative
unreflected Euclidean form is NOT a reflection-positivity counterexample.
This is an exact distributional contact cancellation, not an alternative
state or a claim that D_H is a positive metric covariance.

The gauge-invariant compact observable is
<J[f],h>=-2<f,tr(Eh)>. It vanishes on FREE Einstein solutions, including
charged Brown--Henneaux modes, but on a matter-sourced solution equals
-2kappa<f,tr T>. Quotienting free equation-of-motion null observables
does not erase that interacting constraint attachment or its time-ordering
contacts. Gauge invariance, a proper-gauge representative change, and
free equation-of-motion nullness are three distinct statements here.
No actual preparation tensor is replaced by J[f]; this is a diagnostic
test family, not a new source deformation of the prescribed state.

## PC3. A source-saturated target for canonical reduction

The full inverse already obeys R3/R5 of the harmonic-resolvent review:
D_H=P D_L P^dagger+2kappa R A_v^-2 R^dagger
=4kappa U_TT-2kappa B G3 B^dagger+2kappa R A_v^-2 R^dagger.
For smooth compact tensor sources set
Theta J=B^dagger J=tr J-G4 Hess^dagger J,
d_J=div J. Since R^dagger=-2div, its exact saturation is

    <J_E,D_H J_L>=4kappa <J_E,U_TT J_L>
      -2kappa <Theta J_E,G3 Theta J_L>
      +8kappa <d_E,A_v^-2 d_L>.                         (PC1)

This is a bounded complete-Euclidean-space identity, extended through
the inherited operator domains; the d pairing is interpreted by duality.
It is not a positivity statement. For conserved J, Theta J=tr J and
the vector term vanishes. For J[f], the TT term vanishes too, and PC1
reduces exactly to PC1--2's contact formula, checking its normalization.
Windowing a conserved source instead gives div(wJ)=(dw).J: the original
root, endpoint and lateral distributions must remain in both projected
trace and vector terms. Conservation of the unwindowed cap cannot remove
them. A Euclidean cap BANK can also have such a defect; do not silently
replace it by the complete conserved source in PC1.

This yields a concrete next calculation: perform the action-derived
constraint/gauge/edge Schur reduction at one common regulator and compare
its source-saturated covariance with PC1, retaining original vertex labels.
For K_can=[A B;B^t N], RS4 already proves exactly

    j_E^t K_can^-1 j_L
      =j_eff,E^t A_eff^-1 j_eff,L+j_z,E^t N^-1 j_z,L,
    A_eff=A-BN^-1B^t, j_eff=j_q-BN^-1j_z.              (PC2)

Singular lapse/constraint blocks require constrained reduction, not an
invented N inverse. The concrete missing assertion is equality of this
CANONICAL, replica-selected source map (including its momentum observation
row) to the proposed covariant map for those SAME observables and state.
The charged-mode sum alone supplies neither the last term nor the induced
source j_eff. U_TT is itself a spacetime inverse, not automatically that
charged-mode Wightman sum. PC1 is a calculable target for the reduction,
not an assertion that its scalar/vector terms separately survive the
paper's ordered continued placement. Continue the complete identity with
the original contacts; do not replace Euclidean adjoints by causal ones.

There is a useful uniqueness shortcut AFTER this identification: if the
canonical calculation in the same harmonic gauge, global vacuum filling
and complete-H3 domain gives P0 M_can=2kappa S^-1 K_E, then the inherited
positive auxiliary P0 inverse forces M_can=D_H K_E/2. A homogeneous H2
difference is zero. One need not fit a new RT covariance. Establishing
the correct observable/gauge/integration-cycle Schwinger--Dyson equation
and its domain is the missing hypothesis, not freedom to add arbitrary
vacuum bisolutions. A bare h insertion is not independently gauge invariant;
its physical meaning uses the specified dressing or gauge-fixed canonical
tuple. Momentum requires the action row RS10a and its ordered contacts.

## PC4. What is already settled, and what is not a counterexample

The exact unresolved target is the replica-induced CANONICAL observation
kernel with its configuration AND momentum rows, not another bound for
the auxiliary cap. E11--13 already sew the regulated classical extended
phase space; RS2/RS9/RS10 prescribe the conditional kernel from one fixed
global integral. They do not yet identify that full quantum kernel with
D_H for the actual dressed observations. No extra physical edge state
is licensed. RS9a has +D K_E/2 for K_E=sqrt(2)S(L,L)-P;
the action-source derivative carries the separate minus sign. P occurs once.
E17/RS9 require BOTH configuration and momentum insertions, with the
original -i difference of their normalized generating derivatives.

The actual homogeneous auxiliary cap also is not a free Einstein-mode
field merely because it solves the harmonic wave equation. D16--D19 give
F(M_h)|Sigma=0, nabla_n F(M_h)|Sigma=2kappa n.K_M and its fixed vector
root. The zero-data sourced particular cancels this root only in the
completed sourced field. This actual nonzero constraint is already proved;
it is not an adjustable edge jet or a newly missing local bound. A16's
York fixed-fold value/first-jet result and454's cap derivative are likewise
complete within their declared auxiliary domains.

The E19--21 shear witness changes the right observable algebra at fixed
global state. It does NOT produce a second allowed replica-selected right
algebra. Arbitrary symmetric bisolution additions have not been tested
against the fixed Euclidean vacuum assumptions and are not counterexamples
here. PC2's block freedom illustrates missing information if only charged
covariance is reported; the original action fixes those blocks. Finally,
the compact contact null identity proves neither positivity of the whole
conserved-test sector nor vanishing for the actual noncompact, overlapping
stress/preparation/window sources. The existing two-Einstein contact
E_X E_Y D_E=2kappa E_X delta remains a necessary completed-kernel check.

The ordered-domain result OD9b forbids replacing the original assembled
two-angle source by a standalone midpoint operator on the free reference
vector. OD18 is its separately labelled continuum-control obligation.
It cannot be bypassed by any of the Euclidean identities above. Parent is
handling ordered component assembly; no such assembly is claimed here.

## PC5. Targeted OA2--3 finite normalized Gaussian receipt

Parent ordered-mean assembly read at immutable SHA256
e52f93bb8fc0e927e3f5037080fc58affd8856787314d7b37d060996a77e26af.
ACCEPT OA3--6 as finite labelled-contour identities, with qualifications below;
OA1's domain/propagation claim was not audited in this task.
For the centered conditional scalar Gaussian and the original same-center
squares, conditional Wick gives Cov_phi(Qb,Qc|h)=Cbc(h)^2. The law of
total covariance then proves OA3, including the scalar determinant in the
normalized metric weight. This algebra also holds coefficientwise for a
complex contour Gaussian; positivity of a metric probability measure is
not required. It does not alter D_W or the original ordering labels.

Constants drop out of covariance EXACTLY. With mean h=O(epsilon) and
connected covariance epsilon D_W, the order-epsilon remainder of
Cov(mb,mc) is mb1 D_W mc1; m0*m2, normalization tilt and tadpole terms
cancel at each n, without imposing m0(n)=0 or varying fixed C0.
Higher h moments contribute only higher order under the stated smooth
finite Gaussian expansion. In contrast E_g[Cbc(h)^2] retains the base
covariance times the second metric derivative, the two-linear-row term,
and its tadpole. At finite n that base is C_base,bc(n)=Cbc(n,0), NOT
the frozen normal-ordering reference C0_bc. The frozen parent's notation
there must be read with this correction, also explicitly supplied by parent.

Cbb,1=-<Tbb,h>/sqrt(2) gives mb1=<Kb,h>/2, Kb=-Tbb. Hence the
unmodularized mean coefficient is exactly <Kb,D_W Kc>/4, not twice it.
For a nonsymmetric ordered kernel this means H_b(Y)=int Kb(X)D_W(X,Y)/2,
i.e. D_W^t Kb/2 in ordinary column-operator notation. Writing D_W Kb
is harmless only when its inherited slot convention means this operation;
Euclidean reciprocity cannot swap the slots on a continued word. OA6's
three-term derivative is correct with that convention and all transported
density/frame/cut connections inside the declared derivatives. No physical
cut identification, quantum metric commutation, or continuum projection
is proved by this finite calculation. Crossed/line terms are not cancelled.

## Read receipts and final scope

Checkpoint454 heads and inherited result: local-replica-cap results
f3a982a4c408d146fb02b6b9da7a3388eb171cbd388f75152dcabf8c5598eefa.
Edge review E1--22, transmission, conditional witness and final scope:
512dece9e45230caecaf4a44de338c85b64dbc8561e6895fdfe02ff7abd5bdf8.
AdS3 sewing review equations1--12,15--18 and stated scope:
9008f2fb617af76e99f80e384393e7c0deb9355e98b749fff2869d777c310a44.
Ordered replica domain OD1--3,9--20 and disposition:
267796f685c1fa54798da270652d71a79e22dc75fb2aae07c6689ec2e1ad4f0d.
Actual-prepared inverse D7--19, inherited constraint disposition:
8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377.
Replica-right sewing RS2--4,RS9--12 and final dependency:
9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933.
Harmonic resolvent R1--6 and full-domain normalization:
0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39.
Physical-action half vertex, remaining gate and A16:
cd5994afec17fd4bbffc9494ba2bed3fa39b9c3adaa304855d4c008cc511c9b2.
Original source cut C1--9, with D16--19 correction retained:
adbeea3ca3fa915d903595b35a54fb7b8f8039320019f993b3b65fe9b7c7d478.

Result: the explicit compact constrained null sector and the full source-
saturated canonical-reduction target are established. The actual physical
kernel/dressing equality remains unproved; no alternative state was offered,
no edge parameter fitted, and no whole E/L or entropy claim made.

Operational: fresh guard21:23:04:45%; watcher22390 confirmed live21:23:05.
Core saved21:26:34, within five minutes. Direct guards21:23:26,21:24:18,
21:25:14,21:26:34,21:27:24,21:29:12,21:30:31. Final quota43%.
Maximum own direct-check interval108 seconds rounded upward; no120s lapse.
Watcher22390 repeatedly inspected and stopped21:30:31, exit130 confirmed.
No agents, no other writes, no external search. All derivations used the
read fixed-action identities; no new numerical or algebra test was needed.
