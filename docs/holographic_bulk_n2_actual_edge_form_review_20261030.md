# Actual mean traces in the fixed-face edge and joint forms

2026-10-30. FINAL; fixed-face mean forms and exact remaining scope recorded.
Sole owned new file. Deadline11:03 UTC; no agents.
Question: which actual fixed-face forms already converge, before asking
for endpoint weights or physical continued-leg identification?

## AE1. The measure and domain that remove a spurious weight requirement

Use the accepted CR1--CR4 actual auxiliary means M_a=D_H K_a/2.
Their localized collar H^m bounds give global unweighted RT value and
first-jet traces. Choose physical arclength ell and the inherited smooth
orthonormal (n,m,e) frame. The six-slot norm below is the positive
component norm, with off-diagonal entries counted twice; it is not a
claim of positive gravitational covariance. Fixed Wick factors and smooth
orthogonal frame changes preserve this norm.

CM7 has already been converted: a0 ds_flat=ds_gamma/(4kappa).
Its physical-frame components require NO further factor of z. On the
developing RT axis ds_gamma=dU/U=d ell; on the interval semicircle this
is the same invariant arclength. Original n=2 axial labels rescale this
by a constant, not an unbounded endpoint weight. RT3--RT5 have constant
frame coefficients relative to this measure.

Consequently actual mean values q_a|RT in L2(d ell) already suffice
for b_E(q_1,q_2), b_L(h_1,h_2), their fixed-face ordered curvatures,
the original fixed-face joint two-form, and the combined RT5 form.
No first derivative is needed by these particular RT densities. This
statement concerns the actual smooth source-induced means, not arbitrary
B=V/V_D interface data or Gaussian samples. RT1/RT2 Wick conversion is
an algebraic component statement; it does not establish analytic ordered
continuation of an actual c-leg.

## AE2. Actual combined edge form and a finite explicit bound

Write q_a for fixed-frame traces and use the inherited orientation once.
The continued fixed-face polynomial, with the original joint included
ONCE, is
 E(q_1,q_2)=1/(4kappa) integral d ell {
 q1_nm(q2_nn+q2_mm+q2_ee)-q2_nm(q1_nn+q1_mm+q1_ee)
                    +2(q1_ne q2_me-q2_ne q1_me)}.
This is exactly RT5/J13, namely Upsilon-B_Sigma+omega_J. It is neither
CM's generating functional B_Sigma nor an added independent corner.

In normalized slots (q_nn,q_mm,q_ee,sqrt(2)q_nm,sqrt(2)q_ne,sqrt(2)q_me),
the antisymmetric matrix has blocks with norms sqrt(3/2) and1. Hence
 |E(q_1,q_2)| <= sqrt(3/2)/(4|kappa|) ||q_1||_L2 ||q_2||_L2.
The no-joint RT3 polynomial has the same bound (one diagonal sign flips).
The separate RT4 joint obeys1/(2sqrt(2)|kappa|) times the same product.
CM's b_E or b_L, evaluated on a mean and a mean variation, also has the
sqrt(3/2)/(4|kappa|) bound. Their integrands are absolutely L1.
The separately retained J8 Upsilon and J11 B_Sigma two-form likewise
have constant frame coefficients and finite L2-times-L2 integrals.
Thus convergence is available before combining them; the combination
must still be Upsilon-B_Sigma+omega_J with the inherited Stokes sign.

## AE3. Euclidean reference: quadratic finite, linear not implied

Keep the ORIGINAL Euclidean corner I_J,E=integral A(theta-pi)/kappa.
For the orthogonal fixed coordinate-face chart, J19 gives the quadratic
coefficient
 I_2(q)=1/kappa integral d ell [q_ne q_me
       +(q_nm/2)(q_nn+q_mm-q_ee)+pi q_ee^2/16].
Every term, including the reference pi q_ee^2/16, is L1 for q in L2.
Its polarized quadratic form and Hessian are continuous on L2 times L2;
the Hessian is twice the associated quadratic polarization. Do not drop
the reference term or confuse the quadratic coefficient with the Hessian.
The fixed-face Lorentzian raw-metric J3 coefficient has the same L2
property, including its nonlinear angle term. Independent area/angle
variations also pair finitely when their two first-order traces are L2.

