# Actual assembled fold tested on compact real metric tensors

26 October2026. Parent construction under action and domain challenge.
Keep the original source, m^2=-3/4 MINIMAL scalar stress, fixed C0,
endpoint order, midpoint modular kernel and both internal branches.
The present functional is the Gaussian matter-vertex part of that
assembled response. Ordered geodesic rows and the full physical cut
are not replaced by this auxiliary metric test.

## 1. An angular norm of the actual source, with no pointwise-angle limit

The [optical source](holographic_bulk_optical_source_domain_20261026.md)
has Q_c,theta=U q_c,theta, q=N^2 s, U=sqrt(N), in
L2(dmu_opt), and s=sqrt(2pi) z^(5/2) tau(z) f_c(x,y).
N is the Euclidean angular Killing lapse, not the Poincare lapse.
In original coordinates let a=tan(pi/8), R^2=x^2+y^2+z^2 and

```text
P=(a^2-R^2)^2+4a^2 y^2,
partial_theta=[(a^2+y^2-x^2-z^2)partial_y
                         +2xy partial_x+2zy partial_z]/(2a),
N^2=P/(4a^2 z^2).                                      (CF1)
```

Since dV_E=N sqrt(gamma)dtheta d^2q and dmu_h=sqrt(gamma)/N d^2q,
the ORIGINAL density obeys the exact equality

```text
I_c:=int dtheta ||Q_c,theta||_2^2
    =int_H3 dV_E N^2 |s_c|^2
    =pi/(2a^2) int_0^R_c dz int dxdy
                              P tau(z)^2 f_c(x,y)^2 < infinity.
                                                               (CF2)
```

The lower-z power is zero; no lower-collar term was discarded.
Finite radial support, bounded tau and Gaussian moments control the
integral. Original centers lie in a bounded Cayley set, so I_c has a
uniform finite bound there. The cap filter is retained on its own bank.
Consequently int dtheta ||Q_c,theta||_2 <= sqrt(2pi I_c), and the
double same-c angular norm is at most2pi I_c. A finite total-variation
center measure can be integrated after this bound. Both angular
triangles are retained by sorting endpoint labels in the original
full square; restricting to one triangle without its factor would
change the source. No separate uniform fixed-angle Sobolev bound is
assumed, and this does not give the sharp energy moment excluded by OS6.

## 2. Factorize the assembled frequency kernel before estimating it

Let theta_>=theta_<, d=(theta_>-theta_<)/2 and beta=2pi.
The existing [IF14](holographic_bulk_internal_fold_spectral_review_20261026.md)
is

```text
K=epsilon B_(eta,d)(q) F_theta_>^[1](nu,epsilon p+eta q)
   +eta C_(epsilon,d)(p) F_theta_<^[1](nu,epsilon p+eta q),
B_(eta,d)(q)=[n_q+1_(eta=+)] exp(-2d eta q),
C_(epsilon,d)(p)=[n_p+1_(epsilon=-)] exp(2d epsilon p),
n_p=(exp(beta p)-1)^-1.                                (CF3)
```

The endpoint margin theta_g>0 gives theta_i in[theta_g,beta-theta_g].
For a in that interval, the exact divided difference is

```text
F_a^[1](nu,omega)
 =i int_R ds W_a(s) int_0^s dt exp(i t nu)exp(i(s-t)omega),
W_a(s)=1/[4 sinh^2((s+ia)/2)],
M_g:=sup_a int_R ds |s W_a(s)| < infinity.               (CF4)
```

Negative s retains the oriented integral. The expression follows by
performing the inner integral, including its continuous resonance.
There is no denominator estimate near nu=omega. Uniform finiteness of
M_g follows from |sinh((s+ia)/2)|^2=sinh^2(s/2)+sin^2(a/2): the
angular margin controls the finite-s denominator and the tails decay
exponentially. CF4 factorizes into REAL unitary scalar evolutions,
unlike a separated imaginary-shifted midpoint product.

## 3. Restore scalar propagator powers and the minimal tensor jets

