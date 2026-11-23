# Actual tangential preparation regularity at the n=2 fold

2026-10-30. FINAL: actual tangential gate CLOSED on the stated local patch.
Sole owned file; stop09:49 UTC.
No agents. Target: the actual local P6 gate, not a global cut/entropy theorem.

## T1. A route using the ACTUAL weak radial regularity

The old MD1 radial proof gives more than the label C1 alone: the original
quintic collar has tau=-w' in W^(2,infinity) on the positive half-line,
including its unchanged zero extension above R. tau'' has jumps but is
bounded; tau and tau' match at R/2 and R. No tau''' or source smoothing
will be used. On any compact positive-r label set, all actual scalar label
weights (radial factors, heat/cap, smooth Jacobians) are W^(2,infinity),
uniformly in the original compact center set.

The proposed proof is to subtract an EXPLICIT v_+^(3/2) particular scalar
potential near each isolated fold. It will leave a bounded forcing, hence
arbitrarily finite W2,p local regularity for the residual potential. That
regularity can be pulled back through a fold using its Lq,q<2 coarea density;
no unsupported restriction of a generic W2,3/2 function to a caustic is used.

## T2. Actual fold density and its tangential leading amplitude

On an interior fold chart E(y,s)=(y,s^2), absorb smooth volume/coarea
factors in a label amplitude a_c(y,s). Localize with a smooth partition
covering BOTH nearby branches. The exact pushed scalar density is
mu_c(y,v)=[a_c(y,sqrt(v))+a_c(y,-sqrt(v))]/(2sqrt(v)), v>0.
Here a_c is W2,infinity on the compact chart, even if the chart crosses
the original radial joins. Its critical value A_c(y)=a_c(y,0) is
C1,1/W2,infinity tangentially. Taylor with Lipschitz first derivative gives
mu_c=A_c(y)v_+^-1/2+O(v_+^1/2), with a uniformly bounded remainder.
Coordinate changes from this fold coordinate to signed-distance normal
coordinates multiply by smooth factors and preserve this statement,
with a corresponding W2,infinity amplitude A_c on the caustic.

This uses the actual weak second radial derivative, not an inference from
Hölder continuity of FM's B. The critical-image classification prevents
a DISTINCT fold image from passing through this same point. Regular
preimages contribute bounded local source densities; their radial joins
remain W2,infinity in regular coordinates.

## Initial receipt

Read current checkpoint heads; full previous pairing review and critical
image sections C1--6; FM1--4 reread. MD1 exact radial statement reread.
Direct09:33:17.971016 UTC:54%;09:34:43.848598:54%, gap85.877582 s.
Own watcher97063 live09:33:28.070787 and inspected09:34:14.216536:54%.
The completed endpoint-integral proof and exact scope follow below.

## T3. Explicit scalar particular solution resolves the Hessian singularity

Use signed-distance coordinates (y,v) for a target caustic patch, v>0 on
its two-preimage side. The scalar operator is P_phi=-Delta_g-3/4, with
normal principal term -partial_v^2 and smooth remaining coefficients.
After dividing the coordinate density by the smooth volume, T2 gives
the actual forcing mu=A(y)v_+^-1/2+f_bdd, f_bdd bounded locally.
All regular preimages contribute bounded forcing in this same chart.

Set L_sing=-(4/3)chi(y,v) A(y)v_+^(3/2), with chi=1 on a smaller patch.
Since A is W2,infinity, P_phi L_sing=A(y)v_+^-1/2+g_bdd locally.
The normal first-order term is O(sqrt(v)); tangential second derivatives
of A multiply v^(3/2); all are bounded. The first normal derivative of
v_+^(3/2) vanishes at0, so no delta has been inserted or deleted.
Consequently L_reg=L-L_sing solves a smooth elliptic equation with
bounded forcing, and L_reg is W2,p on a smaller compact patch for every
finite p. This follows from local elliptic estimates for the actual
proper scalar potential L, not a new boundary solution. In particular
choose p=4. All terms from the cutoff are retained in g_bdd.

## T4. Pulling the actual gradient through all relevant preimages

Near a critical SOURCE label of E, target signed distance obeys
v(E(y,s))=s^2 b(y,s), b>0 smooth, with tangential target coordinates
smooth. Hence sqrt(v(E))=|s|sqrt(b) is Lipschitz. The explicit formula
for grad L_sing contains A sqrt(v) times a smooth normal vector and
tangential derivatives of A times v^(3/2). Since A is C1,1,
(grad L_sing) composed with E is locally W1,infinity in source labels.
This is the cancellation that generic pullback of an Lp Hessian misses.

