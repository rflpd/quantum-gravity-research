# A positive endpoint weight for the actual n=2 auxiliary mean

2026-10-30. Parent candidate for independent challenge. Fixed original
source/cells/centers, kappa, radial profile and reference. The purpose is
an actual mean endpoint estimate, not a physical state or entropy theorem.

## WM1. One invariant weight with strict margins

Fix an interior point o and choose
w(Y)=cosh(d(o,Y))^delta, delta=1/4.
All fixed-order geometric derivatives of log w are bounded and
|grad log w|<=delta. Finite actual cell isometries change w by bounded
constant factors. On original supported labels of each normalized cell,
U/r has uniform positive upper/lower bounds and |Z|<=C(1+|X|). Thus
w(E(r,X))<=C r^-delta(1+|X|^2)^delta. This uses the actual forward map,
not a common-coordinate Gaussian envelope for all transformed cells.

For a proper Laplace-type operator with gap lambda0, the truncated-weight
Agmon identity is
Re a(u,w^2 u)=a(wu,wu)-||d log w . wu||_2^2.
Coercivity and delta^2<lambda0 give a weighted H^-1->H1 inverse bound;
use bounded smooth weight truncations before exhaustion. Bounded
derivatives of log w and complete elliptic estimates give weighted
L2->H2 as well. The scalar gap is1/4 and the metric P0 gap is1, so the
chosen delta has a strict margin for both. Trace reversal is parallel.

## WM2. Weighted scalar and stress inputs

The actual scalar forcing consists of compact fold L6/5 plus regular
L2 pieces. Multiplication by w preserves the compact H^-1 piece. In
each normalized cell, the regular physical density is U^(5/2)nu with
bounded height and Gaussian horizontal tails. The weighted squared
bottom volume power is U^(2-2delta), integrable for delta<3/2; all
needed polynomial horizontal moments remain finite. Thus w mu is H^-1
and the actual scalar satisfies w L in H1.

For eta vanishing near all compact caustics and equal to one outside a
compact buffer, the exact cutoff commutator and weighted elliptic
regularity give w eta L in H2. All original scalar ends and cells remain.
This does not make L H2 at a fold.

For the full stress, the regular-forcing potential has weighted H2 by
WM1. Its gradient is in weighted L2 and L6, hence weighted L4. The compact
fold potential has bounded gradient locally; far from its compact source,
the exact scalar Green function and gradient decay as exp(-3d/2).
Its weighted gradient is L4 for delta<1, since volume grows as exp(2d).
The field obeys the same bounds. Holder with one weighted and one
unweighted factor therefore gives w S(L,L) in L2, including finite-cell
cross terms and the original center integrals.

## WM3. Weighted preparation using the ALREADY proved moment envelope

EP1--EP5 give bottom |P_frame(r,X)|<=C r^2 Z(X), with Z in plane L6/5.
The construction of Z is stronger than its bare norm: its noncompact
pieces are the ORIGINAL f_c or its first derivative times plane L2
endpoint-energy functions; its remaining pieces have compact X support
and plane L3/2 control. Therefore (1+|X|^2)^delta Z stays in L6/5 by
Gaussian Holder, uniformly in original centers. No Gaussian decay of L
is being inferred from that of f_c.

Consequently the weighted bottom radial power is
r^(-3/5-6delta/5), which is integrable precisely for delta<1/3.
Our delta=1/4 satisfies this stricter preparation margin. Positive-r
horizontal infinity has the original div A+A0 representation, with
A,A0 in L2 and a Gaussian f_c factor in its endpoint coefficients.
Multiplication by the polynomial upper bound for w preserves those L2
norms; w div A=div(w A)-(grad w) contracted A retains its extra term,
controlled by |grad w|<=delta w. The remaining compact regular pieces
are unchanged. Thus w(1-chi)P is H^-1, with ALL partitions retained.

Combining with WM2 gives w(1-chi)K in H^-1. This is a weighted EXTERIOR
bound; it does not promote the compact singular source to H^-1.

## WM4. Weighted metric collar and deterministic RT traces

Split K=A+R with A compact singular strictly away from the seam collar
and w R in H^-1. The proper inverse of R has weighted H1 by WM1 for
P0. For u=P0^-1 A, use the known global L2 and off-support smoothness.
If chi=1 near supp A is compact, v=(1-chi)u solves
P0 v=[P0,1-chi]u, a compact regular L2 source. The L2 proper solution
is unique, so WM1 yields w v in H2 without postulating a weighted
rough-source inverse. This gives w M in H1 on a uniform seam collar.

There mu=P=0. The weighted scalar commutator and nested collar cutoffs
give w L in every finite localized Sobolev order. Multiplication controls
w K=w sqrt(2)S(L,L) in corresponding smaller collars. Applying the
metric equation P0 M=2kappa S3^-1 K with nested bounded cutoffs then
gives w M in every finite localized Sobolev order. All weight-drift and
cutoff commutator terms are retained; log w has bounded derivatives.

The ordinary trace theorem now applies to w M on each smooth seam plane
and the RT axis. In particular w M and w nabla M have global L2 RT
traces, and higher trace norms as needed. This concerns the actual
deterministic auxiliary mean, not Gaussian sample traces or generic B.

## WM5. Actual linear endpoint integrals and their tails

Parametrize RT by proper arclength ell relative to the foot of o. The
hyperbolic right-triangle identity gives
cosh d(o,RT(ell))=cosh d(o,RT) cosh ell. Hence w^-1 restricted to RT
is in L2 for every delta>0. Cauchy--Schwarz proves

 ||M||_L1(RT) <= ||w M||_L2(RT) ||w^-1||_L2(RT),

and the same for its controlled first derivatives. Truncating at
|ell|<=T has L1 tail bounded by C_delta exp(-delta T)||w M||_L2.
For two weighted L2 traces, their product tail is bounded by
C exp(-2delta T)||w M1||_L2||w M2||_L2.

Thus fixed-background linear area variation (1/2)int_RT h_ee ds and
bounded-coefficient linear reference terms are absolutely integrable on
these mean traces. The original CM7/RT fixed-face quadratic forms require
only their already established unweighted L2 products; the weight adds
a controlled endpoint exhaustion. A vacuum reference area can still be
infinite and requires its ORIGINAL subtraction. This is not a new area
counterterm or the numerical value of any joint or surface contribution.

Moving embeddings, noncompact-time continued legs, physical state/BRST,
the combined canonical edge/joint identification and the actual replica
derivative retain their own requirements. Fixed n=2 estimates do not
supply all-n or noninteger continuation. The complete entropy sum and
independently challenged missing matter are not computed here.

Input scope: final actual exterior EP1--EP8 (619373997fe5fafb9dfe2a54cfe5ed9e85f8acab4fb679b966326cb7ab786cbe),
scalar ES1--ES3 (f44c098decb70efdf6b4ac1c0ab31325cfc0c2337207aa108447a79993902db7),
geometry SG1--SG5 (0a8a8d90c977bb39729d15cd74aba89cdaf5325b0f9d7b2e20a00d83f66d04cd),
collar CR1--CR4 (45671e8442ecdb324e5e64067c233a6f55ae137b60dc8b4ccf817b5fa97a90ec),
rough seam/collar review (ff2e485423651a3df1ed7f2451457e5b979e001cb1f8c8c4ac4eca50ea29997f),
and fixed-face canonical RT1--RT5. No new source parameter or numerical fit.