Use h=sqrt(-Delta_opt-1/4), with the original odd/Dirichlet realization.
For now keep a fixed infrared floor mu>0 and a scalar UV cutoff L:
E_(mu,L)=1_[mu,L](h). On this spectrum B and C have operator norms
at most b_mu=(1-exp(-beta mu))^-1, uniformly in the actual d range.
For any one endpoint row Q define

```text
u_epsilon(r;Q)=exp(i epsilon r h) E_(mu,L) Q/(2h),
phi_epsilon=N^-1/2 u_epsilon,
(partial_lambda phi)_epsilon=-i epsilon N^-1/2 h u_epsilon,
(partial_i phi)_epsilon=partial_i(N^-1/2 u_epsilon).    (CF5)
```

The scalar covariance contributes1/(2p) on EACH contracted leg,
which is why CF5 uses1/(2h), not1/sqrt(2h). The original stress vertex
time is lambda, whereas r=s-lambda; hence its time derivative has the
MINUS sign displayed. Spatial derivatives include the N^-1/2 factor.
The endpoint creation-row threshold OS7 does not authorize extra
derivatives; the resolvent in CF5 supplies the needed one derivative.

With or without a bounded spectral multiplier B/C on Q,

```text
||u_epsilon||_2 <= (2mu)^-1 ||Q||_2,
||h u_epsilon||_2 <= ||Q||_2/2,
||grad_opt u_epsilon||_2^2
       =||h u_epsilon||_2^2+||u_epsilon||_2^2/4.         (CF6)
```

All bounds are uniform in r,L; multiply them by b_mu when B or C is
present. These are form-domain identities, not claims that the raw
source row obeys Dirichlet or lies in D(h). The resolved field does.

Let H_ab be a smooth metric test supported in a compact spatial set
B inside the optical half-plane v>0. There N, inverse N and their
derivatives are bounded. The full MINIMAL bilinear stress is

```text
S_ab(phi,chi)=partial_(a phi partial_b)chi
          -g_ab[g^cd partial_c phi partial_d chi+m^2 phi chi]/2.
```

Using CF5's time jets, every component of the interaction form
int_B N sqrt(gamma) H_ab S^ab is a product of two locally L2 fields
or first derivatives. Therefore

```text
|V_H(u_epsilon(r;Q_A),u_eta(r;Q_B))|
 <= C_(B,mu) ||H||_C0(B) ||Q_A||_2 ||Q_B||_2,          (CF7)
```

with an additional b_mu for the one B/C multiplier. This bound needs
no derivative of H and keeps all lapse, shift and mass components.
It uses a positive norm only to estimate the bilinear; it does not
change the Lorentzian contractions or assert metric covariance positivity.
The source1/sqrt(2), canonical-vertex -1/2, and both Wick assignments
remain those in IF5--6. CF7 is a continuity estimate, not a redefinition
of their amplitude or an extra reflected/identical-scalar factor.

## 4. The actual angular-integrated UV limit against a real metric test

For H(lambda,x) smooth and compact in real time and in B, write
H=int dnu/(2pi) exp(i nu lambda) H_hat(nu,x). Its norm

```text
M_H=int dnu/(2pi) ||H_hat(nu)||_C0(B) < infinity        (CF8)
```

is controlled by a compact-test seminorm with two time derivatives.
First truncate this Fourier integral and the scalar spectral integrals.
The resulting metric profile is entire at the finitely displaced
imaginary branch times. Apply the ORIGINAL trunk-plus-internal identity
at these common regulators before taking any limit.

CF4, CF6--8 and CF2 then bound the assembled matter-vertex response by

```text
|F_mu[H]| <= C_(B,mu) b_mu M_g M_H int |dJ(c)| I_c.    (CF9)
```

The finite Wick/sign sum and source normalization are included in C.
For fixed positive mu, spectral cutoffs of Q converge in L2, and their
resolved waves converge in the form norm in CF6. Thus CF7 converges for
each remaining parameter. CF9 supplies the original angular/source,
modular and Fourier domination. Removing the upper scalar/Fourier
cutoffs gives a unique continuous functional of COMPACT REAL metric
tests, for this fixed-mu assembled matter-vertex contribution.