For L_reg, smooth approximation and the fold coarea estimate yield
|| (D^j L_reg) composed with E ||_(L^(3/2)(source))
 <=C||D^j L_reg||_(L4(target)), j=1,2.
Indeed the source-volume pushforward is bounded by C v^-1/2 and is in
L^(8/5); Holder uses (3/2)/4+5/8=1. DE is bounded, so the chain rule
passes in W1,3/2. This proves (grad L) composed with E in W1,3/2 across
the CRITICAL label, not just away from it.

At a REGULAR label of E, the usual diffeomorphism change of variables
and L in W2,3/2 give the same statement, even if its target lies on
some OTHER caustic image. This covers grazing/intersection behavior of
individual endpoint paths without assuming all such paths are transverse.
At a critical label, global n=2 critical-image injectivity ensures that
the local critical forcing is the same fold treated in T3, not another
uncontrolled crossing singularity. Finitely many such charts cover any
compact endpoint-label set of interest.

## T5. Global source pieces are retained in the local argument

Fix a small original-label patch X around the witness and the compact
endpoint strip s0(X)<=t<=log R, s0=log r_f. Its image is a compact
interior target set. Preimages of a compact target set inside the original
supported label domain are compact: on cell0 the normalized Roberts map
is asymptotic to identity in horizontal tails, has bounded target height,
and maps r=0 to the target boundary; on any other fixed cell apply its
fixed target isometry first. Thus only finitely many regular/fold charts
are needed for the source seen near this endpoint image, in all cells.
This is a properness statement on compact target sets, not global injectivity.

Near every critical source label of the endpoint strip, the n=2 critical
image theorem isolates its own target fold from all other critical images.
Near regular endpoint labels, any other fold singularity is handled by
T4's regular change of variables. Source support boundaries r=R and
|y|=g are handled by their ORIGINAL zero extensions; tau is W2,infinity
and the cap is smooth/flat there. The radial join R/2 creates no delta.
The bottom r=0 has no preimage in these compact interior target patches;
it is not extended through zero or deleted from the global source.

The full L remains the proper scalar inverse of the COMPLETE source.
Distant regular labels, Gaussian tails and other cells outside a local
target patch enter its local homogeneous solution. Their admitted global
energy/covariance norm controls this term in the local elliptic estimates;
there is no replacement by a compactly supported physical preparation.
CF's bounds and the finite compact original center set give constants
uniform in centers. Finite cell sums are treated in the same way.

## T6. The actual endpoint-integrated B is W1,3/2 on the critical surface

Keep FM's exact expression, including both scalar endpoints:
B(s,X)=sqrt(2) integral_s^T a_t(X) J(t,s;X)^* grad L(E(t,X)) dt,
T=log R, a_t=sqrt(2pi)e^(t/2)tau(e^t)f_c(X).
J is the retarded parallel/sinh Jacobi propagator, NOT an inverse
boundary-label Jacobi matrix. On the compact strip its coefficients and
first derivatives in s,X are bounded and smooth. a_t is C1,1 there.
By T4--5, F(t,X)=grad L(E(t,X)) is W1,3/2 on a slightly enlarged
compact label strip; its continuous representative is already supplied
by the previous Holder estimate.

Set s=s0(X), a smooth function on the critical-label patch. Differentiate
the integral weakly in X. Its lower-endpoint term is ZERO because
J(s0,s0;X)=0. Differentiating the remaining integrand retains derivatives
of a_t, of J through BOTH X and s0(X), and of F. All these are L^(3/2)
on the strip. The upper endpoint T is fixed; tau(R)=0 is retained.
Minkowski/Hölder in the finite t interval gives
||B(s0(.),.)||_(W^(1,3/2)(Xpatch))
 <=C[||F||_(W^(1,3/2)(strip))+||F||_(L^(3/2)(strip))].
One justification avoiding a generic Sobolev trace is to smooth F in its
W1,3/2 norm, use the integral formula, and pass to the limit; the vanishing
Jacobi factor removes the moving-lower-boundary trace term identically.
No pointwise Hessian restriction to a grazing trajectory is assumed.

The critical-label-to-target-caustic map is a smooth local diffeomorphism
by the fold immersion/injectivity result. All coarea/frame factors and
critical T are smooth. Therefore EVERY tangential leading preparation
coefficient C_i(y), with all tensor slots, belongs to W^(1,3/2) on the
isolated target patch. Original center integration preserves this bound.
This differentiates the actual B as a function; it does not alter FM3's
separate rule that its displayed V derivative acts on the scalar leg.

The same integral estimates also give B(s,X) in W1,3/2 on compact FULL
label sets away from r=0: the s derivative differentiates J with no
lower-endpoint term, and the X derivatives are as above. Therefore
REGULAR preimages of the localized metric source push their entire
first-order coefficient into W1,3/2; its divergence is L^(3/2).
They are not omitted just because they produce no coarea fold factor.

