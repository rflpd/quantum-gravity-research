# Causal fold: action and horizon review

26 October 2026. Bounded independent review; only this file is owned.
Core saved before the deadline. The compact theorem is reused. Original
source, scalar, minimal stress, fixed C0 and all contour labels remain.

**Core conclusion.** The exact sign sums produce one causal leg per
term, with coefficient +1/(2sqrt(2)) per Wick assignment. The remaining
thermal legs are different ordered functions. Finite propagation does
not by itself eliminate the dangerous horizon null contraction. The
conditional horizon coefficient below retains both endpoint phases;
its value or cancellation for the actual source is not established.

## 1. Exact causal and thermal legs

Use beta=2pi, d=(theta_>-theta_<)/2, r=s-t, and the SAME optical h.
The following expressions start at common cutoffs; thermal legs use
the already proved local kernel limits when the floor is removed.

~~~text
G(r)=sin(rh)/h,
T_B(r;d)=[exp(irh)(1+n_h)exp(-2dh)
                      +exp(-irh)n_h exp(2dh)]/(2h)
        =cosh[(beta/2-2d+ir)h]/[2h sinh(beta h/2)],
T_C(r;d)=[exp(irh)n_h exp(2dh)
                      +exp(-irh)(1+n_h)exp(-2dh)]/(2h)
        =T_B(-r;d).                                      (CA1)
~~~

For real rows T_C and T_B are conjugates on real r, but must not be
interchanged in their ordered slots. If W0(r) is the ordinary thermal
covariance, T_B(r;d)=W0(r+2id), T_C(r;d)=W0(-r+2id), and
G(r)=[W0(r)-W0(-r)]/i. The last factor of i is essential.

~~~text
sum_epsilon epsilon u_epsilon(r;Q)=i G(r)Q,
sum_eta u_eta(r;B_eta(h)Q)=T_B(r;d)Q,
sum_epsilon u_epsilon(r;C_epsilon(h)Q)=T_C(r;d)Q.          (CA2)
~~~

Each optical field is multiplied by N^-1/2 before taking the full
minimal stress. Its vertex jet is J0=-partial_r, and spatial jets
include the derivative of N^-1/2. In particular J0 of the causal
physical field is -N^-1/2 cos(rh)Q. It does not vanish at r=0 although
the field value does. The sign sums apply to these jets as well.

For ONE Wick assignment FA8 becomes exactly

~~~text
F_pair[H]=1/(2sqrt(2)) {
 int ds W_theta_>(s) int_0^s dt
      V_H(t)(G(s-t)Q_A,T_B(s-t;d)Q_B)
 +int ds W_theta_<(s) int_0^s dt
      V_H(t)(T_C(s-t;d)Q_A,G(s-t)Q_B) }.                 (CA3)
~~~

Here V_H=int N sqrt(gamma) H_ab S^ab, with the interaction -1/2
excluded as in FA8. The coefficient is positive because (-i) in FA8
multiplies i in CA2. There is no extra half in G. The second Wick
assignment, original same-c angular square and center measure are
retained once. The external b-cap half vertex and entropy minus remain
in their own ledger. Both W weights retain their actual endpoint angles.
Negative s retains its oriented t interval. This is not the separated
real trunk or a relabelled selected E/L graph.

## 2. Finite propagation after scalar cutoff removal

The actual Q is supported in the common closed optical compact set C
of OS3. On doubled H2, G(r)Q solves the wave equation with principal
speed one, potential -1/4, initial value zero and initial velocity Q.
A localized energy with an added field-square term and Gronwall proves
domain of dependence; approximation gives the same result for compact
L2 velocities. Odd reflection gives the original Dirichlet realization.
Since dist(X,RY)>=dist(X,Y) on the same half-plane, the reflected part
cannot enlarge the ordinary half-plane causal neighbourhood:

~~~text
supp G(r)Q and its jets subset {X:dist_opt(X,C)<=|r|},
||G(r)Q||_2<=|r| ||Q||_2,
||hG(r)Q||_2, ||partial_rG(r)Q||_2 <=||Q||_2.             (CA4)
~~~