By contrast the first fixed-embedding area variation is
 delta Area=(1/2) integral q_ee d ell.
The surviving background-angle covector (theta0-pi)delta Area/kappa
needs q_ee in L1, or another justified summation/cancellation prescription.
The linear J9 face covector integral q_nm/(2kappa) has the same issue
if it is retained separately. Unweighted H^m for every finite m does
not imply L1 on the infinite RT line: (1+ell^2)^(-3/8) is a smooth
counterexample to that FUNCTION-SPACE implication, not an actual mean.
The background area itself is infinite before the inherited endpoint
regulator/reference subtraction; this is not a new source divergence.

Apply J20 at the SAME finite endpoint regulator before taking limits:
open union of m sectors restores (m-1)pi Area/kappa; closed smooth disk
restores (m pi-2pi)Area/kappa. For four matched quadrants it is +2pi
Area/kappa, once. It is state dependent through Area, not a constant.
Exact reference/angle cancellation in a specified smooth artificial
union may remove a linear term before exhaustion; then no separate L1
claim is needed for the cancelled expression. An uncancelled physical
area/reference observation still needs its own bound. Fixed-n smooth
sewing does not set a replica variation or entropy surface term to zero.

## AE4. Quantitative convergence and exactly where a weight helps

Let C_E=sqrt(3/2)/(4|kappa|). If q_a^epsilon ->q_a strongly in RT L2,
then
 |E(q1^epsilon,q2^epsilon)-E(q1,q2)|
 <=C_E[||q1^epsilon-q1||_2 ||q2^epsilon||_2
                          +||q1||_2 ||q2^epsilon-q2||_2].
The same two-factor estimate applies to the other fixed-face bilinears
with their corresponding coefficient constants. An endpoint exhaustion
has error at most C_E||1_(|ell|>T)q1||_2||1_(|ell|>T)q2||_2, which tends
to zero without weights. Strong L2 convergence is essential; weak L2
convergence alone does not determine a quadratic limit.

A sufficient EXTRA hypothesis for an uncancelled linear area term is
w q_ee in L2 and w^-1 in L2(RT). For w=cosh(d(o,.))^delta, delta>0,
the RT geodesic identity cosh d(o,Gamma(ell))=cosh d_perp cosh(ell-ell0)
shows w^-1 is square-integrable. Cauchy--Schwarz gives
 |integral_(|ell-ell0|>T) q_ee d ell| <= C_delta exp(-delta T)||w q_ee||_2.
The full linear functional obeys ||w^-1||_2 ||w q_ee||_2; its approximation
error is bounded by ||w^-1||_2 ||w(q_ee^epsilon-q_ee)||_2. Delta=1/4
would suffice IF the complementary weighted-mean argument proves it.
No weighted mean estimate is inferred here from unweighted CR.

If both mean traces have that weight, their quadratic exhaustion error
is O(exp(-2delta T)). This is an optional rate improvement, not a missing
hypothesis for the finite fixed-face bilinear. Polynomial weights whose
inverse is L2 would likewise suffice for the linear functional.

## AE5. Common heat regulator on the fixed actual mean

For the admitted full heat covariance, M_e=exp(-e^2 P0)M for fixed K.
The compact H^-s plus exterior H^-1 decomposition gives M globally L2,
and CR gives eta M in H^k for every finite k on nested seam collars.
Choose eta_1=1 near a smaller eta_0 support. The eta_1 M part converges
strongly in H^k under heat flow. The remaining L2 part is positively
separated from eta_0, so differentiated short-time off-diagonal bounds
make its localized heat contribution tend to zero in H^k. Hence
eta_0(M_e-M)->0 in H^k and the actual RT value/first-jet traces converge
strongly in L2 for k>2. AE4 therefore applies to the fixed-mean FULL heat
prescription, including endpoint exhaustion. This uses no independent
sector heat cutoff and supplies no Gaussian-sample edge trace.

For a different source-approximation scheme, require the same local H^k
response convergence (or directly strong trace convergence). A finite
global indefinite pairing alone is not that assertion. Weighted linear
limits need weighted convergence or an independent uniform-tail argument.

## AE6. Weighted FULL-heat convergence, conditional only on WM's norms