This proves a UV limit of the original assembled expression in the
specified class; it does not insert a compact real test directly at
an undefined imaginary time. It also does not claim convergence of
the separately regulated trunk and each internal branch. The uniform
bound is only available AFTER their original combination.

## 5. Remove the infrared floor locally, without a global inverse domain

The [domain review](holographic_bulk_compact_fold_domain_review_20261026.md)
supplies the required threshold bound for the SAME optical scalar.
The positive-frequency full-H2 density and its odd Dirichlet restriction
are

```text
e_p(X,Y)=p tanh(pi p)/(2pi) P_(-1/2+ip)(cosh dist(X,Y)),
e_p^D(X,Y)=e_p(X,Y)-e_p(X,R Y), R(v,u)=(-v,u).          (CF10)
```

The normalized odd extension supplies no further factor1/2. There is
no added zero mode. The actual Q_c,theta has support in the common
compact closed optical rectangle C given by OS3, even though its
boundary trace need not vanish. On B x C, the kernel and its fixed
spatial derivatives are O(p^2) as p approaches zero. The conical
function is smooth on the bounded distance interval, including
coincidence; the spectral weight supplies this power.

The worst one-leg Bose factor in CF3 is O(1/p). With the covariance
factor1/(2p), the omitted low band consequently satisfies

```text
||1_(0,mu)(h) exp(i epsilon r h) b_d(h) Q/(2h)||_C1(B)
                                      <= C_(B,C) mu ||Q||_2. (CF11)
```

CF11 denotes the local spectral-kernel limit, not an assumed global
Hilbert-space vector. It is uniform in r, d and the signs. Without
the Bose factor the bound improves to O(mu^2), and a time derivative
adds another power. Combining this local low-energy estimate with
the global high-energy form bound proves local first-jet continuity
for all low--low and mixed low--high pieces of the stress.

Thus the assembled compact-metric functional has the quantitative
infrared removal estimate

```text
|F[H]-F_mu[H]|
 <= C_(B,C) mu M_g M_H int |dJ(c)| I_c,                (CF12)
```

and a finite bound of the same form without mu for F itself.
No global h^-2 source norm is presumed finite and no low-frequency
counterterm is introduced. Actual angular/source domination is CF2.
This establishes both scalar frequency ends for the assembled
matter-vertex response tested in a fixed compact real metric region.

There is a stronger real-time continuity norm. Integrating nu first in
the already combined finite expression CF4 reconstructs H(t) on the
oriented real interval. The same bounds give

```text
M_time(H)=sup_a int_R ds |W_a(s)|
                    int_0^|s| dt ||H(sgn(s)t)||_C0(B),
|F[H]| <= C_(B,C) M_time(H) int |dJ(c)| I_c,
|F[H]-F_mu[H]| <= C_(B,C) mu M_time(H) int |dJ(c)| I_c. (CF13)
```

One explicit sufficient majorant is

```text
w_g(s)=1/[4(sinh(s/2)^2+sin(theta_g/2)^2)],
k_g(t)=int_|t|^infinity ds w_g(s),
M_time(H)<=int_R dt k_g(t)||H(t)||_C0(B).               (CF14)
```

k_g is finite at zero and decays exponentially at either end. This
extends the original compact-time smooth functional by real-norm
continuity. It does not assign a complex-time value to a nonanalytic
H, and the functional itself retains the signs of negative folds.
No time derivative of H is needed in this final norm; the stress
derivatives act on the scalar legs. The same fixed compact SPATIAL
support remains part of the bound.

## 6. Remaining original-source and physical-cap requirements

The endpoint geodesic rows, moving-order contacts, normalization/reference
responses and physical current/edge terms are still separate ledger rows.

Even a complete compact-test distribution would not establish its
pairing with the original noncompact homogeneous b-cap. That extension
requires the assembled initial causal data or direct cap-dual bound
in AF4/AR11, with the original source, cut jump and current matched.
The cap's sourced observation particular is not silently substituted
for its homogeneous metric line. No local-boundary-source state mapping,
selected T2/Res_EL, physical volume-plus-surface comparison or complete
order-G entropy is asserted by CF9.
