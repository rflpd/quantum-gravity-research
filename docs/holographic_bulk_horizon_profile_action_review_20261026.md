# Horizon image profiles: signed action-flux review

26 October 2026. Bounded independent review; only this file is owned.
Core saved during the 09:47:43--10:07:43 interval. The original scalar,
source, action, two endpoint orders and common contour labels are fixed.
No agents or numerical campaign. Weekly reserve checks are active.

**Core result.** The signed q-integrated leading future-horizon scalar
flux cancels EXACTLY for every separated endpoint pair in the canonical
boundary-distribution prescription. The two terms become opposite copies
of the same source-contracted double Cauchy integral. This is stronger
than a pointwise frequency argument and retains both endpoint phases.
The actual-source boundary-domain estimate below also closes its angular
integral. The theorem concerns the leading radiation-profile functional;
it is not an exchange theorem for the full finite-v and metric-cap limits.

## 1. Normalization and the two ordered branches

For the original minimal m^2=-3/4 scalar, the physical AdS3 covariance is

~~~text
G(Z)=1/(4pi sqrt(2))[(Z-1)^(-1/2)-(Z+1)^(-1/2)].       (HA1)
~~~

This follows from sqrt(zz')/(4pi) times the flat Dirichlet image
covariance, since the squared image distances are 2zz'(Z-1) and
2zz'(Z+1). It also equals exp(-d/2)/(4pi sinh(d)) for Z=cosh(d)>1,
so its local singularity is 1/(4pi d). There is no gravitational kappa,
source half vertex, or extra reflected factor in HA1. The metric
variation still uses the MINIMAL stress, not a conformally improved one.

The physical endpoint contraction is int dmu_opt(Y) sqrt(N')Q(Y)G(Z).
This measure follows from W_opt=sqrt(N N')G and phi=N^-1/2 u. For
r=v+log(q), the shifted invariant tends to

~~~text
Z_infinity=[cosh(v')cosh(u-u')-q exp(i alpha)]/sinh(v'),
a_-=cosh(v')cosh(u-u')-sinh(v'),
a_+=cosh(v')cosh(u-u')+sinh(v'), alpha=2d.              (HA2)
~~~

The sqrt(sinh(v')) from the image powers cancels sqrt(N') exactly.
Thus define the actual source-smeared analytic profile

~~~text
H_Q(z,u)=c0 int_C dmu_opt(Y) Q(Y)
          [(a_--z)^(-1/2)-(a_+-z)^(-1/2)],
c0=1/(4pi sqrt(2)).                                    (HA3)
~~~

On every fixed u this is analytic off the positive ray starting at a
positive a_min. In fact a_->=exp(-v_max)>0 on the common source support.
The square roots are positive at negative real z. Boundary values from
z=q+i0 give (a-q-i0)^(-1/2)=+i(q-a)^(-1/2) after crossing the cut.
This fixes the sign of the causal profile:

~~~text
f_Q(q)=[H_Q(q+i0)-H_Q(q-i0)]/i
 =1/(2pi sqrt(2)) int Q(Y)
      [(q-a_-)_+^(-1/2)-(q-a_+)_+^(-1/2)] dmu_opt(Y),
b_B(q)=H_B(exp(i alpha)q),
c_A(q)=H_A(exp(-i alpha)q).                            (HA4)
~~~

The thermal functions are T_B(r)=W0(r+i alpha) and
T_C(r)=W0(-r+i alpha), respectively. The strip 0<alpha<2pi goes
from the upper positive-cut bank to the lower one, consistently with
KMS. No extra branch reset occurs at alpha=pi: there the argument is
on the negative real axis, where HA3 is analytic. The real causal G is
(W0(r)-W0(-r))/i, as in the frozen action review.

## 2. A finite source-backed Cauchy representation

For brevity suppress u. Set

~~~text
rho_Q(x)=c0/pi int_C Q(Y)
 [(x-a_-)_+^(-1/2)-(x-a_+)_+^(-1/2)] dmu_opt(Y).
H_Q(z)=int_0^infinity rho_Q(x)/(x-z) dx,
Disc H_Q=2pi i rho_Q, Disc H_Q'=2pi i rho_Q'.           (HA5)
~~~

The prime on rho is a distributional derivative. The representation
follows directly from int_0^infinity t^(-1/2)/(t+b)dt=pi/sqrt(b),
with its analytic continuation. It preserves the two images together.
For a<b the absolute integral of
(x-a)_+^(-1/2)-(x-b)_+^(-1/2) is 4sqrt(b-a). Hence

~~~text
||rho_Q||_1 <= (4c0/pi) int_C |Q(Y)|sqrt(2sinh(v')) dmu_opt(Y)
            <= C_C ||Q||_2.                            (HA6)
~~~

The bound is independent of u because a_+-a_-=2sinh(v'). The original
Q is in L2 of the common compact C, including its v'=0 edge. No
additional zero-boundary-trace condition is imposed on it. At fixed u,
rho vanishes near x=0 and is O(x^(-3/2)) at infinity. Its total integral
is zero. Equivalently H_Q(z)=O(z^(-3/2)) and H_Q'(z)=O(z^(-5/2))
on a large circle, with the original banks kept.

## 3. Exact cancellation of the signed q flux

Let theta_A=theta_>, theta_B=theta_<, alpha=theta_A-theta_B and
c=exp(i alpha), with 0<alpha<2pi. For arbitrary original rows A,B,
the scalar bracket from frozen CA11 integrated over q is

~~~text
I_AB=int_0^infinity dq {
 exp(-i theta_A) f_A'(q) partial_q H_B(cq)
 +exp(-i theta_B) partial_q H_A(c^(-1)q) f_B'(q)}
 =exp(-i theta_B)/i [I_A+c^(-1) I_B],
I_A=int Disc H_A'(x) H_B'(cx) dx,
I_B=int H_A'(c^(-1)y) Disc H_B'(y) dy.                 (HA7)
~~~

The chain factors c and c^(-1) are indispensable: they convert the
phases exactly as shown. At fixed alpha the other analytic factor is
smooth across each cut, so HA5 defines these derivative-distribution
pairings without multiplying two coincident singular boundary values.
Introduce the genuinely convergent source-contracted integral

~~~text
K_AB(c)=int dx dy rho_A(x)rho_B(y)/(y-cx)^3.
I_A=-4pi i c K_AB(c),
I_B=+4pi i c^2 K_AB(c),
I_AB=0.                                                (HA8)
~~~

To verify it, integrate rho_A' against H_B'(cx): this gives
-c H_B''(cx), with H_B''=2 int rho_B(y)/(y-cx)^3 dy.
For the other term the derivative gives -c^(-1)H_A''(c^(-1)y),
and (x-c^(-1)y)^(-3)=-c^3(y-cx)^(-3). These are exactly opposite
terms after the common phase in HA7. No fitted subtraction occurs.

All interchanges at fixed separated alpha are justified by HA6 and

~~~text
|y-exp(i alpha)x| >= |sin(alpha/2)|(x+y),  x,y>0.        (HA9)
~~~

The supports have a common positive lower endpoint, so K is absolutely
bounded by a constant times |sin(alpha/2)|^(-3)||Q_A||||Q_B||.
This proves the identity for the actual compact L2 source class, not
only smooth point kernels. It also proves it at alpha=pi. No orientation
sign is lost when the second ray lies above rather than below the axis.

A contour version says that H_A'(z)H_B'(cz) has two cuts, the positive
ray and its rotation by -alpha. Their outward discontinuity integrals
are I_A and c^(-1)I_B. Both have the SAME boundary orientation. The
outer-circle integral vanishes as O(R^(-4)); the small circle at zero
vanishes because both factors are analytic there. HA8 is a distributionally
precise implementation which avoids incorrectly integrating a naked
(q-a)^(-3/2) singularity as an ordinary function.

## 4. Actual angular square and the remaining limit obligation

For every separated pair and every center c_source, HA8 is zero with
THAT pair's original Q_A,Q_B. It holds before integration over u and the
metric horizon coordinate V. The source center in this sentence is not
the rotation parameter c=exp(i alpha). The original same-center angular
square, sorted into its two actual endpoint orderings, therefore has
zero leading q-integrated flux if q pairing and the two-term sum precede
the angular limit. Each Wick assignment satisfies the identity separately;
no extra reflection or identical-scalar factor is needed to obtain zero.

In particular imposing an angular exclusion alpha>=epsilon on both
terms gives exactly zero for every epsilon, and its limit is zero. This
is an explicit paired prescription for the original radiation functional.
It is stronger than saying two arbitrary complex phasors cancel; the
image profiles and the q integral are essential.

For merely compact L2 rows the bound on the INDIVIDUAL terms in HA9 is
not integrable at alpha=0. One must not rule out a diagonal concentration
using that pointwise-in-alpha identity alone. The stronger actual-source
input in the next section resolves the angular limit for these radiation
profiles. It does not exchange the entire joint finite-v, q, angular and
metric-cap limit or prove an integrable subleading horizon remainder.

## 5. The actual boundary domain closes the angular integral

The independent horizon-profile domain core proves, for the original
source and uniformly in its center and angle, a common compact support
and bounded C1 norm M(Q). Its HP5--6 then gives, on compact observation-u
sets, H'_Q(.+i0), H'_Q(.-i0) in L2(R), with norm at most C M(Q).
This is an essential actual-source input; it is not inferred from the
weaker compact L2 estimate HA6. The local boundary fold gives a logarithm
in H'_Q and a kink in f_Q. Neither obstructs L2 first derivatives. No
uniform pointwise bound at q=1 is assumed.

Here is the additional rotated-ray bound needed for the action. In the
upper half-plane F=H'_Q is the Hardy function determined by its L2 upper
boundary value. For 0<=alpha<=pi/2, z=q exp(i alpha) lies in the cone
|Re z-q|<=Im z based at q. For pi/2<=alpha<=pi use the base point -q.
The Poisson integral estimate on either cone gives
|F(z)|<=C M_HL(|F_boundary|)(+q or -q). This estimate follows by splitting
the Poisson integral into dyadic intervals about the base point; each
annulus costs O(2^-j) times its interval average. The one-dimensional
maximal operator is L2 bounded: its interval-cover weak-L1 estimate,
applied to the part |F_boundary|>lambda/2 and integrated in lambda,
gives that bound directly. The lower half-plane is identical. Therefore

~~~text
sup_(0<=alpha<=2pi)
 ||H'_Q(q exp(i alpha),u)||_(L2(q>0)) <= C_U M(Q).       (HA10)
~~~

The values at alpha=0 and 2pi mean their distinct banks. The same
argument plus approximation of an L2 Hardy boundary function by smooth
ones proves strong L2 convergence to those banks. The exact Hardy
representation follows also from the one-frequency-half-axis Fourier
formula used in domain HP6, so no arbitrary harmonic extension is used.

Since f'_Q=(H'_+-H'_-)/i, Cauchy--Schwarz now gives

~~~text
int_0^infinity dq (|f_A'(q) partial_q H_B(cq)|
                +|partial_q H_A(c^(-1)q) f_B'(q)|)
                  <= C_U M(Q_A) M(Q_B),               (HA11)
~~~

uniformly through the coincident-angle limits. The derivative chain
factors have unit magnitude. Thus the original finite angular square
and finite-total-variation center measure can be integrated by ordinary
dominated convergence. Both ordering triangles are retained. HA8 implies
that their COMPLETE q-integrated leading scalar flux is zero, locally
in u, without deleting the angular diagonal or adding a contact there.
This closes the source-angular issue for the limiting radiation functional.

For clarity the alpha=0 limit itself is a well-defined L1 expression:

~~~text
f_A' H'_B,+ + H'_A,- f_B'
       =[H'_A,+ H'_B,+ - H'_A,- H'_B,-]/i.             (HA12)
~~~

Its integral vanishes by the same cut identity for the product A'B',
or by strong L2 convergence from HA8. There is no undefined product of
two naked threshold distributions for the actual source class. This is
not a claim that every joint finite-v regulator has already been shown
to converge to this profile product. The uniform finite-v-to-profile
estimate in the relevant moving regions remains a separate requirement.

## 6. Finite-v and parent audit

Parent HP1--3 match HA1--3, including the physical-to-optical source
factor. The exact finite-v expressions are obtained without an
asymptotic source-lapse approximation:

~~~text
a_v,+/-=coth(v)cosh(v')cosh(u-u') +/- sinh(v'),
zeta_v=[q exp(i alpha)+exp(-2v)q^(-1)exp(-i alpha)]
                                             /[1-exp(-2v)]. (HA13)
~~~

Indeed cosh(v+log(q)+i alpha)/sinh(v) is precisely zeta_v. After
multiplication by sqrt(N'), the remaining denominators are
(a_v,+/- - zeta_v)^(-1/2). Hence parent HP4 is exact. On compact positive
q intervals and compact u, with alpha away from 0 and 2pi, the
O(exp(-2v)) first-jet estimate follows by differentiation of analytic
denominators separated from zero. Alpha=pi is regular. On-cut strong
limits and uniform estimates at the angular endpoints are not implied
by this separated-angle calculation alone.

Accept parent HP5--8, with their declared boundary distributions and
both original phases. HA5--9 independently supply a source-contracted
proof of its cut identity. The reported parent numerical root-pair
control was not rerun and does not establish the actual-source limit.
No coefficient is chosen from that control.

The conclusion is local in the horizon transverse coordinate u and V.
After q integration the leading coefficient vanishes pointwise there,
so it pairs to zero against compact regular metric-horizon tests. This
uses no value or gauge choice for the actual H_VV. It does NOT bound the
uncancelled finite-v remainder uniformly over q,V,u, nor show the full
noncompact cap belongs to the resulting test domain. The past horizon,
original contour continuation, two ordered geodesic rows, reference and
ordering contacts, and EH/GHY/RT conversion remain in their own ledger.
The full selected E/L remainder and physical entropy have not been computed.


## 7. Further domain receipt and bounded remainder caveat

The completed domain HP8--11 independently proves the uniform ray
bound by the strip function exp(w/2)H'_Q(exp(w)). Its two L2 boundaries
and Fourier evolution across the strip give the same estimate as HA10,
including strong endpoint convergence. Its actual transverse estimate
also gives ||H'_Q(q exp(i alpha),u)||_L2(dq)=O(exp(-|u|))M(Q).
Thus the scalar profile flux is L1 in q and u uniformly in the source
angles. This strengthens the local-u proof above, without supplying
bounds for an arbitrary actual metric trace at V,u infinity. Domain
HP11 agrees with HA12, so the separated-cut distribution pairing and
the ordinary actual-source L1 integral are the same coefficient.

The finite-v remainder proposal is retained only as a possible next
calculation. Its common multiplier does match the original phases:
with epsilon=exp(-2v), the two rotated cuts have

~~~text
L(z)=[1-(epsilon/V)exp(-i theta_>)/z]^(-2),
z0=(epsilon/V)exp(-i theta_>),
|z0|<sqrt(epsilon) for V>sqrt(epsilon).                 (HA14)
~~~

At the initial-time boundary V=sqrt(epsilon), equality replaces the
strict inequality. Matching this multiplier does not by itself estimate
the full finite-v action. For a physical contracted profile Phi_v(q),
its EXACT regular null derivative at fixed s,V is

~~~text
partial_U Phi_v(q)
       =U^(-1)[q partial_q-(1/2)partial_v]Phi_v(q),
q=-exp(s)U, v=-(1/2)log(-UV).                         (HA15)
~~~

The finite-v kernel in HA13 contains both z and epsilon/z. Its
branch-point equation is z^2-(1-epsilon)a_v z+epsilon=0, so the inner
region and its banks must be retained when deforming the contour.
The extra partial_v jet and the initial-fold inner arc are not removed
by the leading HA8 identity. No O(sqrt(epsilon)) remainder estimate or
endpoint contact formula is claimed here. This is a specific remaining
action calculation, not a demand for a full interacting Hilbert map.

The principal output of this review is the EXACT leading signed flux
cancellation for the original image profiles and original angular square,
with the action coefficient and both branches fixed. The previous
pointwise-frequency adverse observation is compatible with this result:
integration over q with the actual analytic profile structure is what
cancels the coefficient. Neither pointwise positivity nor a new source
was used.


## 8. Final receipt

Accepted [parent HP1--8](holographic_bulk_horizon_profile_argument_20261026.md)
with its declared profile scope. The [domain review HP1--11](holographic_bulk_horizon_profile_domain_review_20261026.md)
was read in full through the angular-coincidence conclusion and supplies
the actual C1/L2 input used above. Its recorded hash identifies that
read version. The previous [causal action review](holographic_bulk_causal_fold_action_review_20261026.md)
and [image-kernel source bound](holographic_bulk_integrated_charge_bounds_20261025.md)
were read without edits.

Input SHA256 receipts:

~~~text
holographic_bulk_horizon_profile_argument_20261026.md
b3c9f3c184f343ecdfaa24c635c46e9a00d46cda0ec6a84355d217679c69face
holographic_bulk_horizon_profile_domain_review_20261026.md
26dd6e19691d1b87658be03376aaa8c13df10238e7e1278b9658b932e4663530
holographic_bulk_causal_fold_action_review_20261026.md
fe54806e40d753010800fdaf757507e8c0c8cf9c5a55dc5f3dc50e03ed4389e6
holographic_bulk_integrated_charge_bounds_20261025.md
ce873970d095f3d722a8ed7f30bbcfc5b3cbeec6f2f5e59509ded05adc5e55da
~~~

The parent reports five mechanical gates and high-precision separated
root-pair controls; these were not rerun, and no actual-source conclusion
is based on their numerical residuals. The cancellation proof here is
analytic and source-contracted. Only this owned file was written. No
new agents, source generation, numerical campaign or frozen-file edits.
The live weekly meter remained well above the 35% stop threshold; its
10:03:25 UTC reading was 79%. One check interval lasted about125 seconds,
slightly exceeding the requested120-second cadence; this operational
lapse is recorded explicitly. The full physical goal remains incomplete.
