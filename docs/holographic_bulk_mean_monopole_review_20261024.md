# Independent review of the fixed-window monopole proposal

2026-10-24. **The five leg inequalities, both stress envelopes, the stated
fixed-window decay orders, and the two leading functional corrections are
correct for the exact normalized, nonperiodic source described below.**
No sign, tensor factor, reflection factor, or Fourier normalization in
those displayed formulas needs changing. This is an analytic acceptance
with explicit implementation qualifications, not an integrated numerical
certificate.

The principal qualification is consequential: subtracting an approximate
monopole coefficient leaves a leading error proportional to its discrepancy.
Its masked moment-gradient bound decays as O(Z^-3), not O(Z^-5), unless that
discrepancy is separately controlled to the required accuracy. Equations
below give that correction. Small reflected boundary pairing also does not
imply small overlap with the monopole mask.

Only this review is created, in one exclusive final write. The
[proposal](holographic_bulk_mean_monopole_next_20261024.md),
[completed tail review](holographic_bulk_mean_tail_review_20261024.md),
implementation, and existing evidence were read without modification.
No agents, production scripts, field evaluations, numerical integrations,
or parent integrations were run.

## 1. Exact source, domain, and uniform-window conventions

Use the original real one-cap center sum A=sum_b j_b A_b with j_b>=0,
not the sum of both caps. The other cap is its reflected tensor field.
For the continuum center source, replace sums by its positive finite
measure; the compact center domain makes the moment constants below
integrable. The [center rule](../scripts/holographic_bulk_metric.py),
[cap filter](../scripts/holographic_bulk_heat_preparation.py), and
[continuous preparation](../scripts/holographic_bulk_continuum_preparation.py)
give

~~~text
f_b(Y)=H_ell(Y-b) cap_-(Y_y),   0<=cap_-<=1,
H_ell(U)=exp(-|U|^2/(2ell^2))/(2pi ell^2),   ell=.16,
m_b=integral f_b,              0<=m_b<=1,
mu2_b(X)=integral |X-Y|^2 f_b(Y) d2Y.
~~~

There is no compact support assumption on the heat source. In particular,
m_b is the actual cap-filtered mass, not automatically one.

For the exact mathematical profile corresponding to
[CollarWeight](../scripts/holographic_bulk_collar_smear_transport.py),

~~~text
R=.4, epsilon=.04,
w(s)=exp(-s/epsilon)c(s)/(epsilon Z_w),
Z_w=integral_0^R exp(-s/epsilon)c(s) ds/epsilon,
c(s)=1 for 0<=s<=R/2,
c(s)=1-10u^3+15u^4-6u^5, u=2s/R-1, for R/2<s<R,
c(s)=0 for s>=R.
tau(s)=-w'(s)>=0,
integral_0^R s tau(s) ds=integral_0^R w(s) ds=1.
~~~

The last equality follows by integration by parts, using w(R)=0 and
s w(s)=0 at s=0. The cutoff derivative is nonpositive. All estimates below
require real z>R, a=z-R>0, and the positive radial measure s tau(s) ds.
They do not replace this profile by an uncut exponential or a shifted wall.

All spatial tensor norms are Frobenius, counting both off-diagonal entries.
The full gradient norm sums over its spatial derivative index as well.
The Fourier convention is

~~~text
fhat(p)=integral exp(-ip.X) f(X) d2X,
f(X)=integral exp(ip.X) fhat(p) d2p/(2pi)^2,
N=sqrt(2pi), alpha=N/(2pi)=1/sqrt(2pi).
~~~

For the fixed mask, chi=1 on |X|<=4, chi=0 on |X|>=6, and
chi=F((|X|-4)/2), F(t)=expit(1/t-1/(1-t)), in the annulus.
Write c0=||chi||_2 and c1=||grad chi||_2. The completed tail review proves
c0<=6sqrt(pi), c1<=sqrt(10pi); these are continuum norms.

The proposal's source moment inequality is valid:

~~~text
mu2_b(X) <= integral |X-Y|^2 H_ell(Y-b) d2Y
         = |X-b|^2+2ell^2
         <= (Rwin+|b|)^2+2ell^2,                  |X|<=Rwin.
~~~

