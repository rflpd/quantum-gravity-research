# Forward geodesic source at a replica caustic

Independent bounded review,2026-10-30. Only this new file owned; no agents.
Started08:11:41UTC, quota61%; watcher4285 confirmed live. Deadline08:22.
Core result: a fold destroys the inverse-chart L2 source theorem, but does
not destroy the locally finite scalar Gaussian row defined by forward labels.

## CF1. Faithful forward formulation requires no inverse Jacobian

Keep the ORIGINAL labels p=(r,X), weights and fixed C0. Wherever the
normal geodesic initial-value problem exists, let E_g(r,X) be its forward
evaluation. A focal point makes D E_g singular; it need not make E_g or
its dependence on a smooth metric singular. Define the SAME label row
O_g(phi)=sqrt(2pi) integral dr nu_c(X) w(r)
                     partial_r[r^(-1/2)phi(E_g(r,X))].
For smooth test phi, original endpoint integration by parts gives
O_g(phi)=integral a(p) phi(E_g(p))dp,
a(p)=sqrt(2pi) tau(r)r^(-1/2) f_c(X), tau=-w'.
The pushforward mu_g=(E_g)_*(a dp) is defined by this last pairing, with
ALL preimages counted. There is no signed cancellation across a fold and
no permission to use a single inverse branch or divide by a zero Jacobian.
This is a forward continuation of the declared labelled geodesic recipe,
not a new radial profile. It agrees with the old source before caustics.

## CF2. The actual n>1 focal locus on the stated source slab is a fold

Use FG2--3, D=a^2-zeta^2, c=1-n^-2>0,
S=2a^2 c/D^2, k=z^2 a^2 c/|D|^2. At k=1 the pullback metric has
one horizontal null direction and a nonzero radial direction. The
Roberts forward map is smooth there (its positive denominator does not
vanish), with rank2. A smooth null field on the critical surface is
V=(a^2-x^2+y^2)partial_x-2xy partial_y, complex component D.
Direct differentiation gives V log k=4x. Thus Vk!=0 whenever x!=0:
the kernel is transverse to the critical surface, the fold criterion.

There are no x=0 critical points in the ACTUAL slab z<=R=.4<a=tan(pi/8):
at x=0, k=1 requires z=(a^2+y^2)/(a sqrt(c))>a>R.
More generally |D|<=Ra sqrt(c) at a critical point implies
x^2>=a^2-Ra sqrt(c)>=a(a-R)>0. Also z>=2|y|/sqrt(c)>=2g.
Consequently the whole focal locus in each fixed-n source slab is a
compact set of ordinary folds, away from z=0 and x=0.
No cusp classification is needed to rescue this specific local caustic.
The supplied n=2 point has x!=0, hence is a fold if its source weight is
nonzero; the separate actual cap/weight audit is not duplicated here.

## CF3. Fold pushforward: not L2, but finite scalar covariance

In smooth local source/target coordinates an ordinary fold is
E(y1,y2,t)=(y1,y2,t^2). Smooth nonsingular coordinate factors and the
positive interior scalar factors are harmless. For bounded label weight,
rho(y,v)=[a(y,sqrt(v))+a(y,-sqrt(v))]/(2sqrt(v)), v>0.
Thus |rho|<=C v^(-1/2), rho belongs to Lp_loc for every1<=p<2.
If the two leading weights have nonzero sum, rho is NOT L2_loc.
For a positive actual row no cancellation of those two weights occurs.

Choose a compact cutoff around the caustic image. L^(6/5) embeds in H^-1
in three dimensions by the H1->L6 inequality. The proper elliptic scalar
inverse therefore has a finite local quadratic form on this source.
Equivalently its Green singularity is C/|Y-Y'| plus less singular terms;
integrating the two smooth tangential directions first bounds that kernel
integral uniformly in the two normal coordinates. The remaining factors
v^-1/2 and v'^-1/2 are both integrable. Hence the double scalar covariance
integral is absolutely locally finite, including pairs of colliding labels.
The subtraction C0 stays fixed; no new normal ordering at the caustic is
needed merely to define this finite scalar Gaussian row.

## CF4. Fixed-integer global scalar row, with the original bottom and tails

