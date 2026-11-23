# Actual single-source thermal replica derivative

2026-10-30. FINAL SCOPED REVIEW. Sole owned file; no agents.
Deadline12:33UTC. Canonical single-source coefficient accepted.
Start12:27:36.293358UTC37%; watcher88005 confirmed live and inspected.

## TR1. Positive single-source word and exact multiplier

OD1--7 fixes q_c,theta=N_lapse^2 s_c and O_c=int dtheta Phi(q_c,theta)
on H=L2(dmu_h), h=sqrt(A). Each original Q_c has BOTH endpoints in its
own bank, not one in each bank. For a=tan(pi/8), source gap g>0,
theta*=2atan(g/a): bra theta in[theta*,pi), ket theta in(pi,2pi-theta*].
This follows from cot(theta)=(a^2-x^2-y^2-r^2)/(2ay) on the bra and
reflection on the ket. Thus Delta<=pi-theta*, and the THREE lengths
beta-theta_>, theta_>-theta_<, theta_< remain nonnegative near beta=2pi.
Normal-path points keep the same bank and0<r'<=R. No midpoint operator
or four-endpoint rearrangement is used; OW5's single insertion is kept.

The ordered free thermal covariance is
 G_beta(Delta)=exp(-h Delta)/(2h)+n_B(beta h)cosh(h Delta)/h.
For beta=2pi n, ORIGINAL physical angles and spatial/source labels fixed,
 dot G=-2pi n_B(2pi h)(1+n_B(2pi h))cosh(h Delta).          (TR1)
The equal-angle boundary Delta=0 is harmless for this derivative. The
same-bank margin gives exponential UV decay uniformly near n=1, without
granting the actual fixed-angle rows any positive exponential moment.
At h->0 the multiplier is -1/(2pi h^2)+O(1); its magnitude is bounded
by C h^-2 over the whole spectrum and allowed angles/periods. Every
prescribed finite period derivative has the same infrared order and
uniform ultraviolet damping. This strengthens no failed midpoint domain.

## TR2. Infrared form bound for the actual rows

For a static scalar u, the complete Euclidean minimal form gap K_phi>=1/4
implies <u,A u>_h >=(1/4)||N_lapse u||_h^2. The source functional obeys
 |<q,u>_h|<=||q/N_lapse||_h ||N_lapse u||_h.
The variational inverse-form bound consequently gives
 ||h^-1 q||_h^2<=4||q/N_lapse||_h^2
                  <=4(a/g)^2||q||_h^2,                 (TR2)
because every actual row has N_lapse>=g/a on its support. This is a
source-dependent inverse-form bound, not a spectral gap for A and not
membership in D(h^-2). It needs no positivity of mixed angular kernels.

For any two actual rows, factor the derivative through h^-1 on both
sides and use ||h^2 dot G||<=C. This proves an absolute mixed-form bound
by C||q_theta1||_h ||q_theta2||_h. The original angular norm satisfies
 int dtheta ||q_theta||_h^2=int N_lapse^2 s_c^2 dV<infinity.
Indeed N_lapse^2 is a polynomial in(x,y,r) divided by4a^2 r^2, while
s_c^2 dV is proportional to r^2 tau(r)^2 f_c^2 dr dx dy. Gaussian
moments and int_0^R tau^2 dr are finite. Hence angular Cauchy--Schwarz
and the finite original center measure justify differentiation under
the SAME-center double angular integral. Spectral infrared/UV and
source partitions converge in this form. No stronger radial regularity,
source smoothing or scalar positivity assumption has been substituted.

## TR3. Original replica copies and the entropy coefficient

At a faithful common finite canonical regulator write delta rho=-X as
in OD2, including its normalization subtraction. Cyclicity of the
WHOLE single insertion gives
 partial_lambda log Tr(rho_lambda^n)|0
 =-n int dJ(c)[C_c(n)-C_c(1)]/sqrt(2),                  (TR3)
where C_c(n) uses the ORIGINAL physical endpoint angles and period2pi n.
The n copies are not dropped: differentiating the power produces n
equal cyclic single-insertion terms. There is no crossed word here.
The same fixed C0 appears in both normalized expectations and cancels
from their difference; it has not been reset to C_c(n). Therefore

 partial_lambda S|0=(1/sqrt(2)) int dJ(c) dot C_c(1).    (TR4)

The sign is PLUS: S=-partial_n log Tr rho^n at1 and the action is
+lambda Q. The derivative of the prefactor n multiplies C_c(1)-C_c(1)
and vanishes, so there is no extra multiplicity at n=1. Equivalently,
dot C inserts -2pi times the connected angular Hamiltonian and TR4
equals the finite first-law Tr(delta rho K0), with K0=-log rho0.
The source form convergence TR2 gives the continuum limit of this
single-source coefficient in the specified canonical thermal realization.
It is not a claim that an arbitrary old cutoff approximates that limit.