For a uniform window envelope, choose a single certified upper value
mubar2_b>=sup_(|X|<=Rwin) mu2_b(X), with Rwin=6 here. A sharper exact
expression, if source moments are known, is

~~~text
B_b=integral Y f_b(Y) d2Y,       C_b=integral |Y|^2 f_b(Y) d2Y,
mu2_b(X)=m_b |X|^2-2X.B_b+C_b,
sup_(|X|<=Rwin) mu2_b(X)=m_b Rwin^2+2Rwin |B_b|+C_b.
~~~

Do not use a moment evaluated at one sampled X as a uniform-window
constant. The Gaussian domination does not justify multiplying its
right-hand side by an extra m_b.

## 2. Proof of every proposed scalar-leg bound

The exterior branch of the original
[Dirichlet kernel](../scripts/holographic_bulk_regulated_quantum_ward.py)
is exactly

~~~text
qhat_b(z,p)=N fhat_b(p) exp(-pz) Phi(p),
Phi(p)=integral_0^R s tau(s) sinh(ps)/(ps) ds,  p=|p|,
Phi(0)=1,                     partial_z qhat_b=-p qhat_b.
~~~

Here L=sqrt(z)q is the canonical scalar leg, as in
[ContinuumCollar](../scripts/holographic_bulk_continuum_collar.py).
The apparent quotient at p=0 is continuous. Angular inversion gives,
without requiring f_b to be radial,

~~~text
q_b(z,X)=alpha integral d2Y f_b(Y)
                 integral_0^infinity p exp(-pz) Phi(p) J0(p|X-Y|) dp.
~~~

For real u and x>=0 the needed inequalities are

~~~text
|J0(u)|<=1,       0<=1-J0(u)<=u^2/4,       |J1(u)|<=|u|/2,
1<=sinh(x)/x<=exp(x),
0<=sinh(x)/x-1<=x^2 exp(x)/6.
~~~

For the first two, use J0(u) as the angular average of cos(u cos(theta))
and 0<=1-cos(v)<=v^2/2. Differentiating that angular formula gives
J1(u) as the average of cos(theta)sin(u cos(theta)); |sin(v)|<=|v|
then gives the factor 1/2. Finally,
sinh(x)/x=integral_0^1 cosh(tx)dt, and
cosh(y)-1<=y^2 exp(y)/2 gives the factor 1/6 after integrating t^2.
These arguments cover zero by continuity.

Let theta2=integral s^3 tau(s) ds<=R^2. Positivity gives

~~~text
Phi(p)<=exp(pR),
0<=Phi(p)-1<=theta2 p^2 exp(pR)/6.
~~~

Subtract one using
Phi J0-1=(Phi-1)J0+(J0-1), and use
integral_0^infinity p^n exp(-ap)dp=n!/a^(n+1). This proves the
slightly sharper exact bounds

~~~text
q0=alpha m_b/z^2,             u0=-2alpha m_b/z^3,

|q_b-q0| <= alpha [m_b theta2/a^4+(3/2)mu2_b(X)/z^4]
         <= alpha [m_b R^2+(3/2)mu2_b(X)]/a^4 = e0,

|q_b,z-u0| <= alpha [4m_b theta2/a^5+6mu2_b(X)/z^5]
           <= 4alpha [m_b R^2+(3/2)mu2_b(X)]/a^5 = e1.
~~~

The second result uses the exact differentiated Fourier representation,
not differentiation of an inequality or an unspecified O term.

Differentiating J0(p|X-Y|), applying the J1 bound, and using Cauchy-Schwarz
with the positive measure f_b(Y)d2Y proves

~~~text
integral |X-Y| f_b(Y)d2Y <= sqrt(m_b mu2_b(X)),

|grad_X q_b| <= (alpha/2) sqrt(m_b mu2_b(X))
                            integral p^3 exp(-ap)dp
             =3alpha sqrt(m_b mu2_b(X))/a^4 = v,

|grad_X q_b,z| <= (alpha/2) sqrt(m_b mu2_b(X))
                              integral p^4 exp(-ap)dp
               =12alpha sqrt(m_b mu2_b(X))/a^5 = h.
~~~

For the full spatial Hessian, use Fourier inversion, |fhat_b|<=m_b,
and ||p tensor p||_F=p^2:

~~~text
|Hess_X q_b|_F <= N m_b integral d2p/(2pi)^2 p^2 exp(-ap)
               =6alpha m_b/a^4 = H.
~~~

There is no extra sqrt(2) in H. All five candidate constants are therefore
valid exact inequalities for every z>R. Replacing mu2_b(X) everywhere by
mubar2_b makes them uniform on the mask support.

The proof is in the original positive center representation. A complete
real orthogonal rotation g_alpha=sum_b sqrt(j_b)V_balpha f_b preserves
the summed quadratic stress and sum_alpha (integral g_alpha)^2=M2.
It does not make each rotated mode nonnegative or of mass at most one.
Mode truncation and imperfect orthogonality require separate error bounds.

## 3. Stress envelopes and the actual asymptotic orders

The [canonical stress](../scripts/holographic_bulk_heat_realspace.py) has
mass squared -3/4 and coefficient -sqrt(2). The spatial preparation
components vanish identically. With v_actual=grad q, u=q_z, and
D(v)=v tensor v-I|v|^2/2, direct substitution of L=sqrt(z)q gives

~~~text
A_b=-sqrt(2) z D(v_actual)
       +I/sqrt(2) [z u^2+q u-q^2/(2z)],

|D(v_actual)|_F=|v_actual|^2/sqrt(2),
|grad D(v_actual)|_F=sqrt(2)|v_actual| |Hess q|_F.
~~~

Putting q=q0 and u=u0 gives

~~~text
z u0^2+q0 u0-q0^2/(2z)=(3/2)alpha^2 m_b^2/z^5,

a0_b=3sqrt(2)m_b^2/(8pi),
a0=sum_b j_b a0_b=3sqrt(2)M2/(8pi),
M2=sum_b j_b m_b^2.
~~~

Thus a0 is the coefficient of each diagonal component, not the trace
or Frobenius norm. In particular |a0 I|_F=sqrt(2)|a0|.

Write deltaq=q-q0 and deltau=u-u0. The scalar difference is exactly

~~~text
z(2u0 deltau+deltau^2)
 +q0 deltau+u0 deltaq+deltaq deltau
 -(2q0 deltaq+deltaq^2)/(2z).
~~~

The Frobenius norm of I/sqrt(2) is one. Triangle inequalities therefore
give precisely the proposal's

~~~text
|A_b-a0_b I/z^5|_F <= r_b(z)
 =z v^2+z(2|u0|e1+e1^2)
   +q0 e1+|u0|e0+e0 e1+(2q0 e0+e0^2)/(2z).
~~~

For the derivative, the leading tensor is constant in X. Differentiating
the exact stress, using the identity for grad D, and bounding
|q|<=q0+e0, |u|<=|u0|+e1 gives precisely

~~~text
|grad_X(A_b-a0_b I/z^5)|_F <= d_b(z)
 =2z v H+2z(|u0|+e1)h+(|u0|+e1)v
                +(q0+e0)h+(q0+e0)v/z.
~~~

Neither formula is missing an off-diagonal or derivative-index factor.
When writing r_b(z),d_b(z) as functions of z alone, the uniform mubar2_b
convention from section 1 is essential.

For a fixed window, e0,v,H=O(z^-4) and e1,h=O(z^-5), while
q0=O(z^-2), u0=O(z^-3). Every term in both stress envelopes is
O(z^-7) or O(z^-9). Hence

~~~text
r(z)=sum_b j_b r_b(z)=O(z^-7),
d(z)=sum_b j_b d_b(z)=O(z^-7).
~~~

The derivative order O(z^-7) is generally the correct order, despite the
extra spatial derivative. To see the structure explicitly, the original
Gaussian-dominated source has all needed moments, and expansion of the
same absolutely controlled polar integral gives

~~~text
c_b=alpha m_b,
b_b(X)=alpha [m_b theta2-(3/2)mu2_b(X)],
w_b(X)=grad b_b=-3alpha(m_b X-B_b),

q_b=c_b z^-2+b_b(X) z^-4+O(z^-6),
q_b,z=-2c_b z^-3-4b_b(X) z^-5+O(z^-7),
grad q_b=w_b(X) z^-4+O(z^-6),

A_b=a0_b I z^-5
       +[-sqrt(2)D(w_b)+(9/sqrt(2))c_b b_b I] z^-7
       +O(z^-9).