## T7. The actual P6 gate closes locally

On a small isolated target patch write the ACTUAL localized metric source
as the normal leading rank-one term plus normal coefficient errors,
tangential leading terms, regular-preimage contributions and scalar stress.
The first is the previous P1--3 source, with its admitted full-kernel
self-pair. The normal errors have the previously proved Lp coefficient
bound for some p>2. T6 now gives
div_y[v_+^-1/2 C_i(y)] in L^(3/2), since both C_i and its weak tangential
derivative are L^(3/2) on the compact surface and v^-1/2 is L^(3/2)
on the finite normal interval. Smooth geometry/connection/cutoff factors
give terms of the same class. Regular-preimage terms and scalar stress
are L^(3/2) as well. All tensor slots and both scalar endpoints remain.

Thus the complete local remainder has the P4 form div A+A0 with A in
Lp,p>2 and A0 in L^(3/2). Applying the ALREADY PROVED P3/P4 theorem
gives a finite full Euclidean harmonic pairing for the actual localized K,
including all its mixed terms, in those coherent regulator classes.
This is not a limit of independently regulated positive trace/tensor
energies. Smooth localization retains its derivative terms, not a
physical edge subtraction. The result concerns compact interior patches
of this isolated n=2 caustic; no global tail/ordered/RT pairing follows.

The convergence topology is exactly P3/P4: leading densities in the
needed Lq,q<2; error coefficients A in an admitted Lp,p>2; tangential
C_i in W1,3/2 (hence their divergences in L3/2), and other A0 in L3/2.
Density approximation in these spaces yields the unique continuous
local bilinear extension. It is mathematical regularization of the same
localized source, not permission to change its radial profile or C0.

No nonzero/sign assertion about FM3 was used. Fixed C0 has no metric
derivative. The theorem neither restores a positive metric H1 dual nor
identifies a physical gravitational state, entropy, replica determinant,
or the complete selected volume-plus-surface contribution.

## Final provenance and operations

Input hashes/read scopes:
- Full previous pairing review P1--7:
  9b8ad7737e73d0b216ad01a3077d401ffcf3421a3330cdc6de10daf44ac548eb.
- Critical-image C1--6 and its full geometric scope:
  1f0535591fce9809585a01022258a7b99903ec33edb1af9bf82e2b94f51df494.
- FM1--4 actual endpoint row and Holder/source estimates:
  989f4c1da7dab01f9f9081cf656414e325cb5194f2312de575e787a59eb652b7.
- CF fixed-integer global scalar source/domain estimates, inherited scope:
  8f296a4a7e1007d7edaa6306243359ce675c5bba006e6bf7b669dd56ca5608b2.
- MD1 original weak radial regularity, reread exactly:
  bd60263ec05888cf90fea54266c77de420159ff82e194ea3db5107766bb8b810.
No code/source changes, tests/campaigns, agents or external literature were
used. The proof uses the original W2,infinity tau, never a C-infinity surrogate.

Direct guards after09:34:43.848598 UTC:
09:37:05.281229(54%), gap141.432631 s, VIOLATION;
09:38:50.618686(54%), gap105.337457 s;
09:41:28.837840(54%), gap158.219154 s, VIOLATION;
09:43:24.222096(53%), gap115.384256 s;
09:45:12.144225(53%), gap107.922129 s.
Both>120 s lapses are explicitly recorded; the live45s watcher does not
cure them. Watcher97063 repeatedly inspected through09:44:59.421898,
all readings continue, none unknown/threshold. Mathematical work complete;
only final direct timestamp, shutdown and hash receipt remain.

Closure receipt: FINAL, complete LOCAL result only. No additional research
was performed during this closing step. The final recoverable direct guard
was 2026-10-30T09:50:21.846358 UTC, 52% remaining, decision continue.
An intervening closing guard and watcher interrupt were issued before
context compaction, but their output was truncated; no exact timestamp
or exit code is claimed for them. Repeating the interrupt at closure
returned "Unknown process id 97063": the owned watcher session is closed.
The recoverable guard-record gap from09:45:12 to09:50:21 is309.702133 s;
the intervening direct check cannot be audited from the retained output,
so compliance throughout that interval is not certified. The two known
active-research cadence violations above remain on record.
Final documentary closure missed the parent-assigned09:49 deadline;
the mathematical result had already been saved before that deadline.
No global full-source pairing, physical cut or entropy completion is
claimed. Global critical-atlas, regular/weighted-tail and mixed-patch
pairings remain a possible later task, not work performed in this batch.
