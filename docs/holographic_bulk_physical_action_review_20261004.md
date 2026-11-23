# Physical Action and Mixed-Response Dictionary

October 4, 2026. Completed bounded internal AI audit, not external review.
Only this document is written. No parent numerical scripts, frozen files,
or reports were changed or rerun. The question is the normalization and
operator identification required by the
[physical-kernel gate](holographic_bulk_physical_kernel_next_20261004.md).

Final bounded update: the last section, **Final Analytic Eligibility**,
accepts the specified inverse's LOCAL fixed-fold Cauchy map after the
complete domain proof. Earlier conditional gates below record the audit
sequence; they are not additional unresolved demands once that proof's
stated domain and limit order are used. Physical operator identification
and noncompact prepared pairing remain outside this acceptance.

## Decision

For the actual metric fluctuation h=delta g and canonical real matter,
the vertex is h.T/2, the Euclidean TT covariance is 32piG U, and the
first-order causal mixed interaction leg is

```text
R_ab(X;s) := i <[h_ab(X),Q(s)]>
          = -1/2 integral_(t_X)^s C_h,ab cd(X,Y) K_C^cd(Y;s)
          = -16piG integral_(t_X)^s U_C,ab cd(X,Y) K_C^cd(Y;s),   (1)
K_C=i<[T,Q]>,       C_h=i<[h,h]>.
```

The second equality is CONDITIONAL on C_h=32piG U_C on the actual
operator/source domain. It does not follow merely from TT indices.
At t_X=0 this fixes, without fitting, the coefficient used in the
advanced-oriented York test. That agreement is useful: the previous
normal Ward block has the coefficient required by the canonical action.
It does not establish the kernel equality or a complete physical cut.

The literal printed chain (4.24)-(4.38) does not provide a consistent
translation of all these factors with h=delta g and canonical T. Below
is an explicit dictionary, not a claim that the paper's fully completed
observable is refuted. In particular, its Appendix E is schematic and
does not settle normalization, initial constraints, or metric dressing.

## Action Fixes the Vertex and Inverse

Use signature (-++), radius one, Ric=-2g, and lower-index variations:

```text
S_EH = (16piG)^-1 integral sqrt(-g) (R+2),
S_m  = -1/2 integral sqrt(-g) [(grad phi)^2+m^2 phi^2],
T_ab = partial_a phi partial_b phi
       -g_ab[(grad phi)^2+m^2 phi^2]/2,
E_ab = G_ab-g_ab,               delta S_EH = -(16piG)^-1 <E,h>,
delta S_m = +<T,h>/2.
```

Boundary terms require the declared GHY/counterterm prescription; the
following bulk quadratic identity holds with their variations either
retained or fixed. On a vacuum background,

```text
S_EH^(2) = -<h,E^(1)h>/(32piG),
E^(1)h|TT = Lh/2,             L=-Box-2,
S_TT^(2) = -<h,Lh>/(64piG),
S_int^(1) = +<h,T>/2,
E^(1)h=8piG T,                Lh=16piG P_2 T.                (2)
```

The last equation is the projected equation on the selected TT domain,
not an unrestricted tensor equation. Put h=sqrt(32piG) gamma: then the
quadratic action is -<gamma,L gamma>/2 and the vertex is
sqrt(32piG)<gamma,T>/2. This independently fixes both powers of G.

After Wick rotation, the TT quadratic action is +<h,L_E h>/(64piG).
Consequently L_E U_E=P_2 implies

```text
<h h>_E,TT = 32piG U_E.                                    (3)
```