~~~

These expansions are uniform on a fixed compact window. For example,
|J0(u)-1+u^2/4|<=u^4/64 and the analogous fourth-order exponential
Taylor remainder, together with finite fourth source moments, bound the
scalar remainder by O((z-R)^-6). Differentiated integral formulas give
the indicated derivative remainders. The next stress coefficient is
generically a nonconstant quadratic polynomial in X. Its gradient need
not gain another power of z. No symmetry of the center distribution is
needed to eliminate an alleged z^-3 scalar term: the radial multiplier
and angular Bessel expansion already contain only even powers of p.

Let E(z,X)=A(z,X)-a0 I/z^5, and P A=I tr(A)-A. In two spatial
dimensions P is a Frobenius isometry and commutes with spatial derivatives.
The remainder moment W is

~~~text
W=chi kappa integral_Z^infinity z P E(z) dz,

||W||_2 <= |kappa| c0 integral_Z^infinity z r(z) dz,

||grad W||_2 <= eta_Z
 =|kappa| integral_Z^infinity z[c0 d(z)+c1 r(z)]dz
 =O(Z^-5).
~~~

This proves the proposal's masked moment-gradient rate, including the
mask derivative. It also proves the same O(Z^-5) rate for the moment
itself. The mask must not be omitted when differentiating.

An exact bound requiring no numerical integration follows directly.
For fixed constants in these envelopes and any z>=Z>R,

~~~text
r(z)<=(Z/z)^7 r(Z),         d(z)<=(Z/z)^7 d(Z),

||W||_2 <= |kappa| c0 Z^2 r(Z)/5,
eta_Z <= |kappa| Z^2[c0 d(Z)+c1 r(Z)]/5.
~~~

Indeed, after writing a=z(1-R/z), each monomial in z^7 r_b(z) or
z^7 d_b(z) is a positive constant times (1-R/z)^-k, possibly multiplied
by z^-2. It is nonincreasing. This turns the rate into a genuine
all-z>=Z envelope; an asymptotic statement alone would not do so.
The constants depend on the spatial window and do not certify spatial
exhaustion or a joint window/radial limit.

## 4. Exact volume correction, including reflection and both masks

These identities are for the windowed functional implemented by
[the rectangular code](../scripts/holographic_bulk_mean_rectangular.py).
They do not assert that multiplying the stress by chi preserves its Ward
identity or yields a complete physical source.

Define the reflection matrix S=diag(1,-1) and tensor reflection
(Rcal A)(X)=S A(SX) S. This is exactly reversal of the y coordinate
and reversal of the xy tensor component in the code. It commutes with P.
The radial mask satisfies chi(SX)=chi(X).

Put F_-=chi A_-, F_+=Rcal F_-, and

~~~text
Q=Q_-^Z=kappa integral_0^Z z P F_-(z) dz,
Q_+^Z=Rcal Q,
K(z,t)=min(z,t)/max(z,t),

V(F_-,F_+)=-kappa integral dz dt K(z,t)
                                  integral F_-(z):P F_+(t) d2X.
~~~

For the model exterior A_-=A_+=a0 I/z^5 at z>Z, the added moments on
both caps are exactly T=tau0 chi I with tau0=kappa a0/(3Z^3), since
P I=I. There is no extra factor two from constructing two caps.

For one retained/tail rectangle, K(z,t)=z/t, tr(P A)=tr(A), and
integral_Z^infinity t^-6 dt=1/(5Z^5). Its contribution is

~~~text
-a0/(5Z^5) integral chi tr(Q) d2X.
~~~

The other rectangle has the reflected Q. Change variables X->SX to
obtain the same real integral. Since Q already includes chi, this
overlap contains both required mask factors; replacing it by
integral tr(Q) would be wrong.

The tail square has the exact scalar integral

~~~text
integral_Z^infinity dz dt K(z,t) z^-5 t^-5
 =2 integral_Z^infinity dt t^-6 integral_Z^t dz z^-4
 =Z^-8/20.
~~~

It is counted once as a square; the factor two here partitions that
square into its triangles. Since I:P I=I:I=2, the result is exactly

~~~text
delta V_mono
 =-2a0/(5Z^5) integral chi tr(Q) d2X
  -kappa a0^2 c0^2/(10Z^8).
