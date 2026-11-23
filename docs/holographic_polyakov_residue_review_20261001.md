# Stress residues and Polyakov scalar projection: independent review

Date: 2026-10-01.

## Result and scope

The proposed fixed-v stress-block coefficients and Mellin residues are
correct for every integer m >= 1. The m = 0 residue has the proposed
polynomial, but its inverse requires a shrinking-strip prescription. A
quadratic term that vanishes pointwise with the regulator cannot be
discarded before the Barnes integral. Keeping it reproduces the complete
leading coefficient T0(v), with the required normalization.

At D = 3/2, independently projecting the bare pole construction, retaining
all three pairings and the pinching contribution, gives

\[
K_{\rm bare}=-\frac{45}{4},\qquad
a_{\rm bare}=-\frac{237}{8}+18\log2+\frac{144L}{\pi}.
\]

Half-cyclic assembly supplies the full-amplitude constant
b_P = -192/pi^2. Its scalar projection is delta K = 6 and
delta a = 6(5 - 8 log 2). Consequently,

\[
\boxed{K_P=-\frac{21}{4},\qquad
a_P=\frac38+\frac{144L}{\pi}-30\log2,\qquad
I_P=\frac{213}{8}+\frac{144L}{\pi}-72\log2.}
\]

The stress block, the inverse-kernel conventions, and the prescribed
half-cyclic assembly are inputs. The old complete exchange amplitude and
its scalar target values are not used to derive these results. The older
[scalar finite-coefficient document](holographic_scalar_finite_argument_20261001.md)
supplies coefficient conventions; its Barnes projection method and the
positive-integral certificate are shared mathematical infrastructure.
This review is not an independent full two-variable inverse-Mellin
quadrature.

This review independently establishes the exact-d=2 residues and scalar
projection. Its local pinch regulator alone does not establish convergence
of a complete dimensionally regulated cyclic amplitude or interchange of
its regulator, pole sum, and inverse integrals. Those questions are covered
by Sections 6-8 of the finalized
[dimensional-limit review](holographic_polyakov_limit_review_20261001.md),
which establishes the locally uniform channelwise full inverse plus pinch.
That proof is outside this review's independent certification; it is not
a globally missing result. No physical action change, new interaction,
or novelty claim follows from this review.

## 1. Conventions and normalization

Use upward contours and the reduced inverse kernel specified in the
[Mellin conventions](holographic_mellin_inverse_argument_20261001.md):

\[
\int\frac{ds\,dt}{(4\pi i)^2}
 u^{t/2}v^{-(s+t)/2}
 \Gamma(D-t/2)^2\Gamma(-s/2)^2\Gamma((s+t)/2)^2 M(s,t).
\]

Here M denotes the normalized Mellin coefficient appearing in this
kernel. Define alpha = -s/2, q = t/2, beta = q - alpha. In these variables
the kernel is

\[
\int\frac{d\alpha\,d\beta}{(2\pi i)^2}
u^{\alpha+\beta}v^{-\beta}
\Gamma(\alpha)^2\Gamma(\beta)^2
\Gamma(D-\alpha-\beta)^2.
\]

Write the lowest scalar contribution on the diagonal as

\[
F_1(z,z)-T(z,z)=z^3[2K\log z+a]+o(z^3),\qquad D=\frac32.
\]

Thus K is also the coefficient of u^D log u at v = 1, since u = z^2.
There is no additional factor of two in converting that coefficient to K.

## 2. Euler integral and the root sum

Start only from the Ward-normalized block

\[
T(u,v)=\frac{D^2}{3}[k(z)+k(\bar z)],\qquad
k(w)=w^2{}_2F_1(2,2;4;w),
\quad z\bar z=u,\quad z+\bar z=1+u-v.
\]

The two roots are algebraic variables; the bar need not denote complex
conjugation during analytic continuation. All branches below start at
u = 0 with v > 0 and continue from that analytic germ.

