# Weighted actual preparation and auxiliary mean at RT

2026-10-30. Sole new file; no agents. Started10:50:39UTC,47%.
Deadline11:03UTC. FINAL: weighted actual mean endpoint estimate proved.
Keep the original n=2 source, nonzero w_original(0), tau, cells and centers.
The spatial weight below is W_delta, not the original radial profile.

## WM1. Weight geometry in every actual cell

Fix o in the common complete H3 and set W_delta(Y)=cosh(d(o,Y))^delta.
This is smooth, >=1, and |d log W_delta|<=delta. Its normalized covariant
derivatives of every fixed finite order are bounded. In a normalized cell
with target (U,Z), cosh d=((U^2+|Z-Z_o|^2+U_o^2)/(2UU_o)).
The exact Roberts bounds U comparable to r and |Z|<=C(1+|X|), valid
uniformly for0<r<=R on the gapped banks, give
 W_delta(E(r,X))<=C r^-delta(1+|X|^2)^delta.
For each actual fixed target isometry I_j, triangle inequalities give
 cosh d(o,I_jY) comparable to cosh d(o,Y),
with factors bounded by exp(d(o,I_j^-1 o)). Thus the same inequality
holds in each cell with a finite changed constant. This does not reset
the source branch or assert identical target coordinates for the cells.

## WM2. Weighted preparation at the ORIGINAL bottom

EP1--EP4 already prove, after the exact C_h connection cancellation,
 |P_frame(r,X)|<=C r^2 Z_c(X), Z_c in L6/5(dX).
Its proof gives more than membership: outside bounded X, Z_c is a sum
of |f_c| and |partial_X f_c| times L2 endpoint envelopes; on bounded X
it also contains the compact W1,3/2 endpoint moments. For every fixed
polynomial weight p_delta=(1+|X|^2)^delta the SAME construction gives
 p_delta Z_c in L6/5, uniformly over the original compact center set.
Indeed p_delta f_c and p_delta partial_X f_c are uniformly L3; Holder
uses 5/6=1/2+1/3. The compact moment pieces cause no infinity issue.
No weighted scalar endpoint energy is needed for this step.

Consequently
 integral_bottom |W_delta P|^(6/5)dV
 <=C ||p_delta Z_c||_(6/5)^(6/5)
       integral_0^b r^(-3/5-6delta/5)dr < infinity
for EVERY 0<delta<1/3. Bounded multiplicity transfers the estimate to
the pushed tensor, and finite actual cell sums preserve it. The original
bottom weight remains nonzero; no source is cut off to obtain this power.

## WM3. Positive-radius infinity, joins and the exact weighted dual

On r>=b/2 the weight bound is W_delta(E)<=C(1+|X|^2)^delta.
EP5's far coefficient is the pushforward of the ORIGINAL B, which is
f_c times an L2 endpoint envelope on the fixed interval r<=u<=R.
Thus W_delta A and W_delta A0 belong to L2: the extra polynomial times
f_c or its first derivative is bounded, and the geometric comparison and
finite multiplicity are unchanged. No Gaussian bound on the scalar leg
F itself has been inferred. For P_far=div A+A0 the exact product rule is
 W_delta P_far=div(W_delta A)+W_delta A0-(dW_delta) contracted A.
The last term is L2 because |dW_delta|<=delta W_delta. This is an
actual constructed H^-1 bound, retaining the derivative-of-weight term.

The remaining compact regular piece of EP5 is L3/2 and multiplication
by W_delta is bounded there. Derivatives of the critical and label
partitions remain regular compact or positive-radius far terms in the
same classes. Therefore, for the exact compact critical cutoff chi,
 W_delta(1-chi)P in L6/5 + div(L2) + L2 subset H^-1,
for0<delta<1/3. Original radial joins and the flat cap zero extension
produce no new delta; the original tau regularity in EP is sufficient.

All these estimates are uniform over the compact original center set.
The original finite-total-variation center integral is taken AFTER each
same-center two-endpoint estimate; it is not factored into independent
averages. Finite cell isometries use WM1's weight comparability. Fixed C0
has zero derivative. Nothing is inferred from the older n=1 weighted H2
preparation theorem. The COMPLETE compact-singular P is not H^-1.

## WM4. Scalar weighted input and a useful exact gap estimate

In normalized cell coordinates the regular physical forcing is U^(5/2)
times its regular flat density. Its weighted L2 bottom integral has
power U^(2-2delta)dU and is finite for delta<3/2; its plane polynomial
weight is absorbed by the original Gaussian. Compact fold forcing remains
H^-1 after multiplying by W_delta. Thus W_delta mu is H^-1.