This is an inverse on a constrained domain, not yet a physical mode
covariance. The archived
[D'Hoker et al. source](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt),
(5.1)-(5.13), separately specifies the York projector, fastest inverse
boundary conditions and the Landau trace sector. Its TT inverse equation
alone does not identify the full metric operator.

Define Euclidean T_E by continuation of the canonical tensor, so that
delta S_m,E=-<h_E,T_E>/2. Expanding exp(-S_E) therefore inserts
+<h_E,T_E>/2. The one-vertex Euclidean mixed leg is

```text
M_E(X;b)=<h(X)Q(b)>_one vertex
       = +1/2 integral_E G_E(X,Y) K_E(Y;b),
K_E=<T_E Q>.                                                (4)
```

If the preparation action is +lambda integral j Q, its metric variation
is -integral j M_E, not +integral j M_E. The source-insertion minus sign
is distinct from the graviton vertex and the causal response sign.
For Q=:OO:/sqrt(2), its two identical real-scalar Wick contractions are
already inside K; they cannot be used again to remove the vertex 1/2.

Tensor Wick rotation must also be respected: with tau=i t,
h_L,ti=i h_E,tau i and h_L,tt=-h_E,tau tau, and likewise for T.
The invariant contraction and contour measure must be continued together.
Multiplying temporal arrays by an unannounced extra i is not a convention
translation. In (1)-(4) the two-bank causal prescription is the one in
the paper's (4.26),(4.28), explicitly i times the commutator.

## Heisenberg Derivation, Including Both Operators

At first order the Legendre transform gives
H_I(t)=-1/2 integral_Sigma N sqrt(gamma) h_ab T^ab, evaluated in free
canonical fields. The first-order velocity correction cancels in the
Legendre transform; derivative matter couplings do not reverse this sign.
Let t_0<=t_X<=s and first assume independent free matter/gravity algebras.
Evolution is O_H=O_0+i integral[H_I,O_0]+... . Thus

```text
delta Q(s) = -i/2 integral_(t_0)^s h_cd(Y)[T^cd(Y),Q_0(s)],
delta h_ab(X) = +i/2 integral_(t_0)^(t_X)
                         [h_ab(X),h_cd(Y)]T^cd(Y).
```

The two contributions to [h_H(X),Q_H(s)] cancel on [t_0,t_X]:

```text
<[h_H(X),Q_H(s)]>_one vertex
 = -i/2 integral_(t_X)^s <[h_ab(X),h_cd(Y)]><[T^cd(Y),Q_0(s)]>
 = +i/2 integral_(t_X)^s C_h,ab cd(X,Y) K_C^cd(Y;s).           (5)
```

Multiplication by i gives (1). This also fixes the sign by response
to an external classical stress: h_ret=+(1/2) C_h,ret*T, consistent
with (2). For X earlier than all vertices, C_h=-C_h,adv, so (1) is the
positive advanced response to K_C. There is no fitted choice of sign.

Equation (5) is the interaction contribution in that specified canonical
algebra. If solving the constraints introduces matter-dependent initial
metric operators, or Q has an order-G gravitational dressing, their
initial mixed commutator/contact contribution must be added. It is not
computed by assuming free sectors commute. Vacuum cap vertices cancel
between the two commutator orderings under the same free factorization:
the zeroth-order operator commutator is zero. This explains the Appendix E
cancellation for this contribution, not an all-orders or dressed-algebra
statement. A Wightman leg, unlike a commutator, retains its cap vertices.

For the placement with Q_E to the left of Q(s), one Euclidean and one
Lorentzian interaction give, with these same definitions,

```text
D_EL = -1/4 integral_E dX integral_0^s dY
                  K_E^ab(X) G_abcd(X,Y) K_C^cd(Y;s).          (6)
```

The coefficient is (+1/2)(-i/2)(1/i)=-1/4. The factorial from expanding
two vertices is canceled by their two placements; there is no further
factor two for this fixed cross placement. This is a convention-fixed
integrand dictionary, NOT an evaluated selected diagram. Other operator
orders require their own continued contractions. The entropy formula's
overall minus and its modular integration have not been applied here.

## Fixed Fold Is Not a Moving Observation

The paper cuts at the original t=0 slice. Extending its displayed
integral with lower limit zero away from that slice defines a fixed-fold
function. The actual two-operator Dyson response has lower limit t_X.
These coincide in value at t_X=0 but not automatically in Cauchy jets.
For f(x,y)=C_h(x,y)K_C(y;s), including the vertex measure, set

```text
F_fixed(x)=integral_0^s f(x,y)dy,
F_move(x)=integral_x^s f(x,y)dy.
At x=0:
F_move=F_fixed,
F_move'=F_fixed'-f(0,0),
F_move''=F_fixed''-2 partial_x f(0,0)-partial_y f(0,0).       (7)
```

These are distributional endpoint formulas, to be regulated before
coincidence. Derivatives are in a fixed coordinate chart at fixed spatial
observation, source, and insertion time; lapse conversion and connection
terms must then be included for normal/covariant derivatives.

For canonical commuting metric coordinates C_h|equal time=0, the first
jets agree. Its normal derivative is not zero: it is fixed by the
canonical momentum bracket, including constraints. For an ordinary
unconstrained oscillator C(x,y)=sin(omega(x-y))/omega, the second-jet
difference is -K_C(0;s). Restoring C_h's 32piG normalization and (1)
gives the local +16piG stress term in the second metric time derivative,
consistent with E^(1)h=8piG T in its dynamical components. This oscillator
check illustrates the endpoint; it does not prove a metric constraint.

For the covariant York TT inverse, even its equal-time contact algebra
must be derived rather than borrowed from unconstrained coordinates.
Do not insert a guessed half-delta or drop (7). The parent should label
which Cauchy data it computes: fixed-fold inverse data, moving-response
data, or a constraint-completed physical metric. They are not synonyms.

## What Matches the Paper and What Does Not

The archived [2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
is the primary input. In its literal notation:

| Equations | Canonical action translation |
| --- | --- |
| (4.24),(4.25) | Printed vertex h.T has no 1/2; canonical h=delta g requires h.T/2 while K=<TQ> is unchanged. |
| (4.26)-(4.28) | Use K_C=i<[T,Q]> and C_h=i<[h,h]>, not raw commutators. |
| (4.30) | The fixed cross-placement integrand in (6) has -1/4 with these physical kernels and this operator order. |
| (4.35),(4.37) | The one-vertex Euclidean mixed function is +1/2 times the displayed convolution. |
| (4.36) | The i-commutator mixed leg is -1/2 times its displayed convolution. |
| (4.38) | As printed this is a raw commutator, unlike (4.28); in the present dictionary it is +i/2 times that convolution. |
| Appendix E | The nested commutators give (5), with h-h on the graviton contraction. Its printed h-T commutator cannot be the free graviton line. |

A rescaling can explain an individual missing vertex factor, but changes
other equations. For example h_paper=h_metric/2 makes the vertex h_paper.T
while G_paper=G_metric/4 and the EH symplectic form in h_paper variables
has four times the metric-variable coefficient. The Einstein equation
for h_paper then has 4piG T, not 8piG T. Alternatively T_paper=T/2 changes
K and its stress interpretation. Neither rescaling alone repairs the
causal i/sign mismatch. The text does not supply the combined translation.
Accordingly the table is a sharply stated normalization obstruction to
LITERAL substitution, not a proof that the intended completed result fails.

There is also a mode-normalization qualification. A real antisymmetric
symplectic form evaluated on f,f* is imaginary, not a real unit norm;
(4.32) cannot literally be the displayed real delta without the appropriate
i and ordering convention. Footnote 8's wedge factor does not supply i.
For a canonical positive-frequency oscillator, choose
Omega(A,B)=A dot B-B dot A: then i Omega(f*,f)=1 and
Omega(W(X,.),C(.,Y))=W(X,Y). A standalone symbolic oscillator calculation
verified this last identity exactly. Thus the cut structure of (4.33)
can be consistent; the displayed normalization requires translation.
The EH current must use the same slice orientation and boundary terms,
not just the reduced oscillator expression. If that physical cut holds,
bilinearity with (4) and (1) gives the -1/4 in (6), so the factors are
internally consistent without an entropy fit.

## Connection to the Local York Result

The [full-window result](holographic_bulk_full_window_results_20261004.md)
and [review](holographic_bulk_full_window_review_20261004.md) prove, on
their common normalizable domain and compact initial observation collars,
(P_C J)_nmu=-tau_A,nmu for J=Theta(T)tau_A. Since E U_C=P_C/2, (1) gives

```text
E[-16piG U_C J]_nmu = -8piG(P_C J)_nmu
                    = +8piG tau_A,nmu.                     (8)
```

This is a successful action/normal-source normalization match. The proof
does not establish P_C J=-tau_A off slice, C_h=32piG U_C as operators,
the metric's canonical Cauchy data, or a uniform prepared-leg integral.
As the [covariance review](holographic_bulk_covariance_review_20261004.md)
explains, the TT inverse and the full Landau metric kernel are different;
the latter has a trace contribution. A vanishing trace contraction at
finite vertices does not prove equality of their initial/contact algebras.

The [gauge/source review](holographic_bulk_gauge_source_review_20261004.md)
also remains operative: the finite sourced symplectic identity retains
both surface charges and both stress contractions. Action normalization
does not justify omitting any of them or settling the later printed
surface sign change. The nonzero prepared RT data must be used.

## Exact Remaining Gate

The parent's immediate metric-data route is a Y-leg TT Stokes identity,
not another projector calculation. Suppress the two observation indices
and let U_cd=U_C,ab cd(X,Y), with Y indices lowered. At a finite regulator,
away from any separately retained distributional contacts,

```text
integral_D sqrt(-g_Y) U^cd H_cd[q_A]
   = integral_(boundary D) dSigma_c U^cd partial_d q_A.       (9)
```

Tracefreeness removes the g_cd q_A term and Y conservation removes the
interior gradient term. With D restricted to z>=epsilon, the directed
radial measure is dSigma_z=-epsilon^-3 dt dx. Therefore that face is

```text
F_B = -epsilon integral dt dx [U_zz partial_z q_A
                              +U_zmu partial^mu q_A],
partial^mu U_muz = U_zz/z-partial_z U_zz,
F_B = integral dt dx (1-epsilon partial_epsilon)(q_A U_zz).
```

The second line uses lower-index conservation and tracefreeness in
g=z^-2(-dt^2+dx^2+dz^2). The third line follows by tangential integration
by parts; tangential edge terms must be retained unless their support
or decay removes them. For the leading q_A=A(t,x)/epsilon this gives

```text
F_B,leading = integral dt dx A [2 U_zz/epsilon-partial_epsilon U_zz]. (10)
```

In particular, U_zz=epsilon B_ab(X;t,x)+o(epsilon) can leave the finite
term integral A B_ab. For a power epsilon^p the bracket multiplies its
coefficient by (2-p)epsilon^(p-1). The derivative of the remainder must
also be controlled; o(epsilon) alone does not control its radial derivative.
Logarithms and causal front distributions need their own test-space
estimates. A Euclidean coefficient at separated points determines neither
its causal discontinuity nor its contact contributions automatically.
The subleading terms in q_A similarly require paired bounds before they
are discarded. This audit establishes (10), not a value of B_ab.

Equation (9) must retain the original initial face, its equal-time U_C
contact, and their observation derivatives, as well as the radial face.
Where kernel coincidence touches that initial face, a common regulated
distribution prescription is required before taking the limit. The
projector-face estimates from the prior batch concern E_X U_C rather than
U_C itself; they do not bound (10) and cannot justify setting it to zero.
Nor does the local normal Ward identity identify this entire metric.

Construct the quadratic EH-plus-matter gauge-fixed/canonically reduced
metric operator on the declared AdS boundary domain, and test whether its
mixed leg equals -16piG U_C J or that expression plus an explicitly derived
constraint, trace, dressing or boundary term. This test must match the
equal-time metric brackets and the first Cauchy derivative, with the lower
limit held fixed or moved exactly as in (7), and retain the full finite
prepared-leg Green/symplectic boundary current. A local normal Ward match
is necessary evidence but is not that operator test. Only after this
dictionary is demonstrated can the selected diagram be compared using
(4)-(6), without a fitted normalization. No full diagram, state-map,
renormalized entropy, novelty or unification result is claimed here.

## Appendix: Local Cauchy Contacts of the Retarded York Inverse

This is a bounded extension requested by the parent. It concerns the
specified mathematical inverse, not a canonically quantized physical TT
covariance. Write

```text
R_2^s = (-Box_tensor-2)^-1_s on tracefree symmetric tensors,
U^s = R_2^s P^s,            U_C=U^ret-U^adv.                 (A1)
```

Here all scalar, vector and tensor inverses have the same reflecting
normalizable boundary prescription and retarded/advanced support. Assume
these inverses exist as causal Green operators and admit their ordinary
local Cauchy problem on compact interior data. This is more information
than fastest Euclidean falloff or a high-frequency symbol. No independent
instantaneous elliptic projector or added homogeneous boundary operator
is included in (A1).

**Reuse, not a new result.** The prior
[join review](holographic_bulk_join_review_20261004.md), its equation (13)
and the later Fourier check (18), already derives the spatial tracefree
jump, zero temporal-source first jets, and the O(t^2) initial join.
Those passages were read directly. The impulse argument below is an
alternative local justification for the stated retarded definition,
not another discovery or a reason to repeat the frozen join computation.

On smooth compact initial tensor tests, away from the
AdS boundary, the causal kernel of (A1) has distributional Cauchy data

```text
U_C|_(Sigma x Sigma) = 0,
n_X.grad_X U_C|_(Sigma x Sigma) = Pi_spTF delta_Sigma,
Pi_spTF,ab cd = gamma_a(c gamma_d)b - gamma_ab gamma_cd/2.   (A2)
```

Both kernel source indices are lowered in this expression and contract
against j^cd. gamma_ab=g_ab+n_a n_b is the spatial metric, and delta_Sigma
is normalized with invariant spatial measure. The derivative is the
future unit normal derivative in X. Pi_spTF projects onto SPATIAL
tracefree tensors; it does not impose spatial divergence freeness. Its
normal rows and columns vanish. No 32piG is attached to the unit inverse.
In a zero-shift time chart, partial_tX equals N_X times the derivative
in (A2), since the undifferentiated kernel vanishes at the slice.

### Proof by Retarded Impulses

Use a Gaussian normal time t with Sigma at t=0 and a parallel normal
frame there. Take J_ab=delta(t) j_ab, where j is smooth, compactly
supported in the interior and spacetime tracefree. Frame labels 0,i
refer to the future normal and two spatial directions. The highest time
derivatives in its divergences are

```text
v_b = div J_b = -j_0b delta'(t) + terms proportional to delta(t),
sigma = div v = j_00 delta''(t)
                         + terms proportional to delta'(t),delta(t).
```

Connections, extrinsic curvature and spatial derivatives change those
lower terms, not the displayed coefficients. The frozen
[York derivation](holographic_bulk_causal_projector_review_20261004.md)
and the full-vector intertwiner give, for either prescription separately,

```text
P^s J = J + 2 nabla_(a (V^s v)_b)
        +1/2 nabla_a nabla_b (G_3^s-G_4^s)sigma
        -1/2 g_ab G_3^s sigma,                              (A3)
V^s=(-Box_vector+2)^-1_s.
```

Unlike the causal difference, the single-prescription formula retains
the identity J. In deriving (A3), Box G_mu=mu G_mu-I; the local inverse
deltas cancel inside Box(G_0-G_3), leaving -3G_3. Thus the same scalar
simplification is valid for retarded inverses, not merely at separated
points. Also G_3^ret-G_4^ret=G_3^ret G_4^ret exactly on the common domain.

For a normally hyperbolic inverse with principal time part +partial_t^2,
the retarded impulse starts as Theta(t)t times its bundle identity.
Consequently V^ret v=-Theta(t)j_0b+terms starting at Theta(t)t.
The scalar double resolvent starts as Theta(t)t^3/6. Acting on sigma
makes its leading term Theta(t)t j_00, whereas G_3^ret sigma has
leading singular part delta(t)j_00. Therefore the complete delta
coefficient in (A3) is

```text
p_ab = j_ab - delta_a0 j_0b - delta_b0 j_0a
              + (delta_a0 delta_b0-g_ab)j_00/2,
p_00=p_0i=0,
p_ij=j_ij-gamma_ij j_00/2
    =j_ij-gamma_ij gamma^kl j_kl/2.                         (A4)
```

The last equality uses tracefreeness of j. A standalone symbolic matrix
check of all six entries gives precisely this projector. There is no
delta-prime remainder: the vector inverse followed by one derivative
and the scalar double inverse followed by two derivatives yield at
most delta for this impulsive input. All remaining terms in P^ret J
are one-sided regular evolutions of compact smooth spatial data.

Applying R_2^ret now gives a field continuous at the initial surface,
with zero initial value and derivative p. Locally it starts as
Theta(t)[t p+O(t^2)] in each fixed compact smooth-test topology. The
advanced construction has the same projector contact and starts as
-Theta(-t)[t p+O(t^2)]. Their difference has (A2), without doubling its
derivative. Thus neither an unknown double-pole term nor a guessed
theta(0) prescription is being omitted. This proof uses local evolution
and the exact same-prescription resolvent identity, rather than an
uncontrolled expansion uniform in spatial frequency.

### Domain and Boundary Limitation

Finite propagation makes this argument independent of reflected fronts
for compact initial supports and a sufficiently short interior time
collar. Causal compositions remain causal. A path that visits the AdS
boundary cannot return instantaneously to a compact interior observation.
This controls the equal-time contacts of (A1) on interior tests even
though its later-time kernel has reflected tails and repeated poles.
It does not establish the analogous result for an inverse with unspecified
nonlocal boundary additions, a distinct Euclidean continuation, or an
instantaneously reduced physical metric operator.

For the parent's actual initial Stokes face, U_C has a source normal
index from dSigma_c U_C^cb partial_b q_A. Both its VALUE and first X
normal derivative vanish at a fixed radial cutoff on compact smooth
data: the former by U_C|Sigma=0 and the latter because Pi_spTF annihilates
that source normal index. No nonzero spatial projector contact survives
this particular contraction. The prior join's O(t^2) behavior is an
independent check. A general initial convolution without that normal
index would instead retain the spatial projector in its first derivative.
The remaining radial face can have nonzero value and derivative, as (10)
allows. None of these statements deletes the join at nonzero time.

The exact remaining gap is the extension to q_A=A/z+... and its
derivatives, with removal of the radial cutoff and differentiation of
the entire original fold. Equation (A2) alone gives no uniform estimate
on that noncompact, boundary-singular pairing and no license to commute
its limit with the initial-time trace or derivative. The parent's exact
Yzz coefficient, its causal distributional continuation (including any
front/contact pieces), and bounds on the remainder are still required.
Only those steps can determine the complete fold metric data from (9).
No claim that the physical h-h covariance equals (A1), or that its
prepared cut is complete, follows from this local contact theorem.

### Conditional Boundary-to-Cauchy Map

The parent supplies the following newly derived GENERIC EUCLIDEAN
coefficient of the complete raw kernel (not only its scalar projector):

```text
Z=c/epsilon+b epsilon,
U_E,ab zz = epsilon B_E,ab + O(epsilon^2 log epsilon),
B_E,ab = (3 c_a c_b-g_ab c^2)/(pi c^5)
       = (2/pi) H_ab[(2c)^-3].                              (A5)
```

This audit has not independently expanded the parent's raw kernel.
The last equality follows directly from nabla_a nabla_b c=g_ab c and
is consistent with its coefficient. The assertion that all earlier
powers cancel is parent-supplied evidence pending its own frozen receipt.
The stated remainder is away from the front c=0, not a distribution norm.

Here is a sufficient, falsifiable distribution gate. Fix a compact
interior observation collar K around the original initial slice and a
compact boundary test support L containing the actual source support.
Use the FULL causal continuation U_C with all branches and contact terms.
For |r|<=1 observation covariant derivatives, require a finite M and a
function eta(epsilon)->0, independent of X in K and f in C_c^infinity(L),
such that

```text
|<nabla_X^r[U_C,zz/epsilon-B_C],f>|
 + |<nabla_X^r[partial_epsilon U_C,zz-B_C],f>|
       <= eta(epsilon) ||f||_(C^M),
B_C = (2/pi) H_X C_boundary,Delta=3.                        (A6)
```

C_boundary is i times the same two-bank difference of (2c)^-3 used
to define q_A, including its null-front delta derivatives. For the
positive-time source and this early observation collar, its smearing
selects the advanced scalar q_A. Derivatives in (A6) require one more
X derivative than the kernel value; because H is second order, the
target scalar distribution involves up to three X derivatives.

In addition, the source expansion q_A=A/epsilon+r_epsilon must hold
in the needed boundary C^M norms with
r_epsilon=O(epsilon(1+|log epsilon|)) and
partial_epsilon r_epsilon=O(1+|log epsilon|), or stronger estimates.
The [source derivation](holographic_bulk_full_window_source_derivation_20261004.md)
provides the route to these differentiated smooth-source estimates.
All tangential edge terms must vanish by actual support, not by declaring
the vertices compact TT. The time-zero radial corner is removable on K
by the same causal collar argument, before using smooth-test bounds.

Under (A6), (10) tends to integral A B_C; the source remainder contributes
O(epsilon^2(1+|log epsilon|)) and hence vanishes, also after one X
derivative. With the ACTUAL boundary coefficient A=-pi j/2,

```text
F_B -> (2/pi) H_X integral A C_boundary = -H_X q_A.          (A7)
```

This sign uses the outward face z=epsilon of z>=epsilon and the causal
kernel with X as its first argument. There is no additional advanced
minus to insert after that convention has fixed q_A. It follows from
the initial-face contacts above and vanishing outer faces that, for
I(X)=integral_D U_C(X,Y):H[q_A](Y),

```text
I|Sigma = -H[q_A]|Sigma,
nabla_n I|Sigma = -nabla_n H[q_A]|Sigma.                    (A8)
```

Multiplying by the canonical fold factor -16piG alpha,
alpha=3/(16pi sqrt(2)), gives Cauchy data of +(3G/sqrt(2))H[q_A].
This is the already known sourced particular metric's Cauchy data,
conditional on (A6) and the kernel definition. It is not an off-slice
identity: the initial-face join starts at O(t^2) and can change second
time derivatives and the subsequent sourced equation. It also does not
identify the physical operator or justify a noncompact prepared pairing.

**Exact missing estimate.** Pointwise large-Z expansion cannot prove
(A6). The layer c=O(epsilon), where Z is finite, is precisely where null
front and reflected-kernel terms can contribute a delta or its derivatives
to the boundary limit while vanishing away from c=0. An acceptable
front-moment calculation must fix every surviving distributional moment
of the COMPLETE tensor combination, bound its moment-subtracted remainder
in the finite test seminorm, and repeat that bound after the radial
derivative and one observation derivative. It must cover the far-front
tail and use the same causal/finite-part prescription as U_C. On K the
boundary null roots are nondegenerate, so front coordinates are locally
available; that fact alone supplies none of the requisite moment bounds.
The parent's planned exact-kernel front analysis is therefore the next
gate. This sidecar does not license (A7)-(A8) from (A5) alone.

### Challenge of the Full-Tensor Front-Moment Route

The parent next supplies two complete coefficient combinations,

```text
F_G=B1+Z^2 B4 = -1/(pi Z^3)+O(log Z/Z^4),
F_P=Z^2 B2+2B3+B4+4ZB5 = 3/(pi Z^5)+O(log Z/Z^6),          (A9)
```

with tensor prefactors epsilon^-2 g_X and epsilon^-4 c_a c_b.
I have not rerun the parent's raw-coefficient series. The following
checks address its claimed conversion into causal distributions.

For earlier observation let C_F=i(F_lower-F_upper), with the boundary
values inherited from the same analytic kernel. A contour deformation
of Z^n F, if its large-circle remainder vanishes and all cuts/poles
are included with their canonical boundary-value extensions, gives

```text
M_n := <C_F,Z^n> = -2pi a_(n+1),
F(Z) ~ sum_k a_k/Z^k.                                      (A10)
```

The sign agrees with i[(Z-i0)^-1-(Z+i0)^-1]=-2pi delta(Z).
The [global review](holographic_bulk_global_review_20261004.md) fixes
the reflected branch and the canonical finite parts, but records the
absence of integer poles as parent-supplied algebra. Thus its provenance
does not independently verify every B combination in (A9). The contour
must include that reflected tail; open-interval front formulas alone
cannot establish (A10). Large-positive-real-Z asymptotics alone likewise
do not control the large circle on the continued sheets.

Subject to these analytic hypotheses, (A9) indeed gives
M_0=M_1=0,M_2=2 for F_G, and M_0=...=M_3=0,M_4=-6 for F_P.
Distributional dilation then gives

```text
epsilon^-3 C_FG(c/epsilon) -> delta''(c),
epsilon^-5 C_FP(c/epsilon) -> -delta''''(c)/4.               (A11)
```

The signs and factorials are correct: the scaled moment expansion has
coefficient (-1)^n M_n/n! multiplying delta^(n). They also agree directly
with i Disc[-1/(pi c^3)]=delta''(c) and
i Disc[3/(pi c^5)]=-delta''''(c)/4. Hence the proposed limiting tensor is
g_ab delta''(c)-c_a c_b delta''''(c)/4, exactly i Disc B_E in (A5).
This checks the coefficient and orientation without fitting the result.

A useful precise remainder lemma is the following. Suppose C_F is a
finite-order distribution on every bounded Z interval, is a smooth tail
for |Z|>R, has tail bounded by const |Z|^(-p-1)(1+log|Z|), and has the
specified moments through p-1, with all lower moments zero. Taylor
subtraction of a smooth compact test at c=0, splitting |Z| at 1/epsilon,
then gives the scaled leading delta^(p-1) with remainder bounded by
O(epsilon[1+|log epsilon|]^2) in a finite test seminorm. The finite-order
endpoint distribution costs finitely many extra test derivatives.
The logarithm squared is a conservative bound: the stated O(log Z/Z^(p+1))
alone does not promise only one logarithm. Either rate vanishes and
is sufficient here. This proves convergence in test norms, not pointwise
convergence. Bounds on the actual causal tail and moment integrals remain
essential hypotheses to verify from the full analytic combinations.

Radial differentiation does not require guessing the derivative of an
o(1) remainder. For a term epsilon^-q C_F(c/epsilon), its exact scaled
Euler derivative uses the distribution -q C_F-Z C_F'. Its moments obey

```text
<-q C_F-Z C_F',Z^n>=(n+1-q) M_n.                           (A12)
```

For n=p-1 and p-q=1 this preserves the leading coefficient. Integration
by parts moves C_F' onto the smooth test, so the same remainder method,
with an extra finite test derivative, controls partial_epsilon U as
required in (A6). Smooth shifts Z=c/epsilon+b epsilon correspond to an
O(epsilon^2) displacement of the front in c. Their Jacobians, prefactors
and differentiated versions must be included, but are uniformly smooth
in the compact collar with nondegenerate null roots. Observation
derivatives can similarly be transferred to tests in front coordinates;
they do not license differentiating a merely pointwise asymptotic series.

For the parent's other raw structures, p-q>=2 is sufficient only after
their lower moments through p-2 are shown to vanish by the SAME contour
argument and their tails/endpoints satisfy the same bounds. A real-axis
decay exponent without those moment cancellations is not sufficient:
a hidden lower moment can produce an unsuppressed delta derivative.
This is the most important completeness check on the terms called
subleading. Once it holds, their U contributions and appropriately
scaled derivatives vanish at least as epsilon^2 times finite logarithms,
and (A6), hence the conditional map (A7)-(A8), follows locally.

Finally, this licenses the defined order of limits: take analytic i0
boundary values at fixed epsilon, then remove epsilon in distribution
test norms. It does NOT license an arbitrary simultaneous limit of a
finite complex-time regulator eta and epsilon. A numerical joint path
needs an additional uniform bound on its bank-regularization error; a
fixed-eta pointwise sample is not that bound. No joint path is necessary
if canonical finite parts are evaluated exactly first. The remaining
bounded gate is therefore the parent's frozen exact-series/contour/tail
verification for ALL raw structures and the finite-seminorm remainder,
not another oscillator calculation. Even success would identify the
specified inverse's local fold Cauchy data, not physical C_h=32piG U_C
or the entire prepared symplectic integral.

### Source Remainder and Implementation Check

The parent supplied an exact rescaled source representation. Put
w=1+u^2, v=sqrt(w), and evaluate j_k=partial_t^k j at
(t+epsilon v,x+epsilon u). Then

```text
epsilon q_A = -pi/8 integral_R du
       [epsilon^2 j_2/w^(3/2)-3epsilon j_1/w^2+3j_0/w^(5/2)]. (A13)
```

This follows from the previously archived future-null-root formula by
b=x+epsilon u. Its uniform remainder argument is valid: expand j_0
to first order, j_1 to zeroth order, and bound j_2 directly. The temporal
linear term from 3j_0 is +3epsilon j_t/w^2, which exactly cancels
-3epsilon j_1/w^2 at zeroth order. The linear spatial term is odd in u
and integrates to zero. Every remaining second-order bound is integrable:
the weights include w^-3/2, v/w^2, |u|/w^2 and (v^2+u^2)/w^(5/2).
Global bounded derivatives of the compact smooth j control the Taylor
remainders even where epsilon |u| is not small. Therefore

```text
integral w^(-5/2) du=4/3,
A=-pi j/2,
q_A-A/epsilon=O(epsilon)                                   (A14)
```

in every fixed finite tangential test seminorm. Applying any fixed
t,x derivatives simply replaces j by those derivatives and repeats the
same argument. No unproved uniform small-u approximation is used.
Taylor expansion to second order with dominated remainders also gives
B=Box_boundary A/4: the j_tt and j_xx integrated coefficients inside
the bracket are -1 and +1, and the cross term is odd. Thus the local
source coefficient agrees with the earlier asymptotic field equation.

For radial derivatives it is preferable to use the exact equation,
not differentiate a big-O assertion. With D=epsilon partial_epsilon,

```text
(D-1)(D+1)q_A=epsilon^2 H_zz[q_A].                         (A15)
```

The already derived H_zz=O(epsilon(1+|log epsilon|)) holds in the same
fixed tangential seminorms. Let r=q_A-A/epsilon=O(epsilon) and
y=(D-1)r. Then (D+1)y=O(epsilon^3(1+|log epsilon|)). Its homogeneous
y=C/epsilon would force an excluded 1/epsilon term in r, so C=0.
Integration gives y=O(epsilon^3(1+|log epsilon|)), hence
r=B epsilon+O(epsilon^3(1+|log epsilon|)) and
partial_epsilon r=B+O(epsilon^2(1+|log epsilon|)). Uniform parameter
bounds follow from the same seminorm estimates in these radial integrals.
This closes the SOURCE-side remainder required by (A6)-(A7), conditional
only on the already archived exact source identity and H_zz estimates.

The new [metric-boundary module](../scripts/holographic_bulk_metric_boundary.py),
[protocol](holographic_bulk_metric_boundary_protocol_20261004.md), and
[focused tests](../tests/test_holographic_bulk_metric_boundary.py) were
read, not executed. The parent reports the tests passing; this sidecar
does not independently certify their execution or an unfinished report.
The inspected implementation checks all ten large-Z family orders,
the two leading families' moments with their complete reflected tails,
and a synthetic full-tensor Gaussian contour pairing with two shifts.
Those are appropriate controls and do not yet test the lower moments
of the remaining eight families. The all-family contour/tail supplement
described above therefore remains the kernel-side gate. The finite
Gaussian pairing is additional evidence, not the uniform test-space
proof or an evaluation of the actual prepared contour.

## Final Analytic Eligibility

The [complete domain protocol](holographic_bulk_metric_domain_protocol_20261004.md),
its [implementation](../scripts/holographic_bulk_metric_domain.py), and
[tests](../tests/test_holographic_bulk_metric_domain.py) were inspected
read-only. **The analytical challenge is passed for the local Cauchy map
of the declared complete covariant TT inverse.** No remaining discrepancy
in the inspected proof or implementation prevents that bounded claim.
This is internal analytical acceptance, not independent numerical replay
or external expert validation.

The new protocol supplies the missing uniform complex-domain control:
sqrt(Z-1)sqrt(Z+1)=Z sqrt(1-Z^-2) on the specified sheets, and acosh Z
splits into log(2Z) plus an analytic power series in Z^-2. On |Z|>=2
the latter and all rational/algebraic factors have uniformly controlled
series; the log's imaginary part is bounded on each bank. Fixed
derivatives preserve polynomial-log remainders. This is sufficient for
the large-circle deformation, including its approach to the negative
axis; it is not a real-axis-only argument.

I also checked the ten-family decomposition against the displayed raw
radial tensor formula. For example the metric term is
epsilon^-2 F_G-4b epsilon^-1 Z B4+4b^2 B4. The c_a c_b term is
epsilon^-4 F_P+b epsilon^-3(-4Z B2-8B5)+4b^2 epsilon^-2 B2.
The c_a b_b+b_a c_b and b_a b_b terms use the remaining listed families,
with occurrences of B2 at still higher epsilon powers. Thus no omitted
raw structure has been promoted to a leading term by this reduction.
The reflected polynomial list agrees with the frozen
[global implementation](../scripts/holographic_bulk_global.py); the new
module combines those polynomials before degree counting and integration.

All endpoint terms are automatically retained by taking the canonical
analytic boundary values of the FULL coefficient functions. In
particular a separate assumption that every integer pole cancels is
NOT necessary for this contour proof: any remaining endpoint pole would
contribute its fixed delta derivative to the same boundary-value moment.
No off-real singularity is introduced by the closed algebraic/logarithmic
functions. This removes the earlier pole-absence qualification for this
route; an arbitrary hand-chosen endpoint extension would still invalidate
it. Including the reflected tail remains necessary.

For the leading families the exact tail powers are at least p+1 and
the surviving moments are the ones in (A11). For each remaining family,
uniform decay and the large-circle argument set all moments through p-2
to zero; its polynomial tail has power at least p. These are precisely
the hypotheses of the Taylor-subtraction argument, including the
logarithmic borderline for the next moment. The Euler derivative (A12)
and differentiated front coordinates supply the radial-scale and first
observation derivative bounds. With the proved source seminorms in
(A13)-(A15), the actual radial Stokes face is therefore -H[q_A] in
compact interior observation collars, with its first derivative.

The initial-face value and first observation jet vanish because that
face carries a source normal index, annihilated by the reused join
contact projector. For a compact observation set this contact is local
and stays away from the radial cutoff once epsilon is small enough.
The full Stokes sign in (9)-(10) and A=-pi j/2 then give, without an
adjustable factor,

```text
J=Theta(T) alpha H[q_A],       alpha=3/(16pi sqrt(2)),
(U_C J)|Sigma = -alpha H[q_A]|Sigma,
nabla_n(U_C J)|Sigma = -alpha nabla_n H[q_A]|Sigma,
(-16piG U_C J, nabla_n[-16piG U_C J])|Sigma
  = (3G/sqrt(2)) (H[q_A], nabla_n H[q_A])|Sigma.             (A16)
```

This is equality of the actual fixed-fold inverse's local Cauchy data,
not only its Einstein normal constraint. It is not equality of the
off-slice fields: the initial join has a generally nonzero second jet.
It does not prove physical C_h=32piG U_C, a homogeneous graviton cut,
uniform control at observation boundaries/horizons, or an integrated
prepared-state entropy contribution. Analytic i0 is taken first, then
radial exhaustion; no arbitrary joint-regulator limit is accepted.

The frozen [boundary report](../data/derived/holographic-bulk-metric-boundary-v1/report.json)
was read and its provenance hashes checked: all seven gates pass, its
maximum complete moment error is 6.75486822924668e-61, and its shifted
Gaussian contours differ by 4.278323003529535e-60 relative. Its finite
epsilon=.005 Gaussian value still differs from the limiting target by
about 1.4 percent. That is a convergence control, not a high-precision
finite-cutoff physical answer.

The [domain report](../data/derived/holographic-bulk-metric-domain-v1/report.json)
is now frozen and has also been read directly. All five gates pass.
Its 26 lower-moment entries cover exactly degrees 0,...,p-2 for ALL ten
families, with no missing or extra index pair; the maximum recorded error
is 7.100510628557136e-61. All source hashes match the inspected files.
The exact series residuals, tail degrees and source majorants agree with
the analytical requirements above. The parent reports fresh replay and
the focused tests passing; neither was rerun by this sidecar. Only the
broader parent regression remains pending. No missing supplement or
unproved distributional-boundary gate remains in this bounded analytic
assessment of (A16). The next scientific gate is physical operator
identification and the finite prepared pairing, not a further condition
on this already accepted LOCAL inverse Cauchy map.

## Read-Only Receipts

Twenty-two input hashes were computed directly. Standalone SymPy checks, not
parent numerics, verified the oscillator cut and the coefficients -1/2,
+i/2 and -1/4 in (1),(5),(6). They are algebra checks, not kernel proofs.
The existing [causal script](../scripts/holographic_bulk_causal.py),
`canonical_controls`, already freezes the -1/2 fold and compares it with
exact coupled-oscillator evolution, for fixed and interacting preparation.
That implementation was read, not rerun; the -1/2 fold is not a new
result of this sidecar. The contribution here is its explicit action and
moving-observation dictionary, with the physical-kernel gate left open.
The older [diagram/source review](holographic_bulk_diagram_source_review_20261001.md)
was also read to check that its already recorded vertex warning was not
mistaken for a solved normalization dictionary.

```text
docs/holographic_bulk_physical_kernel_next_20261004.md
8e4a0cf16be79e6ea04264f4b97af6b64453468f190624e2708b79cfa55afa7c
docs/holographic_bulk_full_window_results_20261004.md
b2d86caec1afa1bb79e4d15d63ee99b0baba63904479ba61310fce8cf89ad0f0
docs/holographic_bulk_full_window_review_20261004.md
6cf28986a91cf73564814cb1915481aa22f8640969a7406a1ea3770293c68269
docs/holographic_bulk_covariance_review_20261004.md
c3ea12f7f083cb5744f345b6ac02d21da1e62806d100b2f61b0fd5a9bac8f235
docs/holographic_bulk_gauge_source_review_20261004.md
34c5ff5e6376dd4c51f10196e24c3bcc483a78f91c7ae867cdda9705e139797f
docs/holographic_bulk_diagram_source_review_20261001.md
6e400aca8b0e0252d9ac24bc280302cad150df88062885e114df0260270d2489
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt
4692cfce252e0cfe204851f2d507a6cc38ac22c1280d1fcc3ae43420412d65de
scripts/holographic_bulk_causal.py
47db6cee68a2c2804463f8f20947290f89bde411d63e5787c23d602eb27ee315
docs/holographic_bulk_causal_projector_review_20261004.md
cac79d8abbdce175511091c4f4819a316d3e5219553252d9abfcdaef952afc46
docs/holographic_bulk_join_review_20261004.md
186229604cd5963af5b107fa7fc9c4d8e0f020502ddf94c61b433d0da7b76124
docs/holographic_bulk_full_window_source_derivation_20261004.md
d8879c3e4ecf3e9ab3af2753748fa4c7067751ff84f1214657c3c4ff81e7dabf
docs/holographic_bulk_global_review_20261004.md
4ab34ada0f71c216a118010f8c55e27f6c2d5e7a942c5ee3b024a642d896fec8
scripts/holographic_bulk_metric_boundary.py
7f3f7604dd41f77f6e35761507205e31f23374a3b57d3b62f46acbbad26074f7
docs/holographic_bulk_metric_boundary_protocol_20261004.md
79af91c3f01c8bf33753e8283efa6e920dc3108359a721156a8a73d00f7551bf
tests/test_holographic_bulk_metric_boundary.py
a2b5896d38be1ecfc599cc88d01492157baa70b4bcec9c0365763ac978081a39
docs/holographic_bulk_metric_domain_protocol_20261004.md
d7282fb5f5ec0a8539b62f55f6df2bf8a1fa5c222cd6d9db774bd0a0053c6f69
scripts/holographic_bulk_metric_domain.py
90ccfa218c276a4ccfae207896f4859fe0367393aa6a0c387cba5172dec2619c
tests/test_holographic_bulk_metric_domain.py
f455375b516130474a420edb77a52a7441006b4e2f9aa55fbcd8b7712aeafc28
data/derived/holographic-bulk-metric-boundary-v1/report.json
e5369fd9576a5b5ce12a934ab8444393fc8691ef1740a7f5aca8166f8f494ad6
scripts/holographic_bulk_global.py
19034253ea13587727cd924b830352ffa661cf606ad6c72829b7a010cd002784
data/derived/holographic-bulk-metric-domain-v1/report.json
20b5035e0ba56268f7d9db0be0f6d6eaeaff7ff0368ff44fb6f86a373111216a
```