[Euler's integral](https://dlmf.nist.gov/15.6.E1), followed by integration
by parts, gives

\[
\begin{aligned}
k(w)&=6\int_0^1\frac{x(1-x)w^2}{(1-wx)^2}\,dx
     =12I(w)-6\log(1-w),\\
I(w)&=\int_0^1\log(1-wx)\,dx
     =-1-\frac{1-w}{w}\log(1-w).
\end{aligned}
\]

The expression for I has a removable singularity at w = 0. Introduce

\[
A_v(x)=1-(1-v)x=1-x+vx,\qquad
\beta_v(x)=\frac{x(1-x)}{A_v(x)}.
\]

The product of the two Euler denominators is

\[
(1-zx)(1-\bar z x)
=1-(1+u-v)x+ux^2=A_v(x)-ux(1-x).
\]

Since (1-z)(1-bar z) = v, the root sum therefore gives

\[
T(u,v)=4D^2\int_0^1\log[A_v(x)-ux(1-x)]\,dx-2D^2\log v.
\]

In particular,

\[
\begin{aligned}
T_0(v)&=\frac{D^2}{3}k(1-v)
=2D^2\left[\frac{v+1}{v-1}\log v-2\right],\\
T(u,v)-T_0(v)&=4D^2\int_0^1\log[1-u\beta_v(x)]\,dx.
\end{aligned}
\]

The first formula is understood by continuity at v = 1, where T0 = 0.
Its Taylor expansion starts at D^2(1-v)^2/3.

Expanding the last logarithm proves, without a finite-m ansatz,

\[
\begin{aligned}
C_m(v)&=-\frac{4D^2}{m}\int_0^1\beta_v(x)^m\,dx\\
&=-4D^2\frac{\Gamma(m)\Gamma(m+1)}{\Gamma(2m+2)}
{}_2F_1(m,m+1;2m+2;1-v),\qquad m\ge1.
\end{aligned}
\]

For real nonzero D and v > 0 these coefficients are negative. At v = 1
the same integral gives C1 = -2D^2/3 and C2 = -D^2/15; there is no
singular continuation at that point. For v > 1, A_v is still strictly
positive. The Euler integral defines the real continuation of the
hypergeometric expression even when its power series in 1-v does not
converge.

## 3. Exact radius, continuation, and remainder

For every fixed v > 0, beta_v is nonnegative and has a unique maximum at

\[
x_* = \frac{1}{1+\sqrt v},\qquad
\beta_v(x_*)=\frac{1}{(1+\sqrt v)^2}=\frac1R.
\]

For |u| < R the logarithmic series is uniformly absolutely convergent
under the integral. If terms through u^N are retained, then

\[
\left|T-T_0-\sum_{m=1}^N u^m C_m\right|
\le \frac{4D^2\rho^{N+1}}{(N+1)(1-\rho)},
\qquad \rho=\frac{|u|}{R}<1.
\]

Here D is real; replace D^2 in an absolute bound by |D|^2 if needed.
The logarithmic integral also defines continuation on the u plane cut
along [R,infinity). Its first zero on the integration interval occurs
at u = R, x = x_*. Although the logarithmic zero is integrable, its
u derivative is singular there. More explicitly, Laplace's method gives

\[
C_m(v)\sim
-\frac{4D^2\sqrt\pi\,v^{1/4}}{1+\sqrt v}
R^{-m}m^{-3/2}.
\]

Thus the Taylor radius is exactly R for D != 0, and the series is also
absolutely convergent on |u| = R, although the displayed geometric tail
bound does not apply there. The other discriminant point,
u = (1-sqrt(v))^2, is a removable collision of the two roots in the
symmetric sum. It does not limit this Taylor series. These statements
are for fixed positive v, not a uniform v -> 0 result.

## 4. Mellin reconstruction for every m >= 1

This step derives the residue polynomial from C_m rather than testing
one borrowed from an exchange amplitude. In the strip 0 < Re b < m,
take the Mellin transform in v. Absolute convergence permits the two
beta integrals:

\[
\begin{aligned}
\widehat C_m(b)
&=\int_0^\infty v^{b-1}C_m(v)\,dv\\
&=-\frac{4D^2}{m\Gamma(m)}\Gamma(b)\Gamma(m-b)
\int_0^1x^{m-b}(1-x)^b\,dx\\
&=-\frac{4D^2}{m!(m+1)!}
\Gamma(b)\Gamma(b+1)\Gamma(m-b)\Gamma(m+1-b).
\end{aligned}
\]

Set s = 2b - 2m. Then s(s+2m) = -4b(m-b), and inverse Mellin
transformation gives

\[
C_m(v)=\frac{D^2}{m!(m+1)!}
\int_{-2m<\Re s<0}\frac{ds}{4\pi i}
v^{-(s+2m)/2}\Gamma(-s/2)^2\Gamma((s+2m)/2)^2s(s+2m).
\]

Closing an upward t contour to the right is clockwise. Together with
dt/(4 pi i) = (1/2)dt/(2 pi i), this produces minus one half of the
t residue. A pole with residue Q_m(s) at t = 2m consequently contributes
the same s integral with multiplier -Gamma(D-m)^2 Q_m(s)/2.
Comparison fixes

\[
\boxed{
Q_m(s)=-\frac{2D^2}{\Gamma(D-m)^2m!(m+1)!}s(s+2m)
=-\frac{2D^2}{\Gamma(D)^2}
\frac{(1-D)_m^2}{m!(m+1)!}s(s+2m).}
\]

The gamma conversion follows from
Gamma(D)/Gamma(D-m) = (-1)^m(1-D)_m. Both the sign and the factor two
are fixed by the contour and measure, not by matching a scalar target.
The s-variable change introduces no further factor because
ds/(4 pi i) = db/(2 pi i).

Start at generic noninteger D. At integer D, apparent zero residues can
meet divergent external gamma weights and coincident double-trace poles.
Take the generic-D limit of the combined integrand before interpreting
these degeneracies. D = 3/2 has no such collision.

## 5. The m = 0 shrinking-strip prescription

At m = 0 the strip -2m < Re s < 0 has zero width. Neither a literal
straight-contour integral in this strip nor setting the answer to zero
is legitimate. The following construction supplies a local prescription
using the block's quadratic vanishing at v = 1.

For epsilon > 0, put t = 2 epsilon and choose the symmetric monic
quadratic

\[
P_\epsilon(s)=s(s+2\epsilon)+a_\epsilon,\qquad
a_\epsilon=\frac{2\epsilon^2(\epsilon+1)}{2\epsilon+1}.
\]

Let b = (s+2 epsilon)/2 and define

\[
B_\epsilon(v)=\int_{0<c<\epsilon}\frac{db}{2\pi i}
v^{-b}\Gamma(b)^2\Gamma(\epsilon-b)^2
\{4b(b-\epsilon)+a_\epsilon\},\qquad \Re b=c.
\]

To derive the constant, write W_epsilon(b) = Gamma(b)^2
Gamma(epsilon-b)^2 and denote its Barnes integral at v = 1 by angle
brackets. [Barnes' first lemma](https://dlmf.nist.gov/5.13.E3) gives

\[
\langle1\rangle=\frac{\Gamma(\epsilon)^4}{\Gamma(2\epsilon)},
\qquad
\frac{\langle b(\epsilon-b)\rangle}{\langle1\rangle}
=\frac{\epsilon^2(\epsilon+1)}{2(2\epsilon+1)}.
\]

Thus B_epsilon(1) = 0 fixes the displayed a_epsilon uniquely within
this symmetric monic quadratic ansatz. Symmetry under b -> epsilon-b
also gives B_epsilon'(1) = 0.

For a complete evaluation, set w = 1-v and expand
v^(-b) = sum_n (b)_n w^n/n!. Barnes' lemma yields

\[
\begin{aligned}
\langle(b)_n\rangle
&=\frac{\Gamma(\epsilon)^2\Gamma(\epsilon+n)^2}
        {\Gamma(2\epsilon+n)},\\
[w^n]B_\epsilon
&=\frac{a_\epsilon n(n-1)}{n!}
\frac{\Gamma(\epsilon)^2\Gamma(\epsilon+n)^2}
     {\Gamma(2\epsilon+n+2)}.
\end{aligned}
\]

The n = 0,1 coefficients vanish exactly. Summing the remaining series,
then continuing from |1-v| < 1 to v > 0, proves

\[
B_\epsilon(v)=c_\epsilon(1-v)^2
{}_2F_1(\epsilon+2,\epsilon+2;2\epsilon+4;1-v),
\quad
c_\epsilon=\frac{a_\epsilon\Gamma(\epsilon)^2
\Gamma(\epsilon+2)^2}{\Gamma(2\epsilon+4)}\longrightarrow\frac13.
\]

Define the regulated residue by
Q_epsilon(s) = -2D^2 P_epsilon(s)/Gamma(D-epsilon)^2. Multiplying its
inverse by the t-residue factor and external gamma weight gives

\[
-\frac12 u^\epsilon\Gamma(D-\epsilon)^2
\int\frac{ds}{4\pi i}v^{-(s+2\epsilon)/2}
\Gamma(-s/2)^2\Gamma((s+2\epsilon)/2)^2Q_\epsilon(s)
=D^2u^\epsilon B_\epsilon(v)\longrightarrow T_0(v).
\]

This limit is at fixed positive u,v. At the same time,
Q_epsilon(s) -> -2D^2 s^2/Gamma(D)^2 = Q0(s). The inverse and residue
limits agree when the shrinking contour and its polynomial are retained.

The small constant cannot be dropped: its contribution is
a_epsilon <1> = 4/epsilon + O(1), whereas the contribution of
4b(b-epsilon) is -4/epsilon + O(1). Their cancellation is essential.
Pointwise convergence of the polynomial does not justify interchanging
the limit and the pinched integral.

The script's `regulated_pinch` uses a smooth extra normalization. In its
notation h = epsilon and d = 2+2h,

\[
N(h)=\frac{d(d-1)\Gamma(d+2)}{16\Gamma(1+d/2)^4},
\qquad 4N(h)c_h=1.
\]

Consequently its finite-h expression is exactly
D^2 u^h (1-v)^2 2F1(h+2,h+2;2h+4;1-v)/3, with the same limit.
This checks that local normalization algebra. It is not a proof of the
full dimensionally regulated amplitude or its infinite-sum limit.

## 6. Half-cyclic assembly and the full constant

Define

\[
A=-\frac{2D^2}{\Gamma(D)^2},\qquad
w_m=\frac{(1-D)_m^2}{m!(m+1)!},\qquad
S_D(t)=\sum_{m\ge0}\frac{w_m}{t-2m}.
\]

The prescribed identical-field candidate is half the sum of the three
cyclic orderings, with capital Mellin variables S+T+U = 4D. At a pole
in a channel t, the two transverse residue arguments are s and -s-t.
Their average obeys the exact polynomial identity

\[
\frac{s(s+2m)+(-s-t)(-s-t+2m)}2
=s(s+t)+\frac{t(t-2m)}2.
\]

After division by t-2m, the second term is t/2. Summing over the three
channels gives (S+T+U)/2 = 2D. Hence the candidate is

\[
M_P=A\sum_{\rm channels}s(s+t)S_D(t)+b_P,
\qquad b_P=2DAW,\qquad
W=\sum_{m\ge0}w_m=\frac{\Gamma(2D)}{\Gamma(D+1)^2}.
\]

The last equality is Gauss summation. At D = 3/2,

\[
A=-\frac{18}{\pi},\qquad W=\frac{32}{9\pi},
\qquad \boxed{b_P=-\frac{192}{\pi^2}}.
\]

This is one constant in the full amplitude. It is not a constant to be
added independently to each of the three exchanges. A finite pole sum
obeys the same algebra with W replaced by its finite sum W_N; replacing
W_N by W while testing the finite-sum identity changes that identity.
For fixed Mellin variables away from poles, the sum converges at
D = 3/2 because w_m = O(m^-4).

## 7. Direct scalar residue and the derivative sign

Before the half-cyclic constant is added, one channel has bare Mellin
coefficient

\[
M_{\rm bare}(\alpha,\beta)
=g\alpha\beta S_D(2q),\qquad
g=\frac{8D^2}{\Gamma(D)^2},\qquad q=\alpha+\beta.
\]

At v = 1, Barnes' lemma gives

\[
J(q)=\frac{\Gamma(q)^4}{\Gamma(2q)},\qquad
\int\frac{d\alpha}{2\pi i}
\Gamma(\alpha)^2\Gamma(q-\alpha)^2\alpha(q-\alpha)
=J(q)\,T(q),\qquad
T(q)=\frac{q^2(q+1)}{2(2q+1)}.
\]

Thus the remaining q-integrand is u^q Gamma(D-q)^2 A0(q), where
A0(q) = g J(q) T(q) S_D(2q). With delta = q-D,

\[
\Gamma(D-q)^2=\delta^{-2}+2\gamma_E\delta^{-1}+O(1).
\]

Closing the upward q contour right subtracts the residue. Since the
q measure is dq/(2 pi i), its contribution is

\[
-u^D\{A_0(D)\log u+A_0'(D)+2\gamma_E A_0(D)\}.
\]

Therefore K_direct = -A0(D) and
a_direct = -A0'(D) - 2 gamma_E A0(D). The positive sign of 2 gamma_E
inside the subtracted residue follows from squaring Gamma(-delta).

Differentiate in q with the external parameter D held fixed. Gauss sums
give

\[
\begin{aligned}
S_D(2D)&=\frac{\Gamma(2D)}{D^2(D+1)\Gamma(D)^2},\\
\left.\frac{d}{dq}S_D(2q)\right|_{q=D}
&=-\frac12\sum_{m\ge0}\frac{w_m}{(D-m)^2}
=-\frac{\Gamma(2D+2)}{2D^2\Gamma(D+2)^2}.
\end{aligned}
\]

For example, the second sum uses
(-D)_m/(1-D)_m = D/(D-m), reducing it to
D^-2 2F1(-D,-D;2;1). Differentiating the first displayed diagonal
gamma expression with respect to D would also differentiate the weights
and is not the derivative required by the q pole.

At D = 3/2 the ingredients are

\[
\begin{gathered}
g=72/\pi,\quad J=\pi^2/32,\quad T=45/64,\quad
S_D(2D)=64/(45\pi),\quad \partial_q S_D(2q)=-1024/(675\pi),\\
\frac{J'}J=5-2\gamma_E-8\log2,\qquad
\frac{T'}T=\frac{37}{30},\qquad
\frac{\partial_qS_D(2q)}{S_D(2q)}=-\frac{16}{15},\\
A_0(D)=\frac94,\qquad
\frac{A_0'(D)}{A_0(D)}=\frac{31}{6}-2\gamma_E-8\log2.
\end{gathered}
\]

It follows that

\[
\boxed{K_{\rm direct}=-\frac94,\qquad
a_{\rm direct}=-\frac{93}{8}+18\log2.}
\]

There is no hidden stress descendant in this finite scalar coefficient.
At u = z^2, v = (1-z)^2, the independently derived stress terms give

\[
T_0(v)=\frac{4D^2}{3}(z^2+z^3)+O(z^4),\qquad
uC_1(v)=-\frac{2D^2}{3}(z^2+z^3)+O(z^4).
\]

Their sum is the complete diagonal stress block through z^3. Terms with
m >= 2 start at z^4. Subtracting the complete stress block therefore
leaves the q = D result above unchanged at the scalar order.

## 8. Crossed beta residue and the pinching contribution

The three pairings are
E(u,v) + (u/v)^D E(v,u) + u^D E(1/u,v/u). Within-pair symmetry rewrites
the last term as u^D E(1/v,u/v). At u = z^2, v = (1-z)^2, the two
crossed pairings have the same leading u^D coefficient, obtained from
E(1,u). Their O(z) argument and prefactor corrections affect only higher
orders than z^3, including their logarithms.

For the bare candidate, retain the m = 0 prescription as the explicit
term P(u) = T0(u). The fixed inverse for E(1,u) is

\[
P(u)+g\int\frac{d\alpha\,d\beta}{(2\pi i)^2}
u^{-\beta}\Gamma(\alpha)^2\Gamma(\beta)^2
\Gamma(D-\alpha-\beta)^2
\alpha\beta S_D(2\alpha+2\beta).
\]

For example, start with Re alpha = Re beta = 1/4 at D = 3/2 and shift
beta to -eta, where 0 < eta < 1/4. This crosses beta = 0 but not the
exchange locus alpha+beta = 0 or the first positive exchange pole.
The beta contour closes left for small u, so the crossed residue has a
positive sign. The remainder is suppressed by u^eta; gamma decay
controls the vertical integrations.

Although the Mellin polynomial vanishes at beta = 0, its linear term
multiplies a double gamma pole:

\[
\beta\Gamma(\beta)^2=\frac1\beta-2\gamma_E+O(\beta).
\]

Thus the beta residue of the bare inverse is gL, not zero, where

\[
L=\int\frac{d\alpha}{2\pi i}
\Gamma(\alpha)^2\Gamma(D-\alpha)^2\alpha S_D(2\alpha),
\qquad 0<\Re\alpha<\min(1,D).
\]

There is no bare logarithm from this simple beta pole. The logarithm
comes from the retained pinching term:

\[
P(u)=-2D^2\log u-4D^2+O(u|\log u|).
\]

Each crossed exchange therefore gives

\[
\boxed{K_{\rm cross}=-2D^2=-\frac92,\qquad
a_{\rm cross}=-4D^2+gL=-9+\frac{72L}{\pi}.}
\]

Discarding P removes the crossed logarithm altogether. Evaluating only
the Mellin polynomial at beta = 0 removes the finite term gL. These are
different failures, and neither can be repaired by matching a scalar
target value afterwards.

## 9. Shared Barnes functional and positive integral

The remaining L is obtained from the newly reconstructed w_m. The
method agrees with the existing scalar Barnes projection; it does not
use the old complete amplitude. Let
W(x) = sum_m w_m x^m = 2F1(1-D,1-D;2;x). For m >= 1 and Re alpha < 1,

\[
\frac1{\alpha-m}=-\int_0^1x^{m-\alpha-1}\,dx.
\]

The basic transform and its differentiated form are

\[
\begin{aligned}
F(x)&=\int\frac{d\alpha}{2\pi i}
x^{-\alpha}\Gamma(\alpha)^2\Gamma(D-\alpha)^2
=J(D){}_2F_1(D,D;2D;1-x),\\
\int\frac{d\alpha}{2\pi i}
\alpha x^{-\alpha}\Gamma(\alpha)^2\Gamma(D-\alpha)^2
&=-xF'(x)=\frac{J(D)D}{2}x
{}_2F_1(D+1,D+1;2D+1;1-x).
\end{aligned}
\]

Separating m = 0 then gives

\[
L=\frac J2-\frac{JD}{4}\int_0^1[W(x)-1]
{}_2F_1(D+1,D+1;2D+1;1-x)\,dx.
\]

At D = 3/2 an Euler transformation makes the integral manifestly
positive and nonsingular:

\[
\begin{aligned}
L&=\frac{\pi^2}{64}-\frac{3\pi^2}{256}B,\\
B&=\int_0^1\frac{W(x)-1}{x}H(x)\,dx,\\
W(x)&={}_2F_1(-1/2,-1/2;2;x),\qquad
H(x)={}_2F_1(3/2,3/2;4;1-x).
\end{aligned}
\]

The integrand tends to 4/(3 pi) at x = 0 and 32/(9 pi)-1 at x = 1.
Its convergent positive expansion is

\[
B=\sum_{m\ge1,k\ge0}w_m h_k\operatorname{Beta}(m,k+1),
\qquad h_k=\frac{(3/2)_k^2}{k!(4)_k}.
\]

For the rectangle 1 <= m < M, 0 <= k < K, the existing rational
certificate uses

\[
B_{M,K}\le B\le B_{M,K}
+\frac{8}{27(M-1)^3}+\frac{20}{9K^2}.
\]

This is consistent with w_m <= 1/(4m^4), h_k <= 24/(k+1)^2, and the
positive hypergeometric endpoint bounds. Reusing `positive_sum(64,256)`
and the exact rational pi/log2 bounds is reuse of the same projection
functional and certificate, not an independent full-correlator algorithm.

## 10. Contact projection and combined scalar data

The bare sum is obtained directly from one direct and two crossed
contributions:

\[
K_{\rm bare}=-\frac94+2\left(-\frac92\right)=-\frac{45}{4},
\qquad
a_{\rm bare}=-\frac{237}{8}+18\log2+\frac{144L}{\pi}.
\]

For a single constant b in the full Mellin amplitude, the direct Barnes
function is A_b(q) = b J(q). The same q = D residue calculation gives

\[
\delta K=-bJ(D),\qquad
\delta a=-b[J'(D)+2\gamma_EJ(D)]
=\left[\frac{J'(D)}{J(D)}+2\gamma_E\right]\delta K.
\]

At D = 3/2 this bracket is 5-8 log 2. With b = b_P and J = pi^2/32,

\[
\delta K=-\left(-\frac{192}{\pi^2}\right)\frac{\pi^2}{32}=6,
\qquad \delta a=30-48\log2.
\]

There is no extra three-pairing multiplier on these shifts: b_P already
belongs to the assembled full amplitude. The bookkeeping is

| Contribution | K | a |
| --- | --- | --- |
| Direct bare channel | -9/4 | -93/8 + 18 log 2 |
| Each crossed bare channel | -9/2 | -9 + 72 L/pi |
| Three bare channels | -45/4 | -237/8 + 18 log 2 + 144 L/pi |
| Full half-cyclic constant | 6 | 30 - 48 log 2 |
| Polyakov candidate | -21/4 | 3/8 + 144 L/pi - 30 log 2 |

The contact-insensitive combination is

\[
I=a-(5-8\log2)K
=\frac{213}{8}+\frac{144L}{\pi}-72\log2.
\]

It has this value for both the bare sum and the completed candidate;
the contact shift cancels algebraically. This is an invariant of the
specified scalar projection, not a statement that all full correlators
or all physical prescriptions coincide.

## 11. Uniform scalar remainder and the contact Euler integral

The coefficient extraction above can be made uniform along the diagonal;
it does not require interpreting an unbounded formal residue sum. For the
bare direct channel keep Re alpha = 1/4 and shift Re q from 1/2 to 7/4.
Only the exchange pole q = 1 and scalar double pole q = D are crossed.
At fixed v in a compact positive neighborhood of one, the gamma product
decays, up to polynomial factors, as

\[
\exp[-\pi(|y_\alpha|+|y_q-y_\alpha|+|y_q|)].
\]

The spectral sum and its derivatives are bounded on the shifted line:
the denominators stay a positive distance from their poles and sum w_m
is finite. Differentiating in v adds only polynomial factors. These bounds
justify the contour shift and give an O(u^(7/4)) remainder uniformly
near v = 1. After subtracting the exact stress block and replacing
v = (1-z)^2 by 1 in the scalar coefficients, the direct remainder is
O(z^(7/2)) + O(z^4 |log z|).

For either crossed path, keep Re alpha = 1/4 and shift Re beta from
1/4 to -1/8 as in Section 8. The same gamma decay bounds the remaining
two-frequency inverse uniformly in its first cross-ratio near one.
Its beta residue is continuously differentiable in that argument because
the derivative adds a polynomial Mellin factor. Multiplication by the
crossed prefactor and substitution of the actual arguments therefore give

\[
F_{\rm cross}^{(j)}(z,z)
=z^3[2K_{\rm cross}\log z+a_{\rm cross}]
+O(z^{13/4})+O(z^4|\log z|),\qquad j=1,2.
\]

This supplies the needed o(z^3) control for both the logarithmic and
finite terms, with no assumption about a fitted scalar limit.

For completeness, a constant contact has an especially simple uniform
argument. Define its inner Barnes function

\[
\begin{aligned}
H_q(v)&=\int\frac{d\alpha}{2\pi i}
\Gamma(\alpha)^2\Gamma(q-\alpha)^2v^{\alpha-q}\\
&=J(q){}_2F_1(q,q;2q;1-v)\\
&=\Gamma(q)^2\int_0^1
\frac{[x(1-x)]^{q-1}}{[1-(1-v)x]^q}\,dx.
\end{aligned}
\]

For Re q > 0 and v near 1 the last line is Euler's integral. It is
holomorphic in q and v locally, with integrable endpoint logarithms after
q differentiation. For real v in a fixed positive neighborhood of 1,
the integral factor on a vertical q line is bounded independently of
Im q. Together with Gamma(q)^2 Gamma(D-q)^2 this yields integrable
exponential decay. Thus for one full-amplitude constant b,

\[
\mathcal C_b(u,v)=b\int\frac{dq}{2\pi i}
u^q\Gamma(D-q)^2H_q(v)
\]

can be shifted from Re q = 1/2 to Re q = 2 at D = 3/2. There is only
the pole q = D in between; a constant contact has no q = 1 or q = 2
exchange pole. The next double-trace pole is q = D+1 = 5/2. The result is

\[
\mathcal C_b(u,v)=-b u^D
\left[H_D(v)\log u+
\left.\partial_q H_q(v)\right|_{q=D}+2\gamma_E H_D(v)\right]
+O(u^2),
\]

uniformly for v near 1. Since H_D(1) = J(D) and its q derivative at
v = 1 is J'(D), this proves the contact coefficients in Section 10
and the diagonal remainder

\[
\mathcal C_b(z^2,(1-z)^2)
=z^3[2\delta K\log z+\delta a]+O(z^4(1+|\log z|)).
\]

Accordingly, once the downstream constant-difference identity in the
[parent argument](holographic_polyakov_argument_20261001.md) is established,
the earlier scalar remainder transfers to the new prescription by adding
this controlled contact remainder. That transfer uses no old scalar
target value. It is also unnecessary as an assumption: the direct and
crossed contour estimates just given establish for the present candidate

\[
F_P(z,z)-T(z,z)
=z^3[2K_P\log z+a_P]+O(z^{13/4})+O(z^4|\log z|).
\]

This is a sufficient asymptotic bound, not an optimized power or a
certified numerical error constant at finite z. No unresolved finite
scalar projection remains within the stated coefficient conventions.

## 12. Script review and executed checks

Reviewed `scripts/holographic_polyakov_reconstruction.py` without editing
it. Its source changed during this review. The first successful in-memory
build used SHA256

```text
016f63840efb1c0a20b1131acaebe897134d101a93ed61b711066cb2d12c4bc9
```

The final test pass and subsequent in-memory build used the updated
source at SHA256

```text
6ae6ab08eb5fd0aebf0e1062ec7c69e14997e432c77c7e1e40e470cb620c4be8
```

The companion scalar-functional implementation was read at SHA256

```text
0661ef3e13cca21a1234765d07f61705141c4c80cb6bbfb29df754f57cab6309
```

The final source's weight recurrence, stress coefficients, tail bound,
half-cyclic factor, and finite-sum constant identity agree with the
derivations above. Its direct derivative uses fixed external D and the
correct negative derivative of S_D(2q). `coefficient_certificate` uses
144 L/pi = 9 pi/4 - 27 pi B/16, which follows from Section 9.

The final source computes the crossed and combined projection expressions
algebraically, replacing earlier hard-coded output strings. Those algebraic
checks do not themselves derive the crossed contour residue. Sections 8-11
supply that derivation and its remainder from the beta residue and full
constant, independently of the script outputs and of old target values.
The script's comparison-to-minimal fields are not inputs to this proof.

Executed checks, with Python `-B` to avoid creating bytecode artifacts:

- The current `build()` completed in memory, without calling the
  report-writing entry point: six stress-series checks, nine regulated
  pinch checks, and three nonreal Mellin amplitude checks passed.
- The updated build additionally passed three finite-sum regulated
  amplitude approach checks. These numerical checks support the separate
  dimensional-limit proof; they do not replace its full-frequency bounds.
- Eleven of the twelve focused unit tests passed. The remaining
  `test_report_replay_and_exact_perturbation` requires the not-yet-frozen
  report and was deliberately deferred. No report was created by this
  reviewer. The parent's later freeze/replay must use the final review hash.
- Its finite weight sum omits
  0.0000001032904027386358965394838 at count = 64. This omission is
  retained explicitly rather than treating the truncated sum as W.
- Separate finite-sum half-cyclic identities at counts 4, 8, and 64
  agreed within 5e-49 at 50-digit working precision. Removing the
  half factor gave a discrepancy about 39.1474 at the first test point.
- At (u,v) = (0.04,0.4) with eight stress-series terms, omitting T0
  produced an error about 1.58e16 times the proven remainder bound.
  `stress_series(5,1,8)` correctly rejected an argument outside its disk.
- Independent symbolic evaluation gave A0(D) = 9/4,
  A0'(D) = 93/8 - 18 log 2 - 9 gamma_E/2, b_P = -192/pi^2,
  delta K = 6, and delta a = 30 - 48 log 2.
- A separate 35-digit, 64-weight finite-sum derivative evaluation gave
  K_direct,N = -2.250000003089277299967488 and
  a_direct,N = 0.8516492479133861357970653. Its finite coefficient
  differs from the exact Gauss-summed value by about 2.17e-9; this is
  a truncation diagnostic, not a replacement for the all-sum proof.
- At the same finite pole count, direct one-dimensional Barnes
  integration gave L_N = 0.1308996940416401985587185. The transformed
  positive integral gave B_N = 0.2015648478959911311601418 and agreed
  with that Barnes value within 1.9e-37. Both compute the same shared
  functional; neither is a full two-variable correlator quadrature.
- Direct small-beta checks at alpha = 0.25+0.3i approached the predicted
  simple residue, with relative errors about 0.00360 and 0.00000361
  at beta = 0.001 and 0.000001 respectively.
- In the preceding stress-residue check, literal Barnes integrals for
  m = 1,2,5 at v = 0.2,1,3.7 matched the coefficient formula at
  40-digit precision. Regulated integrals at epsilon = 0.1,0.01,0.001
  matched the finite-epsilon expression, with relative errors below
  3e-37 for the smallest regulator.

One intermediate build, while the source was changing, failed with
`Constant contact finite/log ratio failed`. The final source simplifies
the residual before comparing it to zero. On SymPy 1.12 its ratio is
`5 - log(256)` and the residual against `5 - 8*log(2)` simplifies to
zero. The current projection function and full in-memory build pass.
The intermediate failure is retained here as an execution observation;
it is not evidence of a remaining mathematical sign discrepancy.

The rational certificate returned the following outward intervals:

| Quantity | Lower endpoint | Upper endpoint |
| --- | --- | --- |
| B | 0.2015576508 | 0.2015927443 |
| a_P | -14.4195633011 | -14.4193772556 |
| I_P | -17.2817448846 | -17.2815588391 |
| I_P - (9 - 72 log 2) | 23.6248521157 | 23.6250381612 |

The certificate uses the reused exact rational series enclosure. The
floating Barnes checks and stress-root checks have no independently
certified roundoff bounds. These two types of evidence should not be
conflated.

## 13. Remaining qualifications

The initially reviewed `stress_block` accepted positive u,v beyond the
proven disk without specifying correlated boundary values for roots on
the hypergeometric cut. The parent resolved that API finding by rejecting
u >= (1+sqrt(v))^2 and adding a negative domain test. The final test pass
includes that guard. This helper is now explicitly restricted to the
reviewed analytic disk; no global continuation across the cut is claimed
or needed for the projection.

The regulator proves the m = 0 block inverse and the normalization of
its local pinch. The current build also checks its monic Mack-polynomial
algebra. This review does not independently certify that source audit
or the complete regulated infinite-sum limit. The parent now records
`full_dimensionally_regulated_limit_verified=True` with the finalized
companion limit review's proof hash. That status is grounded in the
[separate limit proof](holographic_polyakov_limit_review_20261001.md),
not inferred from the finite numerical controls or this local pinch alone.

The final assessment is therefore: the exact-d=2 stress residues and
the stated scalar projection of their prescribed half-cyclic assembly
are verified. The remaining integral is a shared Barnes functional,
with a reused exact certificate and additional one-dimensional numerical
checks. This is not an independent full-correlator quadrature or an
identification with a particular minimal bulk action. The dimensionally
regulated channelwise completion is covered by the companion review.
The finite scalar projection and its sufficient o(z^3) remainder have
no outstanding analytic step within this review's stated scope.