For P_phi=-Delta-3/4, q_phi controls H1 and satisfies
q_phi(v,v)>=(1/4)||v||_2^2. With bounded increasing weight truncations
W_N and |d log W_N|<=delta, the exact Agmon identity is
 q_phi(W_N L,W_N L)-||d log W_N W_N L||_2^2
       =<W_delta mu,(W_N/W_delta)W_N L>.
The right multiplier and its first derivative are uniformly bounded.
For delta<1/2 the left side is at least(1-4delta^2)q_phi(W_N L,W_N L).
Uniform duality estimates and passage to the limit give W_delta L in H1.
This argument uses the original proper inverse and no boundary expansion.

## WM5. Weighted stress and the rough metric response

Conjugating P_phi by W_delta changes it only by first- and zero-order
terms with bounded coefficients. The weighted H1 bound and weighted L2
forcing therefore imply weighted H2 by complete elliptic regularity.
Apply this first to the regular-forcing scalar potential. Both its field
and gradient are in weighted L4 (H2 and interpolation). The compact fold
potential has locally bounded field/gradient, and their far decay is
exp(-3d/2). Since volume grows as exp(2d), their weighted L4 norms are
finite for delta<1. Holder with one weighted and one unweighted factor
proves W_delta S(L,L) in L2, including the actual cross-cell terms.
Thus WM3 gives W_delta(1-chi)K in H^-1, for0<delta<1/3.

For P0 the gap is1, so the same Agmon argument applies for delta<1.
The weighted exterior source consequently has a weighted H1 response.
For compact singular source A in H^-s,1<s<2, u=P0^-1 A is only known
globally L2. Choose chi=1 near its support. Then v=(1-chi)u satisfies
 P0 v=[P0,1-chi]u,
whose right side is compact regular L2. The proper L2 solution is unique;
weighted estimates therefore give W_delta v in H2. No weighted inverse
on the rough A was postulated. In particular W_delta M is globally L2,
and is H1 on a uniform seam collar for the actual M=D_H K/2.

On that collar mu=P=0. Nested bounded cutoffs, the scalar and metric
equations, and bounded derivatives of log W_delta bootstrap localized
W_delta L and W_delta M to every finite Sobolev order. Scalar products
are controlled using sufficiently high orders, with one weighted factor.
All normalized-weight drift and cutoff commutators remain. Ordinary
bounded-geometry traces yield W_delta M and W_delta nabla M in L2(RT).
The whole K has NOT become H^-1 at its compact folds.

## WM6. The actual linear area/reference endpoint norm

Let ell be invariant RT arclength from the foot of o. Then
cosh d(o,RT(ell))=cosh d(o,RT) cosh ell. Hence W_delta^-1 is L2(RT)
for every delta>0, and
 ||M||_L1(RT)<=||W_delta M||_L2 ||W_delta^-1||_L2,
with the same bound for the controlled first jet. The tail |ell|>T is
at most C exp(-delta T)||W_delta M||_2; two-field product tails are
at most C exp(-2delta T)||W_delta M1||_2||W_delta M2||_2.
This covers the fixed-background linear area (1/2)int M_ee d ell and
bounded-coefficient linear angle/reference terms. More generally it
covers coefficients bounded by C exp(gamma|ell|) when gamma<delta.
It does not license arbitrary growing endpoint weights or remove the
original vacuum-area subtraction. Take delta=1/4 for a single strict
margin in all the estimates above.

## WM7. The SAME whole-cover heat regulator converges in the weighted trace

Let M_t=exp(-tP0)M, t down to0. Since trace reversal commutes with P0,
this is exactly the response obtained by smoothing the whole source, or
by the corresponding full inverse heat cutoff. No independent cell heat
operator or extra source smoothing is introduced. WM5 gives W_delta M
globally L2, although M need not be globally H1.

Choose nested uniform collar cutoffs eta_1,eta_0, with eta_0=1 on an
open enlargement of supp eta_1 and a positive distance between supp eta_1
and supp(1-eta_0). Both have bounded derivatives of every needed order.
The near part satisfies W_delta eta_0 M in H^k for every finite k.
The conjugated heat family
 T_t=W_delta exp(-tP0)W_delta^-1
is uniformly bounded and strongly continuous on H^k for0<=t<=1.
One proof uses its Laplace-type generator with bounded smooth drift and
potential: commuting up to k covariant derivatives, integrating the
principal term by parts and absorbing lower terms gives
 d/dt ||T_t v||_Hk^2 <= C_k ||T_t v||_Hk^2.
