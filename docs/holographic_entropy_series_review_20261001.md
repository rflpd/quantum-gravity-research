# Analytic entropy series: independent bounded review

Date: 2026-10-01. Scope: removing the final entropy-variable quadrature
from the existing D=3/2 tree coefficient in exact arithmetic. This review
uses the [inverse argument](holographic_mellin_inverse_argument_20261001.md)
and the [reviewed Mellin error certificate](holographic_mellin_inverse_review_20261001.md),
especially its final section on exact-arithmetic Mellin quadrature.
It does not change code, validate the parent's implementation, or make a
new physics claim.

**Verdict.** The proposed node integral, three exponent pairs, binomial
tail, discrete coefficient bound, explicit-pole decomposition, Cauchy
constants, and integrated pole-series tail are valid under the conditions
below. Their sum removes the need for final x quadrature in the analytic
approximation. It does not certify floating-point output.

## 1. Domains, normalization, and separate cutoffs

Write the entropy coordinate as xi to distinguish it from frequencies:

\[
 Q_1(A)=\frac12\int_0^1 F_1(z,z)\,d\xi,
 \qquad z=A(1-\xi^2),\qquad D=\frac32.
\]

Use H=1, 0<c<1/2, h>0, retained lattice indices -n,...,n with
integer n>=1, and actual frequency extent L=nh. The nominal requested
cutoff is not a substitute for L when n is obtained by rounding up.
Let M>=2 count the retained Mellin exchange poles m=0,...,M-1.
Let N>=1 count binomial terms k=0,...,N-1 and let T>=1 count Taylor
terms k=0,...,T-1 of each explicit-pole coefficient function. These three
cutoffs are independent.

The node construction works for 0<A<1. The combined certificate below
uses the stronger domain 0<A<R0<1/2 because of the proposed pole-series
Cauchy bound. For A=sin(a)^2 and 0<a<pi/2, this restricts the combined
construction to a<pi/4. The endpoint A=0 has Q_1(0)=0 by continuity and
must be handled as a limit, not by evaluating log(0).

All powers on the real integration interval use real logarithms of
positive z and 1-z. No exchange of a binomial series with an unbounded
frequency lattice is needed: the node expansion is applied after the
lattice has been truncated.

## 2. Exact integral at a Mellin node

For complex p,q with Re(p)>-1, define

\[
 J(p)=\frac{\sqrt\pi\,\Gamma(p+1)}{4\Gamma(p+3/2)},
 \qquad
 K_A(p,q)=\frac12\int_0^1 z^p(1-z)^q\,d\xi.
\]

With t=1-xi^2, the integral is

\[
 K_A(p,q)=\frac{A^p}{4}\int_0^1
 t^p(1-t)^{-1/2}(1-At)^q\,dt
 =J(p)A^p\,{}_2F_1(-q,p+1;p+3/2;A).
\]

Thus J already contains the entropy factor 1/2. In particular J(0)=1/2
and J(1)=1/3; another factor 1/2 must not be applied to the node sum.
Expansion of (1-z)^q gives the equivalent absolutely integrable series

\[
 K_A(p,q)=\sum_{k=0}^{\infty}
 \frac{(-q)_k}{k!} A^{p+k}J(p+k).
\]

Absolute convergence follows from A<1 and Re(p)>-1, using the
nonnegative majorant (|q|)_k/k! and the beta integral for J. The formula
also covers terminating series. For numerical recurrence, the terms obey

\[
 a_0=A^pJ(p),\qquad
 a_{k+1}=a_k A\frac{k-q}{k+1}\frac{p+k+1}{p+k+3/2}.
\]

At alpha=c+i omega_1, beta=c+i omega_2 the common Mellin spatial factor
is u^(alpha+beta)v^(-beta). Applying the three prescribed pairings gives

| Pairing | Spatial factor on u=z^2, v=(1-z)^2 | p | q |
| --- | --- | --- | --- |
| Direct | z^(2alpha+2beta)(1-z)^(-2beta) | 2(alpha+beta) | -2beta |
| Crossed | z^(2D-2beta)(1-z)^(2alpha+2beta-2D) | 2D-2beta | 2(alpha+beta)-2D |
| Third | z^(2D-2alpha)(1-z)^(-2beta) | 2D-2alpha | -2beta |

In particular, the third z exponent depends on alpha, not beta.
For |omega_1|,|omega_2|<=L, valid uniform parameters are