This support assertion is used AFTER removing the scalar spectral
cutoffs; sharp finite spectral projectors have nonlocal tails. The cone
can meet the reflecting boundary and is not a compact interior set.
Neither thermal leg is causal. One causal leg suffices to localize each
stress product to CA4. These facts give no global thermal h^-2 norm.

## 3. The exact dangerous null component

The Lorentzian optical chart and regular horizon coordinates obey

~~~text
g=N^2(-dt^2+dv^2)+coth(v)^2 du^2, N=csch(v),
U=-exp[-(t+v)], V=exp(t-v),
g=-4 dU dV/(1+UV)^2+[(1-UV)/(1+UV)]^2 du^2.              (CA5)
~~~

The future horizon is U=0, V>0. Put E0=N^-1 partial_t,
Ev=N^-1 partial_v, Eu=tanh(v) partial_u, E+=E0+Ev, E-=E0-Ev.
Then g(E+,E-)=-2 and

~~~text
E+=-2U/N partial_U, E-=2V/N partial_V,
H_--=4V^2/N^2 H_VV, H_++=4U^2/N^2 H_UU,
H_+-=-4UV/N^2 H_UV.                                     (CA6)
~~~

A regular bounded H_VV therefore allows H_-- of order exp(2t).
Raising the scalar stress indices pairs it with the OPPOSITE null jet:

~~~text
(1/4) H_-- S_++
 =(1/4) H_-- (E+phi)(E+chi)
 =(1+UV)^4 H_VV (partial_U phi)(partial_U chi)/4.          (CA7)
~~~

The mass and trace term cannot cancel this slot: g_++=0. Other tensor
slots still belong to the full action; this is not a scalar replacement
of that action. For a leading outgoing radial profile phi=F(r-v,u),
J0 phi=partial_v phi=-partial_1F. Thus E+phi=-2N^-1 partial_1F,
while E-phi vanishes at leading order. Causality selects no cancellation
of CA7. This is a characteristic test, not an asserted radiation theorem
or computed radiation amplitude for the actual Q.

## 4. What the critical corridor does and does not prove

For s>0 write r=s-t>=0. Finite propagation gives v<=r+constant.
Near t comparable to v comparable to r, a smooth regular metric may
have static-frame size exp(2t), while |W_a(s)| is of order exp(-t-r).
The resulting bound exp(-|t-r|) is not integrable along the diagonal
of the (t,r) quadrant. This shows the proposed scalar absolute norm
estimate is insufficient, not that the physical signed integral diverges.
The null pairing CA7 shows why a claimed automatic null suppression
would also be unsupported.

The two leading W phases are different. As s tends to +infinity,

~~~text
W_theta_>(s)~exp(-s-i theta_>),
W_theta_<(s)~exp(-s-i theta_<).                           (CA8)
~~~
They cannot be dropped before testing the signed horizon coefficient.
The following conditional calculation specifies the missing trace rather
than assuming cancellation from those phases.

## 5. Conditional local horizon coefficient with its exact normalization

Fix compact positive intervals for q=e^(r-v) and V=e^(t-v), and compact
u. Assume the physical fields in CA3 have first-jet radiation limits

~~~text
N^-1/2 G(r)Q_A -> f_A(q,u),
N^-1/2 T_B(r;d)Q_B -> b_B(q,u),
N^-1/2 T_C(r;d)Q_A -> c_A(q,u),
N^-1/2 G(r)Q_B -> f_B(q,u).                             (CA9)
~~~

This requires convergence of q derivatives, bounded transverse and
regular-V derivatives, and control of the remainders in these moving
regions. It is stronger than convergence on a fixed optical compact.
Also assume the metric has a continuous regular-frame trace H_VV(0,V,u)
on this patch. These are explicit hypotheses, not consequences of the
compact-test theorem or an assertion of an actual radiation amplitude.

At fixed s, q=-exp(s)U and hence partial_U f(q)=q f_q/U.
For these leading profiles the exact geometric density factor in CA7 is

~~~text
sqrt(-g) H_VV S^VV dU dV du
 =(1-U^2 V^2)/(2 U^2) H_VV f_eta g_eta dU dV du,
eta=log(q), f_eta=q f_q.                               (CA10)
~~~