~~~

The sign and both coefficients in the proposal are correct.

## 5. Exact conformal-boundary correction and the annular overlap

For p!=0, define

~~~text
Pi(p)=I-p tensor p/p^2
     =(1/p^2) [[p_y^2,-p_x p_y],[-p_x p_y,p_x^2]],
Pi:I=1,                       |Pi|_F=1,

B(U,V)=1/(2kappa) integral d2p/(2pi)^2
                p^2 conjugate(Pi:Uhat) (Pi:Vhat).
~~~

The retained boundary functional is B(Q,Rcal Q), with real nonzero
kappa (the code uses 8pi). The form is real symmetric on real tensors,
and B(Rcal U,Rcal V)=B(U,V). Because Rcal T=T, its two mixed
increments are equal.

The monopole overlap is exactly

~~~text
I_Qchi=integral d2p/(2pi)^2 p^2 conjugate(Pi:Qhat) chihat
     =integral [-Qxx chi_yy+2Qxy chi_xy-Qyy chi_xx] d2X.
~~~

This follows from
p^2 Pi:Qhat=p_y^2 Qhat_xx-2p_x p_y Qhat_xy+p_x^2 Qhat_yy
and Parseval. The signs and the factor 2 on Qxy are correct.
For the real fields here I_Qchi is real. The Hessian of this smooth,
constant-inside/constant-outside mask is supported in the closed
transition annulus 4<=|X|<=6; there are no surface delta functions.
Within it, a convenient exact expression is