Read WM1--WM5 at candidate hash
101d3193d149e6badb4b9ab7ca5df4f9ed603ae32dfa299ebd0970e13b9d2301.
Its weighted source/resolvent estimates are the complementary review's
task. Assuming its WM4 conclusion, the following regulator consequence
is independently proved here. WM4 also gives w M in global L2: the
compact singular response is locally L2 with bounded w, its cut-off
exterior is weighted H2, and the regular response is weighted H1.

Conjugate the full heat flow by w: T_t=w exp(-tP0)w^-1. Because
|grad log w|<=delta, w(x)/w(y)<=exp(delta d(x,y)). Multiplying the
short-time differentiated heat bounds by this ratio preserves Gaussian
decay after completing the square. All logarithmic weight derivatives
are bounded. Thus T_t is uniformly bounded and strongly continuous on
L2 and each finite H^k for small t. One direct justification on H^k is
the energy estimate for the conjugated uniformly elliptic operator:
its drift and all needed coefficient derivatives are bounded; commuting
covariant derivatives closes the H^k estimate. Smooth compact sections
are dense, giving strong continuity from the uniform bound.

Choose nested seam-collar cutoffs eta_0,eta_1 with eta_1=1 on a uniform
neighborhood of supp eta_0. The localized eta_1 w M belongs to H^k.
The remainder is L2 and separated by positive distance from eta_0.
The weighted Gaussian estimate, including k output derivatives, sends
that remainder to zero in localized H^k as t->0. Consequently
 eta_0 w[exp(-tP0)M-M] ->0 in H^k.
For k>2, the weighted RT value and first-jet traces converge strongly
in L2. This is the same whole-space heat regulator, not a replacement
by independent side or conformal-sector heat flows.

Therefore, WHEN WM4's weighted bounds are accepted, AE4's linear
area/reference limits hold in the common heat regulator. Their joint
heat/exhaustion error is bounded by a constant times the weighted trace
error plus exp(-delta T) times a uniformly bounded weighted trace norm.
Quadratic tails have exp(-2delta T). No order of these two limits changes
the result within these estimates. This proves an actual deterministic
mean regulator statement, not positivity, a random corner observable,
or continuation of the physical ordered c-leg.

## AE7. Moving data and the actual observation pair: specific remaining tests

Unweighted CR first-jet traces already put the right side of the fixed
background Jacobi equation E14 in L2(RT). If the admitted proper/anchored
Jacobi inverse is used, (-D_ell^2+1)^-1 maps this to H2 normal displacement.
Thus not every moving-shape bilinear automatically requires a new weight.
However the full moving-cut form is not obtained by substituting this
displacement into RT5: E14--E18 retain pulled-back fields, frame variations,
moving-region/source terms and anchor data. Tangential displacement gives
the endpoint term integral partial_ell chi_parallel in E15, whose boundary
values need their own prescribed control. Independent nondecaying boost
or frame variations can turn an area-angle pairing into a linear L1 test.
For unbounded coefficients or moving-jet pairings, the actual coefficient
growth and the two input norms must be specified; fixed-face L2 alone is
not a blanket bound on them.

For the selected observation, the original legs are the cap M0 and the
continued open-fold R0, not two interchangeable Euclidean auxiliary means.
In the original half-vertex convention M0=D_W K_E/2 while
R0=-C_D(w_s K_C)/2 with its actual ordered/windowed source. PC3 retains
the source-saturated trace/vector/constraint terms and bank/window Ward
defects. CM8--CM9 retain the action momentum observation i S M and,
when momentum pairs occur, the single A delta-S D S^t contact. Smooth
mean traces neither generate nor remove that contact.

The concrete next comparison is the original sewing eq.(15):
 Delta_ker-Omega_Sigma(delta M,R0)-Omega_Sigma(M0,delta R)
                                      -Omega_Sigma(delta M,delta R),
where Delta_ker=D_EL-Omega_Sigma(M0,R0),
delta M=M_phys-M0 and delta R=R_phys-R0. Retain the exact action-current
conversion and original corner/reference once when selecting Omega.
At the requested O(lambda^2 G) graph order, establish the source-saturated
canonical/constraint observation map and the domain/continuation of THESE
legs, including all terms that contribute at that order. The displayed
cross term cannot be declared higher order without the actual power count.
This is not a demand for an all-orders interacting BRST construction.