Since |dU|=exp(-s)dq and W_a(s)~exp(-s-ia), the leading
fixed-s horizon integral is (1/2)exp(-ia) int H_VV f_q g_q dq dV du.
The original 0<t<s window contains every fixed compact positive (q,V)
patch for large s. Multiplying by the coefficient in CA3 gives, per
Wick assignment, the conditional large-positive-s density

~~~text
L_+(q,V,u)=H_VV(0,V,u)/(4sqrt(2)) *
 [exp(-i theta_>) (partial_q f_A)(partial_q b_B)
  +exp(-i theta_<) (partial_q c_A)(partial_q f_B)].      (CA11)
~~~

This is a LOCAL density: integrating it over all q,V,u requires further
tail bounds. In the variables (v,q_a=V,q_c=q), ds=2dv at fixed q_a,q_c;
thus the coefficient per dv is twice CA11. For the parent's Poincare
frame tensor M and horizon point Y_+(V,u), direct differentiation gives

~~~text
H_VV(0,V,u)=M(Y_+)[k,k]/(cosh(u)+V)^2,
Y_+=a(V,sinh(u),1)/(cosh(u)+V),
k=(cosh(u),-sinh(u),-1).                               (CA12)
~~~

Consequently the parent's CG10 has exactly its displayed unit
geometric coefficient BEFORE CG2's overall coefficient. Its C field
already includes i; replacing C by our real causal G converts that
coefficient to the positive one in CA3/CA11. There is no normalization
correction to CG9--10 under their stated first-jet hypotheses.

Absolute convergence of the ORIGINAL s integral would require the leading
absolute contribution in CA11 to vanish or acquire further s decay,
together with an integrable remainder. Mere finiteness of its q,V,u
integral does not suffice: this density is independent of large s.
A signed contour extension can instead retain an actual paired cancellation
or a specified horizon distribution, with its original contour prescription.
None of those missing conditions is established here. Nonzero
CA11 as a local conditional density is not a demonstrated divergence of
the complete contour response. The negative-s branch has its own past
horizon, W_a(s)~exp(s+ia), original negative fold orientation and tensor
time pullback. No cancellation with it is assumed by reflection alone.

## 6. What the thermal factors can actually cancel

There is no universal POINTWISE cancellation of the two leading terms.
For formal outgoing radiation frequency components with positive p,q,
the ++ coefficient, stripping common wave factors and derivatives, is
proportional to

~~~text
exp(-i theta_>) B_+(q)+exp(-i theta_<) C_+(p),
B_+(q)=(1+n_q)exp(-2dq)>0,
C_+(p)=n_p exp(2dp)>0.                                 (CA13)
~~~

For allowed 0<theta_>-theta_<=2d<pi, the two nonzero phasors have an
angle strictly less than pi and cannot cancel. This is an algebraic
rejection of a purported identity for arbitrary radiation amplitudes,
not a substitute physical source or a nonzero actual-source result.
Products of real source radiation profiles include all signs, their
spatial dependence, and the original angular integration; these could
still cancel after the required integrations.

In particular shifting T_B=W0(r+2id) does not justify rotating its
radiation q contour without a proved analytic strip and endpoint bounds.
Those rotations could move horizon contacts. The exact open quantity is
the original same-c angular/source integral of the bracket in CA11,
paired with the actual b-cap horizon trace, with any required past
horizon and contour contacts retained. Showing that it vanishes, or
identifying its finite distributional value and action/current match,
would be new work. The compact theorem does neither.

## 7. Parent and domain disposition; physical scope

Accept parent CG1--3: its C=iG convention gives exactly CA3. For the
second thermal leg the explicit jet is

~~~text
J0[T_C(r)Q]=-partial_r[T_B(-r)Q]=T_B'(-r)Q,
J0[T_B(r)Q]=-T_B'(r)Q.                                 (CA14)
~~~

Thus writing G_d(-r) does not authorize inserting the same argument
sign into its time jet by eye. Parent CG2 explicitly uses the correct
chain rule. Accept CG4's lapse cancellation: the optical derivative
vector is (-partial_r u, partial_v u+coth(v)u/2,
sech(v)partial_u u), and the minimal mass term leaves m^2 N^2 u_A u_B.
No derivative of H or extra action face is generated.

