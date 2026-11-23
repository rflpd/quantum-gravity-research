# Compact-tested assembled fold: removal of the scalar infrared floor

26 October 2026. **Completed bounded independent domain audit.** Only
this new file is owned. Core saved at 08:58 UTC; final read at 09:05 UTC,
within the 08:49:32--09:09:32 UTC allocation;
live account checks precede and accompany research. No agents or source
campaign. The original scalar, same-c preparation, angular order and
minimal stress are unchanged.

**Core result.** The scalar infrared floor can be removed for the
combined trunk-plus-internal matter vertex tested on smooth metric
tensors supported in a fixed compact optical interior set. The
worst low-frequency leg has multiplier O(p^-2), but its LOCAL spectral
kernel has density O(p^2). Its omitted band (0,mu) is O(mu) as a map
from the actual compact-support L2 source class to local C1 fields.
Together with the high-energy form bound this covers low--low and
mixed low--high terms, with the same actual angular domination.
It does not supply a global h^-2 source vector or the noncompact
physical-cap pairing.

## 1. Exact spectral normalization and the odd domain

Use the [optical source note OS1--3, lines 14--67](holographic_bulk_optical_source_domain_20261026.md):

```text
g_opt=dv^2+cosh(v)^2 du^2,    v>0,
h=sqrt(-Delta_opt-1/4),      Dirichlet at v=0,
Q_c,theta=U q_c,theta,       U=sqrt(csch(v)).             (IR1)
```

The full optical H2 is obtained by allowing signed v. Write R for
reflection v -> -v. The normalized odd extension is
E_odd Q(v,u)=sgn(v)Q(|v|,u)/sqrt(2). Its adjoint restricts an odd
function and multiplies by sqrt(2).

The positive-frequency full-plane spectral density, relative to
hyperbolic area, is

```text
e_p(X,Y)=p tanh(pi p)/(2pi)
                     P_(-1/2+ip)(cosh d(X,Y)),  p>0.   (IR2)
```