In the normalized Roberts target use the exact Dirichlet covariance
G_phi(Y,Y')=sqrt(U U') G_D(Y,Y'). The appropriate flat source is the
forward measure nu=E_*[sqrt(2pi) tau(z) f_c(X) sqrt(U(E)/z) d3p].
It retains the original nonzero bottom trace; no physical density is
incorrectly extended through z=0. At the interior folds this is just CF3
times a bounded positive smooth factor. On compact regular patches,
including z=0, U/z is smooth positive and the map is a local diffeomorphism.

For each FIXED integer n, the normalized h_n has h_n=zeta+O(1/zeta)
and the Roberts map has DPsi_n=I+O(1/|X|^2) as |X|->infinity, uniformly
for0<=z<=R. These follow from the same convergent infinity expansion
used in FN1, now at fixed n, not from its small-|n-1| injectivity estimate.
Thus the far tail preserves the Gaussian bounds and bounded slab height.
The remaining label set is compact; finitely many fold/regular patches
bound its pushforward by a finite sum of Lp densities. Consequently nu
has a density in L1 intersect Lp for1<p<2, including p=6/5 and3/2.
The Newton bound0<=G_D<=1/(4pi|Y-Y'|) gives finite FULL scalar covariance
for this fixed integer and the stated original scalar rows. Constants
may depend on n and center; compact original center sets give uniformity
in centers. No all-n or noninteger derivative estimate follows.

This uses the explicit smooth forward Roberts map and its full branches,
not a nonexistent inverse-chart formula FN6. It preserves both endpoints,
the original Gaussian/cap factors and C0. The Gaussian random variable O
and its centered quadratic (O^2-C0)/sqrt(2) are then well defined in L2
of the admitted scalar Gaussian. This is not a physical gravity state.
These coordinate estimates apply to the original bank/cell0 in its
normalized target. Other replica cells are finitely many target-isometric
copies, not copies with identical target infinity coordinates. Invariant
covariance preserves each cell's finite norm; covariance Cauchy--Schwarz
controls cross terms and finite sums. No common coordinate Gaussian
envelope across all rotated cells was assumed.

## CF5. A decisive derivative obstruction, but not a divergent mean

For a smooth variation E_epsilon with label weight fixed, put
b(p)=partial_epsilon E_epsilon(p)|0 and j=E_*(a b dp).
Then dot mu=-div j as a distribution. For an ordinary fold, j has at
worst the same v^-1/2 density as mu if b is bounded; its divergence is
one order more singular. A concrete local model is translation of a
nonzero fold density rho(y,v)=chi(y,v)v_+^-1/2 in its normal direction.
The large normal Fourier transform is a nonzero constant times
|xi_v|^-1/2. Therefore partial_v rho has normal Fourier size |xi_v|^1/2,
and its H^-1 norm squared contains integral^infinity dxi_v/xi_v.
It diverges. Localization in the two tangential variables leaves this
logarithmic lower bound unchanged. The derivative is in H^(-1-eta)
for every eta>0, but generally not H^-1.

Hence the forward source curve need NOT be strongly differentiable in
the scalar covariance norm. The formal fixed-field differentiated O
need not be a finite-variance Gaussian observable. A transverse target
translation near the fold is realizable by a smooth compact proper
metric diffeomorphism, with the opposite embedding displacement; it is
not an irrelevant singular deformation. Joint metric/scalar covariance
can cancel this gauge variation, so it does not prove the FULL mean fails.

In fact a scalar-closed first variation is better behaved. Its transport
terms are integral a(p)a(q)[b(p).grad_1+b(q).grad_2]G(Ep,Eq).
On interior compact sets |grad G|<=C/d^2. For fold densities the two
tangential integrations give at worst |log|v-v'||; integrating against
v^-1/2 v'^-1/2 is finite (put v=t^2,v'=s^2). More generally the
L^(3/2) bounds control this kernel bilinear form. Thus smooth bounded
geodesic velocities give an absolutely finite FORMAL first transport
integral. This is not yet a dominated difference-quotient proof.
This absolute bound cannot be used for two differentiated rows, whose
kernel has order d^-3 and the preceding logarithmic obstruction.

## CF6. Exact remaining gate and disposition

Actual differentiability of the closed mean requires uniform control of
the varied forward maps, moving fold charts and differentiated kernels,
or an equivalent uniform-integrability proof for their difference
quotients. Finiteness of the single formal integral does not supply this.
Even after that step, the full preparation dual must satisfy the actual
metric-domain estimate, for example
|integral a(p) delta E[h](p).grad L(Ep)dp|<=C ||h||_(proper metric H1)
with the original contacts, both scalar slots and exhaustion. A bound
using only sup|delta E[h]| or a smooth Ck metric norm does not imply it.
Geodesic metric variation samples derivatives of h along paths; this
review proves no such bound on the rough metric form domain. The full
K=sqrt(2)S(L,L)-P is therefore NOT certified by scalar covariance alone.

ACCEPT the forward-labelled scalar row at fixed integer n with finite
covariance. REJECT a generic strong H^-1 source derivative at a moving
fold. Leave actual closed-mean differentiability and the full metric
source-dual domain OPEN. No Gaussian tail, radial support or cap was
deleted. This does not construct a physical replica state or entropy.

Read Boole's complete focal review at SHA256
1edb745a4ec29a7d9d44f21c65cba887b32c2a12579d81078a2312e41d025d51.
Accept its exact rank2/nonzero-source witness and inverse-chart rejection;
CF2 supplies the additional fold classification. No implementation rerun.
Frozen FG input:f3f33cf4131a89f0a4eb05dae0c3febfe2520ab158923182028be1ce0d7012be.
FN input:3fa403fa688ac516d51322cff5ffde4e0047ea8804b14c93fe3f737d74ab63e0.
Prior SN:57c9dc51a98e0ca245d477296f346d317684ec13f3f4b1513aceb6dc3310e559.

Direct-guard lapses08:12:28--08:14:37 (128.656s) and08:16:02--08:18:17
(135.069s) exceeded120s. The live45s watcher does not cure either lapse.
Physics stopped08:21:54UTC, final direct guard60%. Watcher4285 inspected
through08:21:44 and stopped with confirmed exit130. No agents or other
file edits; two failed patch attempts made no changes and were corrected.