The separate causal-fold domain review supplies the stronger uniform
causal bound for the ACTUAL compact-support class, using ||h^-1 Q||<infinity,
and the thermal local-energy factor (1+r)^(3/2). Thus parent CG5 may take
P(r)=(1+r)^(3/2). Its faithful order is compact scalar limits first,
causal sign sum second, spatial exhaustion third. It does not justify
moving spatial exhaustion ahead of the scalar cutoffs against a growing
metric. This action review uses that domain input rather than duplicating
its conical-kernel estimate.

Parent CG8 is an actual counterexample to the SUFFICIENT norm, not to
the physical response: a regular Poincare tensor with M_TT=1 in a small
horizon box has the stated exp(2v)/16 component and exp(2v)/4 null
combination on t=v,u=0. Taking r in a fixed-width strip t+c<r<t+c+1
places that point in the causal neighbourhood for sufficiently large
constant c. The positive norm integrand is then bounded below by a
constant for all large t. Hence that norm diverges even for this smooth
spacetime-compact tensor. This auxiliary counterexample is not claimed
to satisfy the actual cap equation or replace its state/source.

For the actual cap, a nonzero regular H_VV trace on an open horizon
patch would similarly defeat this absolute supremum norm. Existing
initial data do not prove the trace vanishes. This statement requires
the local regular evolution/trace, and does not manufacture a uniformly
controlled global horizon field from the initial norm alone.

The primary text 2512.11754v2, equations 4.57--4.65 (local text lines
1935--2000), already retains null-horizon distributions produced by
index boosts despite pointwise decay. The present critical corridor
is consistent with that existing mechanism; CA11 is not identified
with the paper's coefficient or asserted to be new physics. The scalar
modular identity M1 and sourced comparison M8 do not identify the full
metric response; sourced-propagation P9/P14 already retains its extra
observation/source placement. No redundant stationarity shortcut is used.

Both geodesic rows, fixed-C0/reference bookkeeping, transported-order
contacts, and EH/GHY/RT conversion remain in their original ledger.
No selected T2, Res_EL, noncompact-cap convergence/divergence, or full
entropy value is established. The completed output is the exact CA3,
causal support, the null-slot audit, and the conditional local trace
CA11 with an explicit unresolved source-paired cancellation.



## 8. Final input receipt and closeout

The [parent CG1--10](holographic_bulk_causal_fold_argument_20261026.md)
was read in full. The [domain review](holographic_bulk_causal_fold_domain_review_20261026.md)
was read through its completed parent disposition. Accepted scope and
conditional radiation hypotheses are specified above. The old
[compact action review](holographic_bulk_compact_fold_action_review_20261026.md)
was not edited. The local primary paper was read at equations 4.57--4.65;
its horizon argument is not replaced by a new positivity assumption.

Input SHA256 receipts:

~~~text
holographic_bulk_causal_fold_argument_20261026.md
d42eafd505caba3cf472efbd8000b1ad84fa5f16e5c2b8a6397a98f0119a2083
holographic_bulk_causal_fold_domain_review_20261026.md
0d092ce2c904c5eb0c11076eab6fd7effca74c088bc6833ce5b04bf6f71d359b
holographic_bulk_compact_fold_action_review_20261026.md
4ac1fe76fc97d8f68ae0ddb0f632466ab6f5dbeb612416335a2de8662bea7baf
holographic_bulk_integrated_modular_charge_20261025.md
3356acbc9ae757c653b56b06d0b5f4b006b53dfa21bc3c77f83e74c88a047ce1
holographic_bulk_sourced_propagation_placement_review_20261025.md
9d4c38ae3460064e38ceb817a788284fe33de84cb02a6813e3b7c9683f865768
data/derived/holographic-citation-followup-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
~~~

Only this owned review was written. No agents, new source data, numerical
campaign or rerun of frozen checks. Algebra and coordinate identities
were derived analytically. One quota-check gap while composing the core
exceeded the requested two-minute cadence; the next live check was 84%,
well above the 35% stop threshold. This cadence lapse is recorded rather
than treating old telemetry as authorization. The review is complete;
the actual source-paired horizon trace and the full physical goal are not.
The last live meter check at 09:43:09 UTC reported 82% remaining.