If the actual continued RT traces are in L2, AE2 applies directly. A more
singular continued leg needs a proved Sobolev-dual or distributional
pairing with the cap in the original ordering, plus its endpoint bounds;
the present Euclidean mean theorem does not supply that continuation.
Nothing here sets eq.(15) to zero or computes the selected physical
volume-plus-surface value.

## AE8. Verdict and exact read receipts

No extra endpoint weight is required for the actual fixed-face quadratic
canonical edge/current/joint forms. Their global absolute integrability,
explicit RT5 bound and common FULL-heat mean limit follow from CR and
AE1--AE5. Uncancelled linear area/reference terms require L1; AE4 gives
an exact sufficient weighted condition and AE6 proves weighted heat
convergence under the complementary WM weighted-mean norms. The final
mathematical receipt immediately below discharges that interface.
The original J20 reference is retained once, before endpoint limits.
No nine-test algebra rerun, new numerical surface value or sign claim.

Read CR1--CR4 in full and its accepted operator/collar receipt:
45671e8442ecdb324e5e64067c233a6f55ae137b60dc8b4ccf817b5fa97a90ec;
ff2e485423651a3df1ed7f2451457e5b979e001cb1f8c8c4ac4eca50ea29997f.
CM5--CM9, especially the exact CM7/8 edge and contact:
4a4408295d72423a776a4f6878d350d411f1ff9489fa8b0dcadc5684b6f20c1d.
Full RT argument, review and results, respectively:
d60057795de4bb232b6c0207b86f56e5553a33f035217a20dcc06727792d333d;
9ef8e83c40b8218b97a6e1da8211c8dacb83bb3aa2890dbce3ef197f5a0e79f2;
e0b8f514016aa62458edf25d10de3a0d900b672c0b0a8c28e268c888bbd0c6ba.
Join J2--J4,J6--J13,J18--J22 targeted:
cf4f6d50838a685fd1c072cf63ce3b3ac1810953f51e73894eeb4e6c692d8b2f.
Moving edge E14--E18 targeted:
512dece9e45230caecaf4a44de338c85b64dbc8561e6895fdfe02ff7abd5bdf8.
Physical-cut PC3 targeted:
7ca90aded5ac20b3dd24c9a366bf7928ab857461f64857fa2ae4d2ed322e02e6.
Original AdS3 sewing eqs.(13)--(15), with contact context, targeted:
9008f2fb617af76e99f80e384393e7c0deb9355e98b749fff2869d777c310a44.
Read the complementary mathematical WM1--WM8 review in full at
25c8564d0788fe5478677c36bf049d918ea78c262b93097e2f716a653679f7b1.
This is the captured mathematical-version hash before its final operations
append; no claim that it is that review's eventual frozen hash. ACCEPT
the weighted exterior, rough-response cutoff and collar estimates, and
its WM7 weighted whole-heat argument, which agrees with AE6. These supply
the WM interface with delta=1/4. The actual fixed-background linear mean
area/reference integrals and their common-heat/exhaustion limits therefore
follow by composition. This receipt is not an independent rederivation
of every endpoint-preparation estimate in that complementary proof.

## Operations

Direct10:50:39.465601 UTC47%;10:51:24.763845 UTC47%.
Watcher31175 live10:50:40.492566 UTC47%; inspected. No old file edited.
Further direct guards (UTC):10:52:33.248953(47%),10:52:45.702822(47%),
10:53:43.991899(47%),10:54:44.792706(47%),10:55:17.528762(46%),
10:56:21.819046(46%),10:57:10.455353(46%),10:58:05.107756(46%),
10:59:35.639046(46%),10:59:52.482885(46%).
Maximum gap so far90.531290 s; no120 s lapse. One orchestration syntax
error executed no commands and changed no files; the corrected call ran.
No old algebra tests, new scripts, agents or external literature used.
Closing direct11:00:32.261154 UTC46%, gap39.778269 s;
final11:00:48.040543 UTC45%, gap15.779389 s. Maximum direct interval
90.531290 s; every interval<=120 s. Watcher31175 repeatedly inspected
through11:00:39.917037, then stopped11:00:48 with confirmed exit130.
No threshold/unknown occurred. Research and owned processes stopped
before11:03. Only this new review was written; no frozen file changed.
Final hash is reported separately; no further edits after that receipt.