\[
\begin{array}{c|cc}
 &P=\Re p&B\ge|-q|\\ \hline
 \mathrm{direct}&4c&\sqrt{(2c)^2+(2L)^2}\\
 \mathrm{crossed}&2D-2c&\sqrt{(2D-4c)^2+(4L)^2}\\
 \mathrm{third}&2D-2c&\sqrt{(2c)^2+(2L)^2}.
\end{array}
\]

All P are positive in the stated domain. Each pairing occurs once;
there is no additional identical-field multiplicity.

## 3. Uniform binomial tail and discrete weight sum

For P=Re(p)>0 and B>=|-q|, the beta integral and the product definition
of the rising factorial give

\[
 |J(p+k)|\le J(P+k),\qquad |(-q)_k|\le(B)_k.
\]

The positive majorant terms are
t_k=A^(P+k)J(P+k)(B)_k/k!, with ratio

\[
 \frac{t_{k+1}}{t_k}
 =A\frac{B+k}{k+1}\frac{P+k+1}{P+k+3/2}
 \le A\max\left(1,\frac{B+N}{N+1}\right)=r_N
 \quad(k\ge N).
\]

The supremum bound holds both when B>=1 (decreasing first ratio) and
when B<1 (increasing to one). If r_N<1, then

\[
 \boxed{\mathcal T_N(P,B;A)=
 \frac{A^{P+N}J(P+N)(B)_N}{N!(1-r_N)}
 \ \ge\left|K_A(p,q)-\sum_{k=0}^{N-1}a_k\right|.}
\]

The displayed conditions also imply r_N<1 whenever
N>(AB-1)/(1-A). If a common N is used, check the condition for all three
B values. A nonpositive denominator is not an error bound; increase N.
For B=0 and N>=1 the series terminates and its tail is zero.

To bound the sum over nodes, let

\[
 g=\min(4c,2-4c),\quad W=\frac{\Gamma(2D)}{\Gamma(D+1)^2},\quad
 P_0=\frac{8D^2W}{\Gamma(D)^2g},\quad
 C_0=\frac{2D^2\Gamma(2D-1)}{\Gamma(D)^4},
\]
\[
 d_0=\frac{\Gamma(2c)}{2^{2c}}+\frac h{2\pi}\Gamma(c)^2,
 \quad d_2=\frac{\Gamma(2c+2)}{2^{2c+2}}
                    +\frac h{2\pi}\Gamma(c+1)^2,
 \quad d_1=\sqrt{d_0d_2}.
\]

Denote the complete spatially independent node coefficient by

\[
 w_{jk}=\frac{h^2}{(2\pi)^2}
 \Gamma(\alpha)^2\Gamma(\beta)^2\Gamma(D-\alpha-\beta)^2
 \left[\frac{8D^2}{\Gamma(D)^2}\alpha\beta S_M(2\alpha+2\beta)-C_0\right].
\]

Positive spectral weights give |S_M|<=W/g. Euler's Gamma integral gives
|Gamma(D-alpha-beta)|<=Gamma(D-2c). The reviewed lattice moment bounds
and Cauchy-Schwarz therefore yield

\[
 \sum_{|j|,|k|\le n}|w_{jk}|\le
 \boxed{K_{\rm disc}=\Gamma(D-2c)^2(P_0d_1^2+C_0d_0^2).}
\]

The lattice measure h^2/(2pi)^2 is already included. This bound covers
both S_M and the full S because the partial positive weight sum is <=W.
Applying the triangle inequality to the three integrated spatial tails
gives

\[
 \boxed{E_{\rm node}=K_{\rm disc}\left[
 \mathcal T_N(P_d,B_d;A)+\mathcal T_N(P_c,B_c;A)
                         +\mathcal T_N(P_t,B_t;A)\right].}
\]

This bounds the difference between the continuous xi integral of the
finite lattice and its finite analytic series. The proof also bounds
the integral of the absolute series remainder. No extra factor of
three or one half belongs outside the displayed expression.

## 4. Explicit leading-pole sum

This is the sum of the three explicit leading-pole corrections, not the
Mellin spectral sum S_M and not the full correlator. At D=3/2 it is