## TR4. Fixed cone coordinates MUST transport the row

Let vartheta=theta_physical/n have period2pi, and use FC's fixed dV_1
Hilbert space. If j_n is the coordinate-density source relative to that
fixed reference measure, its half-density row is j_n/sqrt(n). Hence

 C_n=(1/n)<j_n,G_n j_n>,
 dot C=-C+<dot j,G j>+<j,G dot j>
                     +2<A_theta^1/2 G j,A_theta^1/2 G j>. (TR5)

For the SAME single-copy source at fixed physical angles,
j_n(vartheta)=n j(n vartheta); thus dot j=j+vartheta partial_vartheta j
in the weak density sense. The original gap keeps its endpoints off
the periodic seam. Both endpoint transports in TR5 are essential; the
inverse-only positive form is not TR1. Physical-angle coordinates avoid
separately differentiating rough fixed-chart rows, but do not omit this
transport. The -C term comes from dV_n=n dV_1 and is retained exactly
once. Additional geodesic/metric transport belongs to a DIFFERENT family
unless it is proved to be the prescribed canonical replica variation.
TR3 already accounts for replica copies; inserting n again into C_n
would double count them. The full smooth gravitational saddle is not
identified with this fixed-background scalar cone.

## Scope

ACCEPT the actual single-Q period derivative and canonical first-state
coefficient in the specified thermal/positive-word realization. No
standalone midpoint vector, original crossed channel, gravitational
kernel, mixed shape derivative or full entropy sum is thereby closed.
The prior S1--S4 thermal formula is inherited; the simple variational
infrared bound and explicit normalized-copy/cone bookkeeping provide
the targeted verification here. No sign for the integrated covariance
derivative is inferred from its frequencywise negative multiplier.

## TR5. Separate positivity argument for this original positive source

The original tau=-w' is nonnegative: both its exponential and quintic
cutoff decrease, the latter's derivative being -30t^2(1-t)^2 times its
positive scale. Original cap/Gaussian rows and J are nonnegative and
nontrivial. In the optical unitary chart A=-Delta_D,H2-1/4, so its heat
kernel is exp(t/4) times the positive Dirichlet heat kernel. Connectedness
and the maximum principle make this positivity improving in the interior.
Subordination then makes exp(-s h), s>0, positivity improving as well;
the optical unitary multiplier is positive and preserves these signs.

For Delta<beta,
 n_B(beta h)(1+n_B(beta h))cosh(h Delta)
 =sum_(j>=1) (j/2)[exp(-(j beta-Delta)h)+exp(-(j beta+Delta)h)].
Every time is positive. Against nonnegative nonzero original rows every
summand is nonnegative, with a strictly positive first summand wherever
both rows are nonzero. TR2 supplies finiteness; monotone kernel/form
limits justify the series and source integrations. Therefore dot C_c<0
for a nontrivial original source, and S_linear<0 for nonzero positive J.
This additional KERNEL argument, not spectral negativity alone, supplies
the sign. It concerns only the action+lambda Q canonical first-state G0
coefficient; it fixes no half-horizon force sign or full order-G entropy.

## Exact read receipts

Read and ACCEPT parent TR1--5 at frozen SHA256
fd88e0c8ea3d0abb5fcb30b4ca22c5d045e3a398e4d3d73fe9fd7c1ee1eab5f8,
with the scope above and separate TR5 sign result. No frozen edit.
OD1--7 and actual-source domain context:
267796f685c1fa54798da270652d71a79e22dc75fb2aae07c6689ec2e1ad4f0d.
OW1--5 and finite source-copy normalization:
e7678ca07d8e5b57b7b117a2da9697b828556af469f6f12842a8390f8ed1091d.
FC1--3 form/density comparison:
8f3bf3d4aaa3e66b8f896ade01147f7c64ed887094db4588ee77e73840f8be5f.
Prior fixed-background S1--S8 period/source formulas:
ec6103ae92b3355c0f9d185c8f3449a50f748292e01042ad2fdd0c9617962873.
No agents, numerical campaign, new literature or other-file edits.

Direct guards UTC:12:27:36.293358,12:28:06.500561,12:29:52.358239,
12:31:09.179547,12:31:17.262729,12:32:40.007805; all37%, continue.
Maximum interval105.857678s: mandatory120s cadence met;45s target missed.
Watcher88005 inspected repeatedly, last report12:32:13.526756UTC37%,
stopped with confirmed exit130 before12:33. Mathematical work complete;
this scoped review is now frozen.