~~~text
chi_ij=chi''(r) X_i X_j/r^2
          +(chi'(r)/r)(delta_ij-X_i X_j/r^2),  r=|X|.
~~~

The whole monopole boundary increment is therefore

~~~text
delta C_mono
 =tau0 I_Qchi/kappa+tau0^2 c1^2/(2kappa)
 =a0 I_Qchi/(3Z^3)+kappa a0^2 c1^2/(18Z^6).
~~~

In particular the leading moment has Frobenius gradient norm
sqrt(2)|tau0|c1, but its projected Fourier norm is only |tau0|c1.
Confusing these two norms would incorrectly insert a factor two in the
tail/tail boundary term. The proposal has the correct projected factor.

The value assigned to Pi at the isolated point p=0 does not affect this
continuous integral; its p^2-weighted contribution vanishes. This does
not authorize deletion of the scalar zero mode in a fixed periodic box.
A spatial constant multiplied by chi has nonzero Fourier components.

For finite arrays, exact discrete versions of these identities use the
same discrete Fourier measure and the spectral derivative of the sampled
mask. Sampling the analytic chi_ij is not automatically that spectral
derivative, and its equality with the FFT expression is a convergence
question. The proposed comparison is a useful finite diagnostic, not a
proof of continuum integration accuracy. Also, multiplication by chi does
not commute with Pi: Q must be masked before projection.

The conformal-boundary functional reviewed here is not the modular QES
charge. The mask and model-spliced tail do not by themselves complete a
physical volume/surface calculation.

## 6. What a quantified remainder would actually bound

The preceding identities integrate the model tail exactly. They become
an error-controlled replacement for the true exterior only when combined
with a remainder estimate and retained-field error control. Here are
explicit conditional inequalities, with no numerical certificate implied.

Let N_Z=integral_0^Z z ||F_-(z)||_2 dz refer to the true retained field.
The two reflected caps have equal norms. With

~~~text
e(z)=c0 r(z),              ||chi E(z)||_2<=e(z),
ell(z)=C_l z^-5,           C_l=sqrt(2)|a0|c0,
C_e=c0 Z^7 r(Z),           e(z)<=C_e z^-7 for z>=Z,
~~~

bilinearity, Cauchy-Schwarz in X, and |P U|_F=|U|_F give

~~~text
|V_true-V_model| <= |kappa| [
  2N_Z integral_Z^infinity e(t)/t dt
 +2 integral_Z^infinity dz dt K(z,t) ell(z)e(t)
 +  integral_Z^infinity dz dt K(z,t) e(z)e(t)].
~~~

The general power integral, for beta,gamma>1, is

~~~text
integral_Z^infinity dz dt K(z,t) z^-beta t^-gamma
 =(1/beta+1/gamma) Z^(2-beta-gamma)/(beta+gamma-2).
~~~

This follows by integrating each triangle with its own outer exponent.
It gives, without any field integration,

~~~text
|V_true-V_model| <= |kappa| [
  2N_Z C_e/(7Z^7)
 +12 C_l C_e/(175Z^10)
 +C_e^2/(42Z^12)].
~~~

Thus the volume replacement error has an O(Z^-7) bound when retained
norms remain bounded; this is distinct from the O(Z^-5) moment-gradient
remainder. These powers are not claims about the numerical size at Z=4.

For the boundary functional define the projected seminorm

~~~text
D_Pi(U)^2=integral d2p/(2pi)^2 p^2 |Pi:Uhat|^2
        <=||grad U||_2^2.
~~~

Writing the true full moment as Q+T+W, reflection symmetry gives

~~~text
|C_true-C_model|
 <=[2 D_Pi(Q+T) eta_Z+eta_Z^2]/(2|kappa|),

D_Pi(Q+T)<=D_Pi(Q)+|tau0|c1
         <=||grad Q||_2+|tau0|c1.
~~~

This is an O(Z^-5) bound for bounded retained seminorm. It controls
replacement of the exterior while holding the true retained interior
fixed. Using sampled Q or sampled N_Z adds an independent interior error;
the formulas do not remove that obligation.

## 7. Normalization and coefficient errors: necessary corrected formulas

The exact unit radial moment is a mathematical normalization, not an
automatic property of every implemented kernel. For any positive radial
measure with

~~~text
nu=integral s tau(s) ds != 1,
~~~

the same proofs hold with q0,u0,e0,e1,v,h,H all multiplied by nu,
and a0,r_b,d_b multiplied by nu^2. In particular the correct leading
coefficient is

~~~text
a0(nu)=3sqrt(2) nu^2 sum_b j_b m_b^2/(8pi).
~~~

For the stored CollarWeight normalization Zhat_w, exact integration of
its resulting profile would give nu=rho=Z_w/Zhat_w. The code instead also
quadratures the derivative kernel. In exact arithmetic that positive
radial atomic rule has

~~~text
nuhat=sum_n measure_n s_n tauhat(s_n).
~~~

It has the same estimates relative to its own leading coefficient,
using nuhat. Normalizing sum measure_n what(s_n) to one does not prove
nuhat=1: integration by parts is an exact integral identity, not an
identity of these two quadrature sums. A positive atomic rule bounds its
own approximate continuum kernel, not its discrepancy from the intended
kernel. Uniform scaling by rho multiplies legs by rho, stress and
moments by rho^2, and a quadratic response by rho^4.

The [polar pilot](../scripts/holographic_bulk_nonperiodic_exterior.py)
uses cap-transform order 64 for its legs and order 96 for the masses
in its reported a0. It uses radial-kernel order 36. Consequently its
reported decimal coefficient is not automatically the exact leading
coefficient even of its approximate kernel. That coefficient, before
momentum quadrature, would instead be

~~~text
a0_implemented
 =3sqrt(2) nuhat^2 sum_b j_b (mhat_b,64)^2/(8pi).
~~~

This is a formula for an approximate target, not a new numerical
evaluation or a claim that the discrepancy is large. Radial, cap-transform,
center, and momentum quadrature errors still require bounds. In exact
arithmetic the cap-transform quadrature can be viewed as a positive
half-line measure plus positive transition atoms; it is not pointwise
dominated by the continuous Gaussian at those atoms. Its own masses
and moments, or certified discrepancies from the exact ones, must be
used. The Gaussian moment inequality in section 1 is for the original
continuous f_b.

For fixed exact nonnegative j_b and mass estimates satisfying
|m_b-mhat_b|<=epsilon_b, a simple coefficient bound at nu=1 is

~~~text
|a0-ahat0|
 <=3sqrt(2)/(8pi) sum_b j_b
                  [2|mhat_b|epsilon_b+epsilon_b^2].
~~~

Errors in center weights or continuum center quadrature are additional;
source8 is not the continuum center integral merely because every one
of its 128 modes is retained.

More generally let delta_a=a0-ahat0, where a0 is the intended exact
coefficient. The following corrections are indispensable when the
actual subtraction uses ahat0:

~~~text
|A-ahat0 I/z^5|_F <= r(z)+sqrt(2)|delta_a|/z^5,
|grad_X(A-ahat0 I/z^5)|_F <= d(z).

Q_true_full-[Q+ kappa ahat0 chi I/(3Z^3)]
 =W+kappa delta_a chi I/(3Z^3),

||Q_true_full-[Q+ kappa ahat0 chi I/(3Z^3)]||_2
 <= |kappa| c0 integral_Z^infinity z r(z)dz
       +sqrt(2)|kappa delta_a|c0/(3Z^3),

||grad{Q_true_full-[Q+ kappa ahat0 chi I/(3Z^3)]}||_2
 <=eta_Z+sqrt(2)|kappa delta_a|c1/(3Z^3).
~~~

For the projected seminorm the last extra term has no sqrt(2).
Thus a fixed nonzero coefficient discrepancy retains a slower O(Z^-3)
contribution to the masked moment-gradient error. The O(Z^-5) assertion
is valid for subtraction of the exact monopole, or for a coefficient
error separately reduced to O(Z^-2) on the scale of the cutoff. Simply
inserting the reported decimal into the ideal remainder bound would
be invalid. The proposal acknowledges normalization treatment as open;
these equations make its effect explicit.

Complete orthogonal mode rotation preserves M2 and cannot fix mass,
kernel, or center-quadrature errors. Finite FFT sums do not inherit
continuous inversion constants either. As the completed tail review
shows, a fixed scalar box with its nonzero scalar zero coefficient has
a different, O(z^-1), stress tail and divergent z-weighted moments.
Monopole subtraction based on the continuum z^-5 tail does not repair it.

## 8. Status of finite diagnostics and final disposition

The existing [polar report](../data/derived/holographic-bulk-nonperiodic-exterior-v1/report.json)
records a0=0.0052227399376161155, 12 sampled locations, passing finite
gates, exterior_integrated=false, and global_error_certified=false.
Those fields were read, not independently rerun. The
[tail results](holographic_bulk_mean_tail_results_20261024.md) report
the large-z comparisons and the retained periodic-grid proxy
D4=2.79211403250; the
[window results](holographic_bulk_mean_window_results_20261024.md)
report the boundary pairing near -7.382713700782e-6. None supplies a
rigorous continuum N_Z, D_Z, coefficient interval, or quadrature error.

The observation that norm estimates can lose cancellation is correct.
However, a small B(Q,Rcal Q) does not bound I_Qchi. For an explicit
counterexample to that possible inference, take

~~~text
Q=(chi+psi)I,
psi smooth, compactly supported in |X|<4, and odd under y reflection,
||grad psi||_2=||grad chi||_2=c1>0.
~~~

Reflection parity makes the mixed terms vanish. Since Pi:I=1,

~~~text
B(Q,Rcal Q)=(||grad chi||_2^2-||grad psi||_2^2)/(2kappa)=0,
I_Qchi=||grad chi||_2^2=c1^2>0.
~~~

This is a functional counterexample, not a claim about the actual retained
source. It explains why the quoted small reflected pairing cannot establish
the numerical utility of the proposed subtraction; the actual annular
overlap and its errors must be evaluated.

**Disposition:** accept all displayed candidate inequalities and model-tail
overlap coefficients under the exact fixed-regulator, fixed-window
continuum hypotheses above. Use uniform source moments for a window norm.
Keep coefficient/normalization error, interior field error, source-center
quadrature, momentum and spatial integration, and spatial exhaustion
separate. The stronger remainder is analytically established for the exact
subtraction; no corrected response value, adopted numerical tail
correction, physical modular volume/surface result, or integrated
certificate is supplied by this review.

Validation used the displayed analytic proofs, small exact rational checks of
stress and radial-integral coefficients, and unchanged-input hash checks.
No existing numerical control was rerun.

Input identity at review time:

~~~text
docs/holographic_bulk_mean_monopole_next_20261024.md
SHA256 b20697ac219d092fa3595955acd83b5abd7e488d16c1925de1d093b12db9e26a

docs/holographic_bulk_mean_tail_review_20261024.md
SHA256 fb57a305e65eb855e549395dfcab05e53a7f12d83cb74d5fb32135a7fc16e3e3
~~~