\[
 F_{\rm pole}(z)=C_1((1-z)^2)
 +\frac{z^3}{(1-z)^3}C_1(z^2)
 +z^3 C_1((1-z)^2/z^2),
\]
\[
 C_1(v)=\frac92\left[\frac{v+1}{v-1}\log v-2\right].
\]

Using log(z^2)=2log z and log((1-z)^2)=2log(1-z) on 0<z<1 gives
F_pole(z)=L(z)log z+B_fun(z), where

\[
 L(z)=9\left[\frac{z^3}{(1-z)^3}\frac{z^2+1}{z^2-1}
       -\frac{z^3((1-z)^2+z^2)}{1-2z}\right],
\]
\[
 R(z)=9\left[\frac{(1-z)^2+1}{(1-z)^2-1}
       +\frac{z^3((1-z)^2+z^2)}{1-2z}\right],
 \qquad C(z)=-9\left[1+\frac{z^3}{(1-z)^3}+z^3\right],
\]
\[
 B_{\rm fun}(z)=R(z)\log(1-z)+C(z).
\]

L is analytic for |z|<1/2. R has a simple pole at zero, but log(1-z)
has a simple zero there, so B_fun has a removable singularity and is
analytic on that same disk, using the analytic logarithm at zero.
In fact L(0)=B_fun(0)=0. Exact coefficient checks give

\[
\begin{aligned}
 L(z)&=-18z^3-27z^4-90z^5-180z^6+O(z^7),\\
 B_{\rm fun}(z)&=3z^2-15z^3-\frac{669}{20}z^4
                -\frac{282}{5}z^5-\frac{15297}{140}z^6+O(z^7).
\end{aligned}
\]

All Taylor coefficients are rational. The -18 coefficient here belongs
only to the explicit pole sum; it must not be confused with the -9
logarithmic coefficient of the full correlator in the reviewed argument.
The separated L and B_fun can have singularities at z=1/2 even though
the original leading-pole expression has a removable limit there.
Consequently the present separated-series proof does not cover A>=1/2.

Write L(z)=sum ell_k z^k and B_fun(z)=sum b_k z^k. Differentiating the
beta moment gives

\[
 \frac12\int_0^1 z^k\log z\,d\xi
 =A^kJ(k)\left[\log A+\psi(k+1)-\psi(k+3/2)\right].
\]

The T-term explicit-pole entropy is therefore exactly

\[
 Q_{{\rm pole},T}=
 \sum_{k=0}^{T-1}A^kJ(k)
 \left\{b_k+\ell_k[\log A+\psi(k+1)-\psi(k+3/2)]\right\}.
\]

For nonnegative integer k, no Gamma or digamma evaluation is essential:

\[
 J(k)=\frac{4^k k!(k+1)!}{(2k+2)!},\qquad
 \psi(k+1)-\psi(k+3/2)
 =2\log2+H_k+H_{k+1}-2H_{2k+2},\quad H_0=0.
\]

Because R has a z^(-1) term, multiplying its Laurent series by
log(1-z) to compute b_0,...,b_(T-1) requires the logarithm through z^T.
Truncating that logarithm at z^(T-1) can omit a contribution to the last
retained coefficient. The cancellation at zero must be performed before
treating B_fun as a Taylor series.

## 5. Cauchy constants and integrated pole-series tail

On |z|=R0 with A<R0<1/2, triangle inequalities give |L(z)|<=M_L and
|B_fun(z)|<=M_B, where the proposed constants are

\[
 M_L=9\left[\frac{R_0^3}{(1-R_0)^3}
                  \frac{1+R_0^2}{1-R_0^2}
       +\frac{R_0^3(1+2R_0+2R_0^2)}{1-2R_0}\right],
\]
\[
\begin{aligned}
 M_B=9\bigg[&\left(\frac{2+2R_0+R_0^2}{R_0(2-R_0)}
       +\frac{R_0^3(1+2R_0+2R_0^2)}{1-2R_0}\right)
                    [-\log(1-R_0)]\\
       &+1+\frac{R_0^3}{(1-R_0)^3}+R_0^3\bigg].
\end{aligned}
\]

For the first rational term in R, use
|(1-z)^2-1|=|z(z-2)|>=R0(2-R0). The logarithm bound follows from its
absolutely convergent Taylor series:
|log(1-z)|<=sum R0^k/k=-log(1-R0). The other denominators are bounded
below by 1-R0, 1-R0^2, and 1-2R0 as appropriate. The removable
singularity at zero permits Cauchy's estimate for B_fun despite R's
individual pole.