All coefficient derivatives are bounded by WM1 and constant-curvature
bundle geometry. Compact smooth density then proves strong continuity.
Therefore the near part of W_delta eta_1(M_t-M) tends to zero in H^k.

For the far part use the full short-time kernel with its finite geometric
derivatives. The weight ratio is at most exp(delta d(X,Y)); it is absorbed
into the Gaussian. The positive support separation and the Schur bounds
on H3, including its exponential volume growth, give
 ||W_delta eta_1 exp(-tP0)(1-eta_0)M||_Hk
 <=C_k t^-N exp(-c/t)||W_delta M||_2 ->0.
Thus W_delta eta_1(M_t-M)->0 in H^k for every finite k. Taking k>2
and applying the codimension-two trace theorem gives weighted L2
convergence of both RT values and first jets.

WM6 converts this to L1 convergence on the COMPLETE RT line. The
weighted norms stay bounded, so the exp(-delta T) linear endpoint tail
is uniform for sufficiently small t. Consequently any simultaneous
t->0 and T->infinity exhaustion gives the same fixed-mean linear
area/reference integrals; the quadratic mean products obey the analogous
L1 and tail bounds. This does not assert uniformity in an unrelated
finite spatial regulator, Gaussian sample trace, moving embedding, replica
derivative, or analytically continued noncompact-time observation.

## WM8. Exact parent receipt, conclusions and limits

Read parent WM1--WM5 completely at frozen SHA256
101d3193d149e6badb4b9ab7ca5df4f9ed603ae32dfa299ebd0970e13b9d2301.
ACCEPT its weight geometry, Agmon domain, weighted actual preparation,
stress, rough-source cutoff construction, collar bootstrap and RT L1
conclusion. Delta=1/4 satisfies every strict margin. The1/3 threshold is
a sufficient threshold of this preparation-envelope proof, not a proved
sharp obstruction for the actual field at larger weights. WM7 above adds
a proof of convergence for the SAME complete-cover heat regulator and
simultaneous endpoint exhaustion; it is not attributed to the frozen
parent file, which did not claim that extra result.

The actual fixed-background linear mean area and bounded-coefficient
linear joint/reference terms are therefore absolutely integrable with
controlled endpoint tails. The previously established RT5 quadratic
mean products need only unweighted L2 traces; the present weight supplies
a stronger exhaustion bound without changing their coefficients or
adding another joint. Targeted AE1--AE3 and the original RT3--RT5 were
read only for this domain distinction, not as a new independent audit
of all canonical matrix constants or physical continuation.

These are deterministic AUXILIARY fixed-n=2 mean statements. They do
not provide Gaussian sample RT values, a positive metric observable,
the physical BRST/dressed state, moving-face/shape response, all-n or
noninteger continuation, weighted noncompact-time ordered legs, or an
entropy value. A divergent vacuum reference area still requires its
original subtraction. No physical source or reference was changed.

Frozen input receipts:
EP1--EP8, reread fully:
619373997fe5fafb9dfe2a54cfe5ed9e85f8acab4fb679b966326cb7ab786cbe.
EG geometry, inherited accepted full proof and hash rechecked:
07551518b229989f634e9da169183acbaeeabb60b85f5895e7f5eec2fc6e31ef.
ES scalar, inherited accepted proof and hash rechecked:
f44c098decb70efdf6b4ac1c0ab31325cfc0c2337207aa108447a79993902db7.
CR1--CR4, reread fully:
45671e8442ecdb324e5e64067c233a6f55ae137b60dc8b4ccf817b5fa97a90ec.
SG whole-path geometry and rough-seam proof, previously accepted:
0a8a8d90c977bb39729d15cd74aba89cdaf5325b0f9d7b2e20a00d83f66d04cd;
ff2e485423651a3df1ed7f2451457e5b979e001cb1f8c8c4ac4eca50ea29997f.

## Operations

Direct guards UTC:10:50:39.778565,10:51:09.293004,10:52:34.980067,
10:53:09.482340,10:54:08.274967,10:54:41.079003,10:55:11.252731,
10:56:44.178334,10:57:42.912025,10:58:43.074899,10:59:45.263778,
11:00:21.786609. Maximum gap92.925603s; no120s cadence lapse.
Final quota46%, decision continue. Own watcher46959 confirmed live,
repeatedly inspected through10:59:54.364525, and stopped with confirmed
exit130 at11:00:21. Research stopped then, before11:03. No agents,
external literature, numerical tests, source integrations or frozen edits.
Only this owned file was written; no owned process remains.