The normalization can be verified from the official
[NIST DLMF Mehler--Fock transform, 14.20.11--12](https://dlmf.nist.gov/14.20#vi).
At order zero its Gamma factors reduce the inversion weight to
p tanh(pi p). Radial area is 2pi sinh(r)dr=2pi d(cosh r);
hence the kernel against AREA has the extra 1/(2pi). Isometry
invariance and angular averaging give IR2 for nonradial tests as
well. This derivation fixes the range p>0; it is not a full-real-line
measure with the same coefficient.

Conjugating by E_odd gives the half-plane Dirichlet kernel

```text
e_p^D(X,Y)=e_p(X,Y)-e_p(X,R Y),       X,Y in v>0.         (IR3)
```

There is NO extra factor 1/2: the normalized extension and its
adjoint cancel it when the two reflected halves are integrated.
The realization has the continuous spectrum inherited from H2;
there is no added zero-energy eigenprojection, boundary mode or
threshold counterterm. No gravitational positivity is invoked.

## 2. A uniform local bound for the actual source class

By OS3 every actual Q_c,theta is supported in the SAME compact
rectangle C of the CLOSED optical half-plane,

```text
cosh(v)cosh(u)<=1+a/g,    g=tanh(.25)/2.                 (IR4)
```

C may meet v=0. This is harmless: Q need only be L2(C), and its
nonzero boundary trace does not need to satisfy a Dirichlet condition.
The fields produced by the spectral calculus use the Dirichlet
realization. Fix a compact metric support B strictly inside v>0.

For X in B and Y in C or R C, cosh d is in a fixed compact subset
of [1,infinity). The function P_(-1/2+ip)(c) and its c derivatives
are regular jointly at c=1 and p=0. For example its hypergeometric
solution normalized by P(1)=1 has coefficients analytic in p^2
near c=1, and ordinary parameter-dependent continuation controls
the remaining compact c interval. Thus for each fixed k,

```text
sup_(X in B,Y in C) |nabla_X^k e_p^D(X,Y)|
                       <= C_(B,C,k) p^2,   0<p<=1.      (IR5)
```

One can avoid derivatives of the distance at coincidence by using
the smooth expression

```text
cosh d(X,Y)=cosh(v)cosh(v')cosh(u-u')-sinh(v)sinh(v').
```

The reflected expression changes the last minus to plus. IR5 follows
from p tanh(pi p)=O(p^2); odd reflection need not improve that power.
There is no hidden p^-1 threshold coefficient in this kernel.

Let b_d(p) be either of the SINGLE-leg Bose/exponential factors B or C
in [IF14--15, lines 339--383](holographic_bulk_internal_fold_spectral_review_20261026.md).
Uniformly in the allowed signs and separation,

```text
|b_d(p)| <= B_beta(p):=(1-exp(-beta p))^-1,
B_beta(p)<=C_beta/p for 0<p<=1,      beta=2pi.           (IR6)
```

For real r and epsilon=+/- define the low part of the contracted
covariance leg, first with a positive floor:

```text
u_(mu,1)(r;Q)(X)
 =int_mu^1 dp [exp(i epsilon r p)b_d(p)/(2p)]
                   int_C dmu_opt(Y) e_p^D(X,Y) Q(Y).    (IR7)
```

Use b=1 for the leg without a Bose factor. IR5 and Cauchy--Schwarz
on the finite-volume C give

```text
||u_(0,mu)(r;Q)||_C^k(B) <= C_(B,C,k,beta) mu ||Q||_2,
||u_(0,1)(r;Q)||_C^k(B) <= C_(B,C,k,beta) ||Q||_2.       (IR8)
```

These are operator-norm limits, uniform in all real r, the endpoint
separation and its signs. The integrable majorant is p^2 times
p^-1 times p^-1. Without the Bose factor the tail improves to
O(mu^2). A time derivative multiplies by p, so its tail improves
by another power. In particular spatial first derivatives and the
time jet required by the minimal stress obey these estimates.

IR8 is a LOCAL cutoff-limit definition of the leg when its global
Hilbert-space spectral domain fails. It does not assert
Q in D(h^-2). The scalar density for compact Q is bounded by O(p^2)
at threshold, which is insufficient for the global squared norm
int p^-4 d<Q,E_h(p)Q>. The local kernel limit and that global norm
are different operations. No zero mode is subtracted to obtain IR8.

## 3. Combine low and high sectors in the compact stress form

For p>=1 the same b_d is bounded independently of d. The spectral
calculus gives, for u_>=exp(i epsilon r h)1_[1,infinity)(h)b_d(h)Q/(2h),

```text
||u_>||_2+||h u_>||_2+||grad_opt u_>||_2 <= C_beta ||Q||_2,
||grad_opt u_>||_2^2=||h u_>||_2^2+||u_>||_2^2/4.       (IR9)
```

Thus the high piece has a global H1 form bound, while the low piece
has the stronger LOCAL C1 bound IR8. Multiplication by N^-1/2 and
its spatial derivative is bounded on B, so the original scalar
fields, spatial first jets and stress time jets are locally L2,
uniformly in the floor and upper cutoff. No derivative of the raw
Dirichlet-incompatible Q is required.

For a compact metric test H and the full minimal bilinear matter
vertex V_H, the parent CF7 form estimate consequently holds with a
constant independent of the floor:

```text
|V_H(u_A,u_B)| <= C_(B,C,beta) ||H||_C0(B) ||Q_A||_2 ||Q_B||_2,
|V_H(u_A,u_B)-V_H(u_A^mu,u_B^mu)|
 <= C_(B,C,beta) mu ||H||_C0(B) ||Q_A||_2 ||Q_B||_2.     (IR10)
```

At most one leg has the Bose factor in each IF14 term. Split the
difference into its two leg errors and use IR8 with IR9. This covers
low--low, low--high and high--low, not only simultaneous small p,q.
Time-jet factors improve the infrared estimates. The real-evolution
parameter in the two legs can be any real value; no time-growth
constant is introduced by this bound.

## 4. Actual angular domination and a correction to CF1

In [the parent compact-fold note](holographic_bulk_compact_fold_argument_20261026.md),
CF1's spatial components have the wrong signs. Differentiating the
actual chart gives

```text
partial_theta=[(a^2+y^2-x^2-z^2)partial_y
                           +2xy partial_x+2zy partial_z]/(2a).
                                                               (IR11)
```

The printed time component is correct. Changing only the spatial
signs leaves its squared norm unchanged, so CF1's expression for
N^2 and CF2 are nonetheless correct. With
P=(a^2-x^2-y^2-z^2)^2+4a^2 y^2, the exact norm identity is

```text
I_c=int dtheta ||Q_c,theta||_2^2=int_H3 N^2 |s_c|^2 dV_E
   =pi/(2a^2) int_0^R_c dz int dxdy P tau(z)^2 f_c(x,y)^2.
                                                               (IR12)
```

All lower-end powers of z cancel. Bounded tau, finite radial support,
Gaussian fourth moments and the bounded center set give a uniform
finite I_c. No pointwise-angle bound is needed. Thus
int dtheta1 dtheta2 ||Q_c,theta1||||Q_c,theta2|| <= 2pi I_c,
with the original full square and endpoint sorting kept. The original
finite-total-variation center measure can be integrated afterwards.

## 5. The floor-free compact functional and its error

Use the parent's real-unitary factorization CF4 only AFTER the
trunk and both internal segments have been combined. It gives the
uniform integrable weight
M_g=sup_a int ds |s W_a(s)|, with the original positive angular
margin. For a real compact-time metric test let

```text
M_H=int_R dnu/(2pi) ||H_hat(nu)||_C0(B).
```

Two compactly supported time derivatives bound this norm. IR10--12
then give for the SAME labelled matter-vertex functional

```text
|F_0[H]| <= C_(B,C,beta) M_g M_H int |dJ(c)| I_c,
|F_0[H]-F_mu[H]|
 <= C_(B,C,beta) mu M_g M_H int |dJ(c)| I_c.             (IR13)
```

The finite Wick/sign and canonical/source factors stay those of the
parent's functional; the constant in this estimate is not a new
amplitude convention. The original same-c angular square is used
in the majorant. Complex signs in the final form need no positivity
assumption because the estimate uses absolute values.

For an upper spectral cutoff L>=1, the omitted high leg tends to
zero in the global form norm by IR9 applied to 1_(L,infinity)Q.
This holds for each angle and is dominated by the integrable
angular product in IR12. The low-frequency tail in IR8 is uniform
in L. Its compact-support hypothesis is applied to the ORIGINAL Q;
spectral projectors stay in the multiplier, and a spectrally projected
Q is not incorrectly claimed to retain compact spatial support.
Fourier truncation is controlled by M_H. Consequently the
lower, upper and real-Fourier cutoffs can be removed jointly within
this regulated, ALREADY ASSEMBLED construction. Independent imaginary
branches are not assigned separate limits. The common finite-regulator
identity, followed by IR13, specifies the compact-real-test extension.

This removes the floor of CF9 for this class. It does not replace an
arbitrary real compact-time H by a pointwise value at imaginary time.
Nor does it prove that the original noncompact b-cap belongs to this
test space. The constants depend on B; allowing its support to reach
the AdS boundary or optical horizon requires new uniform estimates.
Geodesic endpoint rows, transported-order contacts, normalization and
the physical gravitational cut remain separate obligations.

## 6. Threshold precision: no extra mode and a genuine global-norm failure

IR2--3 describe the specified complete/odd spectral realization.
Threshold generalized solutions may exist as non-L2 solutions of the
differential equation; that does not add a spectral atom to this
realization. The estimate does not assume their absence. Rather, the
explicit kernel has a regular p=0 coefficient and the density is
O(p^2) on every B x C. Changing the boundary condition or adding a
threshold state would change this premise and is not allowed here.

For the actual nonzero fixed-angle source Q>=0 one can be sharper.
Let P0(c)=P_(-1/2)(c). It is positive by the elementary integral
representation [DLMF 14.12.7 at m=0](https://dlmf.nist.gov/14.12#E7).
Its radial equation gives

```text
(sinh(r) d_r P0(cosh r))'
                     =-(1/4)sinh(r)P0(cosh r)<0,
```

so it strictly decreases with r>0. For two interior points in the
same half-plane, d(X,R Y)>d(X,Y). Therefore

```text
c_Q=(1/2)int_C dX int_C dY Q(X)Q(Y)
       [P0(cosh d(X,Y))-P0(cosh d(X,R Y))] >0,
d<Q,E_h(p)Q>/dp = c_Q p^2+O(p^4),       p ->0+.         (IR14)
```

Compactness and Q in L2(C) justify this Taylor expansion under the
two source integrals. Positivity here is proved for the original
nonnegative row using tau>=0 and the capped Gaussian; it is NOT
asserted for arbitrary signed mixtures or stress tensors. In
particular odd reflection does not supply a further generic power
of p. For this actual row

```text
int_0^1 p^-4 d<Q,E_h(p)Q> = infinity.                   (IR15)
```

Thus the forbidden global h^-2 norm really does fail, despite the
local IR8 limit. By contrast the p^-2 spectral moment is finite on
the compact-support class. This confirms why retaining one Bose
factor in a LOCAL covariance leg, instead of demanding a global
thermal h^-1 leg vector, is the appropriate estimate here. IR15 is
not a divergence of the assembled compact matter-vertex functional.

## 7. Parent CF1--12 disposition and the direct real-time estimate

The parent was reread through CF12 and the remaining-scope section
at 09:02 UTC. The CF1 spatial signs have been corrected to IR11.
Accept CF10--12 with CF11 interpreted as its explicitly stated local
kernel limit. The use of the same C for all actual source angles and
CF2's integrated norm is sufficient; no uniform pointwise-angle
H1 source norm or global thermal inverse domain is being assumed.

There is also a valid refinement of the time norm. Start with the
common finite Fourier/spectral realization in CF4 and integrate nu
in the ALREADY combined expression. The metric factor is then H(t)
on the oriented real interval 0 to s. The same vertex estimates give

```text
M_time(H)=sup_(a in [theta_g,2pi-theta_g])
  int_R ds |W_a(s)| int_0^|s| dt ||H(sgn(s)t)||_C0(B),
|F[H]| <= C_(B,C,beta) M_time(H) int |dJ(c)| I_c,
|F[H]-F_mu[H]|
       <= C_(B,C,beta) mu M_time(H) int |dJ(c)| I_c.     (IR16)
```

Absolute values remove the orientation only in this bound, not in
the functional. Define

```text
w_g(s)=[4(sinh(s/2)^2+sin(theta_g/2)^2)]^-1,
k_g(t)=int_|t|^infinity ds w_g(s).
```

Since |W_a(s)|<=w_g(s), Tonelli on the nonnegative majorant gives

```text
M_time(H) <= int_R dt k_g(t) ||H(t)||_C0(B)
          <= (int_R ds |s| w_g(s)) sup_t ||H(t)||_C0(B). (IR17)
```

k_g is finite at zero and decays as O(exp(-|t|)). For initial smooth
compact-time H, Fourier inversion is justified by CF8; hence this
is the SAME extension, not a different value assigned to imaginary
times. The estimate then extends it continuously in the displayed
real-time norm. No temporal derivative of H is needed in this final
bound, because the minimal interaction form is linear in H itself;
the scalar time derivatives are already in CF5/IR10. This does not
control independent endpoint metric rows or a change of the vertex.

The compact spatial support restriction remains essential to this
proof. In particular neither IR16 nor IR17 replaces a uniform spatial
tail or RT/AdS bound for the actual gravitational cap.

Final follow-up: parent CF13--14 were read at 09:05 UTC. They match
IR16--17, including real-time orientation, the absence of derivatives
of H in the final norm, and fixed compact spatial support. Accept
them in precisely that scope.

## 8. Final scope and provenance

The infrared floor is removable for the original same-c, angular-
integrated Gaussian trunk-plus-internal matter vertex with fixed
compact interior metric support. Its local threshold estimate is
uniform, covers mixed sectors, and gives the explicit O(mu) error.
The full-plane normalization and reflected Dirichlet coefficient are
fixed in IR2--3. There is no new low-frequency counterterm. The
global inverse-vector obstruction IR15 is retained, not hidden in a
form estimate. CF1's spatial-sign correction was communicated and
verified in the parent before this receipt.

The final reviewed parent scope is CF1--14 and its physical-domain
qualifications. IR16--17 independently check the direct real-time
refinement now recorded as parent CF13--14.
The actual spatially noncompact b-cap extension, endpoint geodesic
rows, other contact/reference responses, and physical EH/GHY/RT
sewing remain unproved by this note. No physical T2, Res_EL or entropy
coefficient has been computed.

Final input SHA256, verified at 09:05 UTC:

```text
holographic_bulk_compact_fold_argument_20261026.md
c26da5dd110a552dad913fae51180f6218c226757a9bf45a2a3223d039bd2320
scope: corrected CF1, CF2--14, entire 264-line version.

holographic_bulk_optical_source_domain_20261026.md
22d37445b60190322bcc8cd29f65ff65cc1f1dedbaf8ee4e229fe37ce92c26df
scope: optical operator/domain and actual common support OS1--4.

holographic_bulk_internal_fold_spectral_review_20261026.md
592651927597eacc5408017867c083229a2aec8c8127b2cf1424da274b4dbb90
scope: combined endpoint factors IF14--15; no branch-algebra replay.
```

The primary special-function normalization was checked directly at
NIST DLMF 14.20.11--12; its elementary positive integral used for the
threshold coefficient is DLMF 14.12.7. Both are linked at their use.
No secondary search result supplied a coefficient or domain claim.
The derivations, kernel bounds and limit estimates were analytic;
no numerical source or spectral campaign was run. Local Markdown
links and fences were checked. Only this owned review was written.