Cauchy's coefficient estimates imply, for real 0<z<=A,

\[
 |L-L_{<T}|\le\frac{M_L(z/R_0)^T}{1-z/R_0},\qquad
 |B_{\rm fun}-B_{<T}|\le\frac{M_B(z/R_0)^T}{1-z/R_0}.
\]

Since |log z|=-log z on this interval and 1-z/R0>=1-A/R0, integration
with the same entropy measure gives

\[
 \boxed{E_{\rm explicit}=
 \frac{(A/R_0)^T J(T)}{1-A/R_0}
 \left\{M_B+M_L[-\log A-\psi(T+1)+\psi(T+3/2)]\right\}.}
\]

This bounds |Q_pole-Q_(pole,T)|. The digamma signs and the normalization
are correct. The bracket multiplying M_L is positive: it is the
z^T-weighted average of -log z. The logarithmic endpoint remains
integrable. No additional endpoint cutoff or xi quadrature is required.

## 6. Combination with the reviewed Mellin certificate

Let Q_(M,h,n) be the exact entropy integral of the M-pole finite lattice
plus the exact explicit leading-pole sum, as in the previous review.
Let Qhat_(M,h,n,N,T) instead sum the three N-term node integrals against
w_jk and add Q_(pole,T). In exact arithmetic,

\[
 |Q_{M,h,n}-\widehat Q_{M,h,n,N,T}|
 \le E_{\rm node}+E_{\rm explicit}.
\]

The reviewed certificate supplies

\[
 |Q_1-Q_{M,h,n}|
 \le T_M\Phi_A(c,c)+\mathcal E_{\rm mesh}(A)
                         +\mathcal L\Phi_A(c,c),
\]

where T_M is the Mellin spectral-tail constant (M>=2), Phi is the
three-channel entropy spatial bound, and mathcal L is the frequency
lattice-tail constant, not the frequency extent L or function L(z).
Its mesh shift must obey 0<c-r<c+r<1/2. These quantities are precisely
those defined in the previous review, with its N renamed M here.
Consequently the complete analytic approximation satisfies

\[
 \boxed{|Q_1-\widehat Q_{M,h,n,N,T}|\le
 T_M\Phi_A(c,c)+\mathcal E_{\rm mesh}(A)
 +\mathcal L\Phi_A(c,c)+E_{\rm node}+E_{\rm explicit}.}
\]

The five terms cover respectively spectral truncation, frequency mesh,
frequency window, integrated node-series truncation, and integrated
explicit-pole-series truncation. They refer to consecutive comparisons
of well-defined exact quantities and can be added without a cross term.
Taking the real part of an approximate node sum cannot increase its
error relative to the real exact coefficient.

## 7. Checks and remaining scope

Independent symbolic simplification gave zero for the difference between
the original three explicit-pole expressions and L log z+R log(1-z)+C,
treating the two logarithms as independent symbols. Exact Taylor
expansion gave the coefficients displayed above.

Supplementary 60-digit numerical checks compared the node hypergeometric
formula with direct integration and checked finite-series tails at
(A,p,q,N)=(0.1,1+i,-0.5+2i,12), (0.4,2.5-3i,-2+4i,32), and
(0.1,1+40i,-0.5-20i,40). Observed tail/bound ratios were approximately
0.148, 0.0332, and 0.0000129. Direct-integration discrepancies were below
3e-62 in the first two cases and 5e-40 in the oscillatory third case.
Pole-series checks at T=12 and (A,R0)=(0.1,0.3),(0.4,0.45) gave
tail/bound ratios approximately 0.0000986 and 0.000513. Integer J and
digamma identities were checked at k=0,1,8,32. These are diagnostics;
the inequalities above, rather than numerical agreement, supply the
truncation proof.

All five bounds concern exact inputs and exact arithmetic. They exclude
errors in Gamma functions, complex powers, logarithms, coefficient
generation, recurrence, summation, and numerical evaluation of the bounds
themselves. Precision refinement or conversion of a bound to an ordinary
float does not establish an outward-rounded interval. A certified
decimal enclosure still needs rigorous numerical evaluation, including
input rounding. This review removes the final x quadrature from the
analytic approximation; it does not retroactively certify existing
quadrature output, a software implementation, higher orders in G, or
any new physical conclusion.
