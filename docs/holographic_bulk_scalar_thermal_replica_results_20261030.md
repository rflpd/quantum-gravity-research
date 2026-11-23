# Original scalar source: normalized first-state coefficient and its sign

2026-10-30. Final scoped result. Previous goal turn: PROGRESS on the
scalar matched-root and cone inverse. This batch verifies the original
canonical source transport/normalization and proves a sign for its G0
first-state entropy coefficient. The full order-G objective is ACTIVE,
incomplete, and unchanged. No numerical entropy or new physics is claimed.

## Reused result and what was added

The October28 `holographic_bulk_scalar_replica_sewing_derivative_20261028.md`
ALREADY proves the fixed-background thermal covariance/period derivative
and its original-source admissibility using the optical spectral kernel.
Its parent review accepts that scope. These are inherited inputs, not
rediscovered results. The present batch adds a simple variational infrared
bound, verifies the normalized original-state entropy coefficient and
cone-coordinate source transport, and proves the actual positive-source
sign by a separate positivity-improving kernel argument.

## Original source, spectral bound, and entropy normalization

For a=tan(pi/8), g=tanh(.25)/2, theta_*=2atan(g/a), actual bra angles lie
in[theta_*,pi), and ket angles in(pi,2pi-theta_*]. BOTH ends of each Q_c
stay in its own bank. Thus Delta=|theta1-theta2|<=pi-theta_*; near beta=2pi
the single-source word has three positive transfers. The old out-of-order
four-endpoint/midpoint obstruction is not removed or used here.

Use the actual static scalar operator h=sqrt(A) and original rows
q_c,theta=N_lapse^2 s_c,theta on L2(dmu_h). Their angular L2 norm is
int N_lapse^2 s_c^2 dV, finite by the original Gaussian moments and
int_0^R tau^2 dr. The Euclidean minimal scalar gap gives the useful bound

 ||h^-1 q||^2<=4||q/N_lapse||^2<=4(a/g)^2||q||^2

on these source rows. No spectral gap for A, h^-2 vector domain, or
positive exponential-energy moment is asserted.

The inherited fixed-physical-angle derivative at beta=2pi n is

 dot G(Delta)=-2pi n_B(2pi h)[1+n_B(2pi h)]cosh(h Delta).

Its multiplier is bounded by C h^-2, uniformly over actual angles and
a neighborhood of n=1. The inverse-form estimate and angular Cauchy--
Schwarz therefore justify the original SAME-center source integrations
and differentiation; infrared/UV and source-partition limits converge
in this canonical form. Both banks and the fixed C0 are retained once.

Let C_c(n) be the covariance of that actual single source with period
2pi n, and use OD2's normalized delta rho=-(A_J-rho Tr A_J). At each
faithful canonical regulator,

 partial_lambda log Tr(rho_lambda^n)|0
      =-n/sqrt(2) int dJ(c)[C_c(n)-C_c(1)],
 S_linear=(1/sqrt(2)) int dJ(c) dot C_c(1).

The n equivalent insertions are present before differentiation. Its
derivative multiplies the vanishing normalized covariance difference
at n=1, leaving no extra copy factor. The same fixed C0 cancels, without
resetting normal ordering. This agrees with the entropy first law
-2pi Tr[(A_J-rho Tr A_J)H]. The admitted form limit is the canonical
first-state coefficient, not a claim about arbitrary cutoff sequences
or nonlinear continuum entropy differentiability.

## Actual source transport in fixed cone coordinates

With vartheta=theta_physical/n of period2pi and FC's fixed-L2 inverse,
a single-copy coordinate-density row transforms as
j_n(vartheta)=n j(n vartheta), in the weak density sense. Its half-density
row is j_n/sqrt(n). Consequently

 C_n=(1/n)<j_n,G_n j_n>,
 dot C=-C+<dot j,G j>+<j,G dot j>
                       +2<A_theta^1/2 G j,A_theta^1/2 G j>.

The row derivative is dot j=j+vartheta partial_vartheta j. The actual
gap avoids the periodic seam. The normalization -C and BOTH row
transports are needed to recover the fixed-physical-angle thermal
derivative; its inverse-only positive term is insufficient. The source
copies are already in the preceding normalized replica formula and
must not be inserted into C_n again. Physical-angle coordinates give
the admitted whole form without separately asserting stronger domains
for rough rescaled rows. This is still the FIXED-background scalar cone,
not the smooth gravitational replica saddle or a varying metric source.

## A definite sign for the original preparation

The original tau=-w' is nonnegative: its exponential decreases, and
the quintic collar cutoff has derivative -30t^2(1-t)^2 times a positive
scale. Cap/Gaussian factors and J are nonnegative and nontrivial.
Thus the original q_c,theta are nonnegative. In the inherited optical
unitary chart A=-Delta_D,H2-1/4, whose heat kernel is exp(t/4) times
the positivity-improving Dirichlet heat kernel. The unitary multiplier
is positive, and subordination makes exp(-s h) positivity improving.

For Delta<beta,

 n_B(beta h)[1+n_B(beta h)]cosh(h Delta)
   =sum_(j>=1) j/2 [exp(-(j beta-Delta)h)+exp(-(j beta+Delta)h)].

All semigroup times are positive. Mixed pairings with the actual
nonnegative nonzero rows are strictly positive on nontrivial supports;
the established form bound ensures finiteness and monotone kernel
limits admit the sum and source integrals. Therefore

 dot C_c(1)<0 for a nontrivial original source, and S_linear<0
 for nonzero original positive J and action S_E+lambda Q_J.

Frequencywise negativity ALONE would not prove this two-angle sign.
This separate source/kernel argument does. It fixes neither the local
half-horizon force sign nor any order-G correction, and is not a claim
of novelty relative to the literature or a nonperturbative entropy value.

## Remaining work and receipts

Use this verified canonical source coefficient as a control for its
original region-shape/contact calculation. The existing S6--9 already
give period derivatives of BOTH bulk propagator slots and the direct
normal row; do not derive them again. Their full original metric-test
pairing and source/shape/contact matching need their actual domain and
physical regulator, not a second copy of the canonical period change.
Keep WN5, selected graviton volume PLUS surface, state/reference mapping,
single-real-scalar matter/counterterms and the unfitted full sum open.

Frozen candidate:
fd88e0c8ea3d0abb5fcb30b4ca22c5d045e3a398e4d3d73fe9fd7c1ee1eab5f8.
Independent internal review, including its additional sign proof:
8970bdbe3f0921e1174a08efea16f62deeb338b2d9162e20b9d64f352e1c6282.
Inherited October28 S1--9, read and expressly reused:
ec6103ae92b3355c0f9d185c8f3449a50f748292e01042ad2fdd0c9617962873.
Parent checked the actual collar/cap scripts and the prior domain review.
This is model-assisted internal challenge, not external peer review.

No new numerical campaign or fitted coefficient. Parent direct guards
12:25:52,12:27:22,12:28:43,12:30:32,12:31:22,12:32:10,12:33:22,
12:33:50,12:34:09UTC stayed within120s; maximum109.119s. Reviewer
maximum105.858s also complied. Both reviewers closed; all monitors
stopped, parent96899 exit130 after inspected12:33:34UTC output. Latest
direct12:34:09UTC36% weekly remaining. Reserve30%, stop35% or unknown;
fresh guard before continuation. Provenance is not scientific completion.
