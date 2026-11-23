# Analytic review of the leading Mellin pole and identical-scalar completion

Date: 2026-10-01. Scope: exact analytic identities, contour bookkeeping,
and normalization. No direct quadrature, numerical fitting, or code changes.

Inputs inspected: `holographic_fourpoint_entropy_argument_20261001.md`,
`../scripts/holographic_mellin_number.py`, the parent's current
`../scripts/holographic_mellin_inverse.py`, and the locally archived text of
[Costa, Goncalves and Penedones, arXiv:1404.5625v1](https://arxiv.org/abs/1404.5625v1),
especially (157), (160), (164)-(166), with (133)-(135) and footnote 4 for
normalization. The local PDF's raw text resolves the denominator of (166)
as pi^H H(2H-1) Gamma(2H+2), including the separate factor H.

## Result

Write a=H-1, tau0=2a, L=v d/dv, and let E denote one exchange diagram
divided by G, in the 12-34 reduced-correlator convention of (157).
The correction when the leading t pole is crossed to the right is exactly

\[
 C_H(u,v)=A_H u^{H-1}(1-v)^2
 {}_2F_1(H+1,H+1;2H+2;1-v),
\]
\[
 A_H=\frac{2\pi^{1-H}D^2\Gamma(H+1)^3}
 {H(2H-1)\Gamma(2H+2)}.
\]

In particular, at fixed u>0 and v>0,

\[
 \boxed{C_1(u,v)=2D^2\left[\frac{v+1}{v-1}\log v-2\right]
 =\frac{D^2}{3}k_4(1-v)},
 \qquad k_4(x)=x^2{}_2F_1(2,2;4;x).
\]

The continuous value at v=1 is zero. The apparently divergent terms in
the proposed differential expression cancel internally. No regular term
or additional channel is needed to make this particular limit finite.
This correction is not the complete exchange or the complete stress block.

## Source residue and deformation sign

Substitution of nu=iH in (160) gives precisely

\[
 P_{iH,2}(s,t)=s(s+t)+\frac{t(H-1)(t+2)}{2(2H-1)}.
\]

Multiplying (165) and (166), for equal external dimensions, gives

\[
 \frac{\mathop{\rm Res}_{t=\tau_m}M(s,t)}G
 =-\frac{2\pi^{1-H}D^2}
 {\Gamma(H+1)\Gamma(D+1-H)^2}
 \frac{(H-D)_m^2}{m!(H+1)_m}P_{iH,2}(s,\tau_m),
 \qquad \tau_m=2(H-1+m).
\]

All vertical contours are oriented upward. Moving the t contour rightward
across tau0 gives old = new - (1/2) residue, because its measure is
dt/(4 pi i). The residue itself has the minus sign above, so the correction
has the positive prefactor stated in the question. At t=tau0 the factors
Gamma(D-t/2)^2 cancel Gamma(D+1-H)^2 exactly.

Since s acts on v^{-(s+t)/2} as -2L-t, the inverse of s(s+t) is
4L^2+2tL. Thus the proposed expression is exactly

\[
 C_H=\frac{\pi^{-a}D^2}{\Gamma(a+2)}u^a
 \left[4L^2+4aL+\frac{2(a+1)a^2}{2a+1}\right]J(2a,v).
\]

## Barnes integral and exact cancellation

For a>0 choose -2a<Re(s)<0. With z=-s/2 the measure becomes the standard
Barnes measure dz/(2 pi i), with orientation restored. Mellin convolution
of two beta integrals gives

\[
\begin{aligned}
 J(2a,v)
 &=\int\frac{dz}{2\pi i}\Gamma(z)^2\Gamma(a-z)^2v^{z-a}\\
 &=\Gamma(a)^2\int_0^1
 \frac{q^{a-1}(1-q)^{a-1}}{[1-(1-v)q]^a}\,dq\\
 &=\frac{\Gamma(a)^4}{\Gamma(2a)}
 {}_2F_1(a,a;2a;1-v).
\end{aligned}
\]

This proves the conjectured J, including its measure normalization and
power of v. Euler's integral is convergent for a>0 and v>0.

Set x=1-v, F_a(x)={}_2F_1(a,a;2a;x), and
O_a=4L^2+4aL+2(a+1)a^2/(2a+1). The useful contiguous identity is

\[
 O_a F_a(x)
 =\frac{a^3(a+1)^2}{2(2a+1)^2(2a+3)}
 x^2{}_2F_1(a+2,a+2;2a+4;x).
\]

For an elementary proof, write c_n=(a)_n^2/[(2a)_n n!]. The coefficient
of x^n on the left is

\[
 4(n+2)(n+1)c_{n+2}-4(n+1)(2n+a+1)c_{n+1}
 +\left[4n(n+a)+\frac{2(a+1)a^2}{2a+1}\right]c_n
 =\frac{2a^2(a+1)n(n-1)}{(2a+1)(2a+n)(2a+n+1)}c_n.
\]

It vanishes for n=0,1; for n>=2 this is exactly the right-hand
hypergeometric coefficient. This proves the identity for |x|<1 and then
by analytic continuation for v>0. A symbolic rational simplification
independently checked this coefficient identity and the Mack reduction;
no values of H or v were fitted.

Multiplying by Gamma(a)^4/Gamma(2a) and the residue prefactor reduces to
A_H above. In particular Gamma(a)^4/Gamma(2a) ~ 2/a^3, while the
contiguous coefficient ~ a^3/6. Their product tends to 1/3. There is
no surviving log(u) at fixed u, since the combined coefficient is finite
before u^a tends to one.

Equivalently, the hypergeometric equation gives
F_a(1-v)=1-(a/2)log(v)+a^3 f_3(v)+O(a^4), with no a^2 term, and
L^2 f_3=-v log(v)/[2(1-v)]. This independently exposes the cancellation
of the 1/a terms in O_a J and yields the same elementary logarithm.

## Fixed-contour H=1 Mellin amplitude

The equal-D regular part of (164), before taking a limit, is

\[
 \frac{R_H(s)}G=
 \frac{2\pi^{1-H}\Gamma(2D-H)}
 {\Gamma(D)^2\Gamma(D+1-H)^2}
 [(H-2D)s-D^2].
\]

The existing number-channel script correctly uses its value at s=0.
That restriction must not be made in the full inverse.

At H=1 define

\[
 w_m=\frac{(1-D)_m^2}{m!(m+1)!},\quad
 S_D(t)=\sum_{m=0}^{\infty}\frac{w_m}{t-2m},\quad
 W=\sum_m w_m=\frac{\Gamma(2D)}{\Gamma(D+1)^2}.
\]

The last equality is Gauss summation; it holds for real D>0 and includes
the terminating positive-integer cases. Since

\[
 \frac{s(s+2m)}{t-2m}=\frac{s(s+t)}{t-2m}-s,
\]

the linear term generated by the pole sum is
2D^2 W s/Gamma(D)^2 = 2 Gamma(2D)s/Gamma(D)^4. It cancels the
linear term in R_1 exactly. Therefore, away from the t poles,

\[
 \boxed{\frac{M_1(s,t)}G=
 -\frac{2D^2}{\Gamma(D)^2}s(s+t)S_D(t)
 -\frac{2D^2\Gamma(2D-1)}{\Gamma(D)^4}.}
\]

For the present D>1 all sums and the regular coefficient are finite.
This also makes M_1(s,t)=M_1(-s-t,t) explicit. In an inverse evaluated
on a fixed positive t contour, this amplitude must still be supplemented
by C_1: evaluating M_1 alone on that contour omits the crossed leading pole.
Passing H->1 through the full unbounded inverse additionally needs
convergence control; the meromorphic amplitude identity by itself is not
that control.

## Finite-H moment reduction

The parent's general-H simplification also holds exactly. Define

\[
 A=H-D,\quad C=H+1,\quad
 w_m=\frac{(A)_m^2}{m!(C)_m},\quad
 S_H(t)=\sum_m\frac{w_m}{t-\tau_m},\quad
 b_H=\frac{H-1}{2(2H-1)},
\]
\[
 p_H=-\frac{2\pi^{1-H}D^2}
 {\Gamma(H+1)\Gamma(D+1-H)^2}.
\]

Gauss summation and its first derivative give, for 2D>H,

\[
 W=\sum_m w_m
 =\frac{\Gamma(H+1)\Gamma(1-H+2D)}{\Gamma(D+1)^2},
\]
\[
 T=\sum_m\tau_m w_m
 =2(H-1)W+
 \frac{2(H-D)^2\Gamma(H+1)\Gamma(2D-H)}{\Gamma(D+1)^2}.
\]

The polynomial division identity is

\[
 \frac{P(s,\tau_m)}{t-\tau_m}
 =\frac{P(s,t)}{t-\tau_m}-s-b_H(t+\tau_m+2).
\]

Moreover R_H(s)/G-R_H(0)/G=p_H W s, which cancels the -p_H W s
generated by this division. Consequently

\[
 \boxed{\frac{M_H(s,t)}G=
 p_H\{[s(s+t)+b_Ht(t+2)]S_H(t)
       -b_H[(t+2)W+T]\}+\frac{R_H(0)}G.}
\]

Keeping W and T exact while truncating only S_H is therefore justified.
For generic nonterminating parameters w_m=O(m^{H-2D-2}), so at fixed t
the S_H tail after N terms is O(N^{H-2D-2}). Positive-integer D-H
gives a terminating series instead. An elementary bound for real
parameters is |S_H-S_{H,N}| <= (W-sum_{m<N}w_m)/(tau_N-Re(t)) whenever
tau_N>Re(t). Converting this to a bound on the full inverse still requires
integrating the polynomial and Gamma factors; no numerical error bound
is asserted here.

The inspected inverse script uses alpha=-s/2 and beta=(s+t)/2. Thus
t=2(alpha+beta), s(s+t)=-4 alpha beta, and the oriented measure becomes
d alpha d beta/(2 pi i)^2. With Re(alpha)=Re(beta)=c, its real-frequency
measure is dy_alpha dy_beta/(4 pi^2), and the power is
u^(2c) v^(-c) exp[i y_alpha log(u)+i y_beta log(u/v)]. These match the
script. Its condition H-1<2c<min(1,D) puts tau0<Re(t)<min(2,2D).
Its finite-H differential pole expression and the three pairing factors
also agree with the identities above. This is an analytic formula audit,
not an independent replay of the parent's quadrature or scalar-log slope.

## Three pairings and Ward normalization

For the same real scalar on all four legs, each exchange pairing occurs
once. Reexpressing all three diagrams in the 12-34 prefactor gives

\[
 F_1(u,v)=E(u,v)+(u/v)^D E(v,u)+u^D E(1/u,v/u).
\]

The second term follows by exchanging labels 2 and 4; the third follows
by exchanging labels 2 and 3. The invariant denominators are respectively
P14 P23 and P13 P24. The single diagram obeys
E(u,v)=E(u/v,1/v) from an interchange within a pair. Together these
relations imply F_1(u,v)=(u/v)^D F_1(v,u), including the stated diagonal
crossing relation. They assume consistent analytic continuation of E.

No extra factor 2, 3, or 1/2 multiplies this sum. The identical fields at
each scalar-graviton vertex have already been included in the source's
Ward coefficient: the discussion following (135), with footnote 4,
explicitly includes the extra scalar Wick contraction. Equation (166)
gives

\[
 \frac{C_{OOT}^2}G=
 \frac{8\pi^{1-H}D^2\Gamma(H+1)^3}
 {H(2H-1)\Gamma(2H+2)}=4A_H.
\]

Thus the exact leading collinear coefficient is C_{OOT}^2/(4G), with
the factor 1/4 belonging to the source's spin-two block normalization.
At H=1 the source coefficient is 4D^2/3, and the collinear coefficient
is D^2/3. With h_scalar=D/2 and c=3/(2G), the standard two-dimensional
stress contribution is correspondingly

\[
 F_{1,T}(z,\bar z)=\frac{D^2}{3}[k_4(z)+k_4(\bar z)].
\]

It reduces to (2D^2/3)k_4(z) on the diagonal, exactly the two-chirality
Ward target in the entropy argument. In a direct lightcone limit
z->0 at fixed bar z, v->1-bar z and C_1 supplies its surviving collinear
block. This is a normalization check, not an identification of C_1 with
the entire stress contribution.

Indeed, with u=z bar z and v=(1-z)(1-bar z), the pole correction alone
starts as (D^2/3)(z+bar z)^2. The full stress term starts as
(D^2/3)(z^2+bar z^2). For D>1, where direct-channel double traces have
dimension at least 2D>2, the remaining direct-channel inverse must cancel
the mixed term by contributing -(2D^2/3)u at this order. On the diagonal
the pole alone would give twice the correct z^2 coefficient. Testing the
full inverse for that cancellation is necessary; doubling or halving the
three-pairing sum to compensate would be incorrect.

## Contours and limits

- A sufficient initial domain is D>1, 1<H<min(3/2,D), u,v>0. For the
  leading deformation choose 0<c_old<tau0<c_new<min(2,2D); c_new is fixed
  as H decreases sufficiently close to one. No higher exchange pole or
  external Gamma(D-t/2) pole is then crossed.
- Initially choose -c_old<Re(s)<0. Shift t first with this s contour.
  The residue integral must satisfy -tau0<Re(s)<0. After the t shift,
  the new double integral's s contour can be moved within -c_new<Re(s)<0.
  Using the new fixed s contour for the residue without checking its
  narrower strip can cross Gamma((s+tau0)/2) poles and lose terms.
- The J identity and combined residue continue to complex v off the
  nonpositive real axis using consistent principal branches. Positive v,
  including v>1 in a crossed channel, needs no branch prescription beyond
  the real logarithm. Powers of u use a consistent branch as well.
- The H->1 residue limit is at fixed nonzero u and v, and is locally
  uniform on compact positive ranges. It is not uniform as v->0, where
  the logarithm diverges, or in simultaneous limits with a log(u) finite.
- The three-channel identity assumes the complete seed exchange,
  including its regular term. Crossing cannot fix an independently
  allowed quartic contact interaction. The stated zero independent
  finite scalar quartic and fixed two-point normalization remain inputs.
- Nothing here proves convergence of the full modular entropy integral,
  interchange of all channel, inverse, and H limits, or the finite pole-sum
  errors of a numerical implementation. Those checks remain with the
  parent calculation.

## Independent ground-scalar logarithm

The parent's subsequent direct-channel algebra is confirmed. Throughout
this section write mathcal M=M_1/G, so all coefficients multiply G in
the physical correlator. The result below uses the Mellin amplitude and
Barnes identities, not a radial energy shift or numerical fit.

### Double-pole orientation

At t=2D+epsilon,

\[
 \Gamma(D-t/2)^2=\frac4{\epsilon^2}+O(\epsilon^{-1}),
 \qquad
 u^{t/2}=u^D\left[1+\frac\epsilon2\log u+O(\epsilon^2)\right].
\]

For 0<u<1, shift the upward t contour to the right. Its contribution is
minus one half the residue. The log(u) term in that residue is
2u^D log(u) times the remaining integrand at t=2D. Thus the direct
coefficient of u^D log(u), at leading order in 1-v, is exactly -I, with

\[
 I=\int\frac{d\alpha}{2\pi i}
 \Gamma(\alpha)^2\Gamma(D-\alpha)^2
 \mathcal M(-2\alpha,2D),\qquad 0<\Re\alpha<D.
\]

Here alpha=-s/2 restores the upward Barnes orientation and converts
ds/(4 pi i) to d alpha/(2 pi i). There is no further factor of two.
The v-dependent factor becomes v^{alpha-D}; setting v=1 selects the
constant term of the leading-twist coefficient. Higher spins start with
positive powers of 1-v. On the diagonal they affect higher powers of z,
so this determines the leading ground-scalar logarithm. The direct C_1
correction has no log(u) and does not change I.

### Spectral sum and Barnes moment

At t=2D, canceling a common hypergeometric parameter and applying Gauss
summation gives

\[
\begin{aligned}
 S_D(2D)
 &=\frac1{2D}{}_3F_2(1-D,1-D,-D;2,1-D;1)\\
 &=\frac1{2D}{}_2F_1(1-D,-D;2;1)\\
 &=\frac{\Gamma(2D)}{D^2(D+1)\Gamma(D)^2}.
\end{aligned}
\]

First take generic noninteger D>1. For integer D=N>=2, the original
spectral series terminates at m=N-1; its apparent t=2N singularity is
removable. The formula extends continuously to these values. This avoids
treating a hypergeometric lower nonpositive integer as an ordinary
uncanceled parameter.

Barnes' first lemma supplies both moments directly:

\[
 J_D=\int\frac{d\alpha}{2\pi i}
 \Gamma(\alpha)^2\Gamma(D-\alpha)^2
 =\frac{\Gamma(D)^4}{\Gamma(2D)},
\]
\[
\begin{aligned}
 B_D&=\int\frac{d\alpha}{2\pi i}
 \alpha(D-\alpha)\Gamma(\alpha)^2\Gamma(D-\alpha)^2\\
 &=\frac{\Gamma(D+2)\Gamma(D+1)^2\Gamma(D)}{\Gamma(2D+2)},
 \qquad
 \frac{B_D}{J_D}=\frac{D^2(D+1)}{2(2D+1)}.
\end{aligned}
\]

The numerator in B_D follows by replacing one Gamma(alpha) with
Gamma(alpha+1) and one Gamma(D-alpha) with Gamma(D-alpha+1). Since
s(s+2D)=-4 alpha(D-alpha), substitution into the already established
Mellin amplitude yields

\[
 I=\frac{8D^2}{\Gamma(D)^2}S_D(2D)B_D
   -\frac{2D^2\Gamma(2D-1)}{\Gamma(D)^4}J_D
 =\frac{4D^2}{2D+1}-\frac{2D^2}{2D-1}
 =\frac{2D^2(2D-3)}{4D^2-1}.
\]

Therefore K_pair=-I=-2D^2(2D-3)/(4D^2-1). This independently matches
the radial pair result; that result was not an input to the evaluation.

### Two crossed contributions

In the common Mellin variables, the second and third pairing amplitudes
are respectively

\[
 \mathcal M(s,2D-s-t),\qquad
 \mathcal M(t-2D,s+2D).
\]

At t=2D these reduce, using exchange symmetry, to mathcal M(0,-s)
and mathcal M(0,s+2D). Their Barnes integrals agree after
alpha -> D-alpha. Each crossed diagram's u^D log(u) coefficient has
the measure -dt'/(4 pi i), whereas the number-channel anomalous-dimension
projection (172) has -dt'/(2 pi i). Each complete crossed diagram
therefore gives K_number/2, not K_number.

The pinch must still be included in this reasoning. It can be checked
directly at H=1 without exchanging a pinched contour with a limit.
The fixed-contour amplitude at s=0 is the regular constant, and its
Barnes integral gives +2D^2/(2D-1) per crossed diagram. The explicit
corrections are

\[
 (u/v)^D C_1(v,u),\qquad u^D C_1(1/u,v/u).
\]

At leading order in small u and 1-v, each contributes
-2D^2 u^D log(u). Consequently each full crossed coefficient is

\[
 -2D^2+\frac{2D^2}{2D-1}
 =-\frac{4D^2(D-1)}{2D-1}=\frac{K_{\rm number}}2.
\]

Omitting the explicit pole corrections would lose the entire negative
term here, even though mathcal M(0,t) has a finite pointwise H=1 limit.

### Identical-scalar normalization and final coefficient

For unit-normalized external operators the free squared OPE coefficient
of the normalized ground double trace is 2. With dimension
2D+G K+O(G^2) and squared OPE coefficient 2+G a_1+O(G^2), its leading
contribution is

\[
 (2+G a_1+O(G^2))u^{D+GK/2+O(G^2)}
 =2u^D+G u^D[a_1+K\log u]+O(G^2).
\]

Thus the full coefficient of u^D log(u) is the binding coefficient
K=K_pair+K_number. On z=bar z, u=z^2 and log(u)=2log(z), giving

\[
 \boxed{[z^{2D}\log z]F_1(z,z)
 =2(K_{\rm pair}+K_{\rm number})
 =-\frac{4D^2(8D^2-2D-7)}{4D^2-1}.}
\]

At D=3/2, K_pair=0, K_number=-9/2, and this coefficient is exactly -9.
Symbolic Gamma recurrence and rational simplification independently
checked the moment ratio, I, and the final expression. No numerical
quadrature or fit was used in this check.

These statements hold for the specified tree exchange and contact
prescription, real D>1, and fixed physical external dimension and
two-point normalization. A varying external dimension would introduce
additional disconnected logarithms. In a degenerate scalar sector the
correlator fixes the OPE-weighted anomalous-dimension combination; a
diagonal matrix element need not be an individual eigenvalue until
mixing is resolved. The local OPE coefficient above does not establish
the complete entropy integral or uniform control of its endpoints.

## Uniform inverse, entropy endpoints, and pole-truncation certificate

The following supplies the tree-level inverse and endpoint control left
open above. It concerns the specified dimensionally continued exchange
and its one-dimensional entropy functional. It does not control the
remainder of the physical expansion in G.

### Uniform H limit on the fixed contour

Fix D>1 and 0<c<1/2, and choose

\[
 0<\eta<\min(2c,D-1,1/2),\qquad 1\le H\le1+\eta.
\]

On alpha=c+ix, beta=c+iy, t=2(alpha+beta), the separation from every
exchange pole is bounded below by

\[
 \delta=\min(4c-2\eta,2-4c)>0.
\]

The weights w_m(H) are nonnegative, their sum W_H is the continuous
Gamma ratio given above, and hence

\[
 |S_H(4c+2i(x+y))|\le W_H/\delta
 \le\max_{1\le H\le1+\eta}W_H/\delta.
\]

The uniform large-m Gamma-ratio estimate
w_m(H)=O(m^{1+eta-2D-2}) also gives a summable majorant. It applies after
finitely many terms even when H-D is a negative integer; those initial
weights are continuous polynomials divided by positive denominators.
Thus S_H tends pointwise to S_1 on this contour. The exact finite-H
moment reduction implies, with a constant independent of H,x,y,

\[
 |\mathcal M_H(-2\alpha,2(\alpha+\beta))|
 \le K(1+|x|+|y|)^2.
\]

All Gamma factors in the inverse are independent of H. Their absolute
product is bounded by a polynomial times

\[
 \exp[-\pi(|x|+|y|+|x+y|)].
\]

It is integrable on the frequency plane, including the direction x=-y.
The remaining power has modulus u^(2c)v^(-c) for positive u,v. Dominated
convergence therefore justifies H->1 inside the unbounded fixed-contour
inverse, locally uniformly for positive u,v. More strongly, the absolute
difference of the two inverses is at most epsilon_H u^(2c)v^(-c), where
epsilon_H->0. This establishes the inverse-limit step, not just a
pointwise limit of its Mellin amplitude. Adding the already controlled
leading-pole correction gives the single-exchange limit.

### Explicit H=1 inverse bound

Let B_D(u,v) be the H=1 fixed-contour part, excluding the explicit pole
correction C_1. Set

\[
 g=\min(4c,2-4c),\quad W=\frac{\Gamma(2D)}{\Gamma(D+1)^2},\quad
 C_0=\frac{2D^2\Gamma(2D-1)}{\Gamma(D)^4},
\]
\[
 A_0=\frac{\Gamma(2c)}{2^{2c}},\qquad
 A_2=\frac{\Gamma(2c+2)}{2^{2c+2}}.
\]

The elementary Gamma Fourier integral and the recurrence
Gamma(alpha+1)=alpha Gamma(alpha) give

\[
 \int_{\mathbb R}\frac{dx}{2\pi}|\Gamma(c+ix)|^2=A_0,\qquad
 \int_{\mathbb R}\frac{dx}{2\pi}|c+ix|^2|\Gamma(c+ix)|^2=A_2.
\]

The first identity follows, for example, by Fourier inversion of
Gamma(c+ix)Gamma(c-ix)/Gamma(2c), the beta integral in the variable
log(q/(1-q)); at zero Fourier argument q=1/2. Cauchy-Schwarz then gives
integral |alpha| |Gamma(alpha)|^2 dx/(2 pi) <= sqrt(A_0 A_2).
Also |Gamma(D-2c-i(x+y))| <= Gamma(D-2c), by the real Euler integral,
and |S_1(t)|<=W/g. Since s(s+t)=-4 alpha beta,

\[
 |B_D(u,v)|\le C\,u^{2c}v^{-c},\qquad
 C=\Gamma(D-2c)^2
 \left[\frac{8D^2}{\Gamma(D)^2}\frac Wg A_0A_2+C_0A_0^2\right].
\]

At c=1/4, g=1, so the stated |S_1|<=W is correct. At the further
specialization D=3/2 the displayed constant is exactly C=60/pi.

### Three-channel endpoint control

For u=z^2, v=(1-z)^2, the three fixed-contour bounds have spatial factors

\[
 z^{4c}(1-z)^{-2c},\qquad
 z^{2D-2c}(1-z)^{4c-2D},\qquad
 z^{2D-2c}(1-z)^{-2c}.
\]

The direct pole correction is O(z^2), improving the proposed O(z) bound.
Each crossed pole correction is O(z^(2D)(1+|log z|)). Consequently, for
z->0 and z<=A<1, the full H=1 exchange obeys an absolute bound of the form

\[
 |F_1(z,z)|\le K_{A,D,c}
 [z^{4c}+z^{2D-2c}+z^2+z^{2D}(1+|\log z|)].
\]

Under z=A(1-x^2), this is integrable at x=1; x=0 is nonsingular when
A<1. Thus the tree-level coefficient Q_1=(1/2) integral_0^1 F_1 dx exists
as an absolutely convergent integral for every fixed 0<A<1. This proves
endpoint control without relying on cancellations between channels.

The domination can also be made uniform for H in the interval above.
To see this for the explicit pole, put b=H+1 in its hypergeometric
function. Euler's integral, split at q=1/2, gives the uniform bound

\[
 {}_2F_1(b,b;2b;1-v)\le K_\eta(1+|\log v|),
 \qquad 0<v\le1,\quad 2\le b\le2+\eta.
\]

On q>=1/2, setting r=1-q bounds the relevant integrand by
1/(r+v/2); on q<=1/2 it is uniformly bounded. The Euler prefactor is
bounded on the stated compact b interval. Near z=0 the direct residue
is uniformly O(z^2), since u^(H-1)<=1. The second residue is uniformly
O(z^(2D)(1+|log z|)). For the third use the exact within-pair symmetry
C_H(U,V)=C_H(U/V,1/V), turning C_H(1/u,v/u) into C_H(1/v,u/v), to obtain
the same bound. Interior z intervals are controlled by continuity.

Together with the fixed-contour estimate, this justifies passing H->1
through this tree-level entropy functional at every fixed A<1. There is
no claim of uniformity as A->1, or of identifying the dimensionally
continued functional with a higher-dimensional entropy observable.

### Certified spectral tail at D=3/2

Define S_N(t)=sum_{m=0}^{N-1} w_m/(t-2m); N counts the retained terms,
including m=0. For m>=1 the weight has the exact expression

\[
 w_m=\frac{\binom{2m-2}{m-1}^2}
 {4\,16^{m-1}m^2(m+1)}\le\frac1{4m^4}.
\]

For completeness, B_k=binom(2k,k)^2/16^k satisfies B_0=1 and
B_(k+1)/B_k=(2k+1)^2/[4(k+1)^2] <= (k+1)/(k+2).
The latter inequality reduces to 3k+2>=0. Thus B_k<=1/(k+1), which
proves the weight bound.

For N>=2 and 0<c<1/2, |t-2m|>=2m-4c>=m for every m>=N. Therefore,
uniformly over the entire frequency plane,

\[
 |S_1(t)-S_N(t)|\le\frac14\sum_{m=N}^\infty m^{-5}
 \le\frac1{16(N-1)^4}.
\]

Only the spectral factor is truncated; the regular constant and pole
correction remain exact. Repeating the inverse estimate gives

\[
 |E(u,v)-E_N(u,v)|\le T_N u^{2c}v^{-c},\qquad
 T_N=\frac{\Gamma(D-2c)^2}{16(N-1)^4}
       \frac{8D^2}{\Gamma(D)^2}A_0A_2,
 \quad D=3/2.
\]

This is an absolute error bound for the exact frequency inverse, not a
relative error bound or a claim about its numerical evaluation.

### Entropy pole-tail bound

Use the same N and c in all three channels, and set
J(p)=sqrt(pi) Gamma(p+1)/[4 Gamma(p+3/2)]. Since
(1/2) integral_0^1 [A(1-x^2)]^p dx=J(p) A^p and all powers of 1-z
in the three displayed factors are negative, 1-z>=1-A gives

\[
\begin{aligned}
 |Q_1(A)-Q_{1,N}(A)|\le T_N\{&
 J(4c)A^{4c}(1-A)^{-2c}\\
 &+J(2D-2c)A^{2D-2c}
 [(1-A)^{4c-2D}+(1-A)^{-2c}]\},\quad D=3/2.
\end{aligned}
\]

This confirms the proposed normalization and all three spatial factors.
At c=1/4 it simplifies to the exact explicit certificate

\[
 \boxed{|Q_1-Q_{1,N}|\le\frac{27}{64(N-1)^4}
 \left\{\frac{A}{3\sqrt{1-A}}
 +\frac{5\pi A^{5/2}}{64}
 [(1-A)^{-2}+(1-A)^{-1/2}]\right\}.}
\]

The certificate covers only omission of poles m>=N in the H=1 spectral
series at D=3/2. Frequency cutoff, frequency discretization, entropy
quadrature, roundoff, and numerical evaluation of the explicit pole have
not been certified. Neither this bound nor dominated convergence of the
tree integrals controls higher orders in physical G or differentiation
of a family of full interacting states.

## Exact-arithmetic Mellin quadrature bounds

The additional Poisson and finite-lattice argument is valid, with the
restrictions and asymmetric crossing powers made explicit below. This
extends the preceding certificate to frequency discretization and cutoff
for the centered lattice used in the script. It still excludes roundoff,
special-function evaluation error, final entropy quadrature, and the
physical G remainder. This section concerns H=1.

### Shifted-contour absolute integrals

For 0<a,b<1/2 and D>1, define

\[
 A_0(a)=\frac{\Gamma(2a)}{2^{2a}},\quad
 A_2(a)=\frac{\Gamma(2a+2)}{2^{2a+2}},\quad
 g(a,b)=\min(2(a+b),2-2(a+b)),
\]
\[
\begin{aligned}
 B(a,b)=\Gamma(D-a-b)^2\bigg[&
 \frac{8D^2W}{\Gamma(D)^2g(a,b)}
 \sqrt{A_0(a)A_2(a)A_0(b)A_2(b)}\\
 &+C_0 A_0(a)A_0(b)\bigg].
\end{aligned}
\]

Here W and C_0 are as above. The same Gamma moment proof bounds the
absolute integral of the complete inverse kernel on alpha=a+ix,
beta=b+iy by B(a,b) u^(a+b) v^(-b). This is an L1 bound on the kernel,
not just a bound on its possibly oscillatory integral. It also holds
with S_N in place of S, since the positive partial weight sum is <=W.

### Infinite-lattice error

Let h>0 be the frequency step, and fix r>0 with
0<c-r<c+r<1/2. The inverse kernel is analytic in the corresponding
closed rectangular tube of x,y shifts: Re(alpha),Re(beta)>0,
Re(alpha+beta)<1<D, and 0<Re(t)<2 keep all Gamma and exchange poles
away. Stirling bounds give rapid decay, uniformly in those shifts.
Thus Poisson summation and independent contour shifts for each Fourier
mode apply. Define

\[
 q=e^{-2\pi r/h},\qquad \rho=\frac q{1-q},
\]
\[
 \mathcal A=\{(c-r,c),(c+r,c),(c,c-r),(c,c+r)\},\qquad
 \mathcal C=\{(c+\sigma r,c+\tau r):\sigma,\tau\in\{-1,1\}\}.
\]

For one channel, the difference between the exact inverse and its
infinite lattice is bounded by

\[
 \rho\sum_{(a,b)\in\mathcal A} B(a,b)u^{a+b}v^{-b}
 +\rho^2\sum_{(a,b)\in\mathcal C}B(a,b)u^{a+b}v^{-b}.
\]

Each nonzero Fourier mode supplies q^(|m|+|n|). The four axes sum with
rho and the four open quadrants with rho^2, so there is no extra factor
two or four outside the displayed sums. The normalization matches
h^2/(2 pi)^2 times the lattice sum and dx dy/(2 pi)^2 in the integral.

For the full three-channel entropy bound, define

\[
\begin{aligned}
 \Phi_A(a,b)={}&J(2a+2b)A^{2a+2b}(1-A)^{-2b}\\
 &+J(2D-2b)A^{2D-2b}(1-A)^{2a+2b-2D}\\
 &+J(2D-2a)A^{2D-2a}(1-A)^{-2b}.
\end{aligned}
\]

The underlying three spatial factors are respectively
u^(a+b)v^(-b), u^(D-b)v^(a+b-D), and u^(D-a)v^(-b).
In particular the third pairing has z power 2D-2a, whereas the second
has 2D-2b. Since a+b<1<D, every displayed exponent of 1-A comes from a
negative exponent of 1-z, and the same entropy moment bound applies.
The infinite-lattice entropy error is at most

\[
 \mathcal E_{\rm mesh}(A)=
 \rho\sum_{\mathcal A}B(a,b)\Phi_A(a,b)
 +\rho^2\sum_{\mathcal C}B(a,b)\Phi_A(a,b).
\]

### Finite-lattice tail

For x>=0 set f_j(x)=|Gamma(c+j/2+ix)|^2 for j=0,2, and
f_1(x)=sqrt(f_0(x)f_2(x))=|c+ix| |Gamma(c+ix)|^2. Both f_0 and f_2
are decreasing, because for a>0 and x>0

\[
 \frac d{dx}\log|\Gamma(a+ix)|^2
 =-2\Im\psi(a+ix)
 =-2\sum_{k=0}^\infty\frac{x}{(k+a)^2+x^2}<0.
\]

Let the retained indices be -n,...,n, with integer n>=1, and put L=nh.
For j=0,2, monotonicity implies

\[
 \frac h{2\pi}\sum_{|k|>n}f_j(kh)
 \le\int_{|x|>L}\frac{dx}{2\pi}f_j(x).
\]

The Gamma Fourier identity continued to an imaginary argument is

\[
 \int_{\mathbb R}\frac{dx}{2\pi}e^{\lambda x}
 |\Gamma(a+ix)|^2
 =\frac{\Gamma(2a)}{[2\cos(\lambda/2)]^{2a}},
 \qquad a>0,\quad |\lambda|<\pi.
\]

For any 0<lambda<pi it gives valid continuous and discrete tail bounds

\[
 t_0=\frac{2e^{-\lambda L}\Gamma(2c)}{[2\cos(\lambda/2)]^{2c}},\qquad
 t_2=\frac{2e^{-\lambda L}\Gamma(2c+2)}{[2\cos(\lambda/2)]^{2c+2}},\qquad
 t_1=\sqrt{t_0t_2}.
\]

The factor 2 accounts for the two tails; it is a safe Chernoff bound.
Cauchy-Schwarz supplies t_1 for the discrete f_1 tail as well. The full
lattice sums are bounded by

\[
 d_0=A_0(c)+\frac h{2\pi}\Gamma(c)^2,\quad
 d_2=A_2(c)+\frac h{2\pi}\Gamma(c+1)^2,\quad
 d_1=\sqrt{d_0d_2}.
\]

The extra term in d_0,d_2 is precisely the central lattice point; the
two noncentral monotone sums are bounded by the corresponding integrals.
Writing P=8D^2W/[Gamma(D)^2 g(c,c)], a union bound on the two omitted
coordinate strips yields the proposed constant

\[
 \mathcal L=\Gamma(D-2c)^2[2P t_1d_1+2C_0t_0d_0].
\]

Thus the one-channel finite-lattice tail is at most
mathcal L u^(2c)v^(-c), and the integrated three-channel tail is at most
mathcal L Phi_A(c,c). Counting their intersection twice only enlarges
this bound. As with B, using W makes this valid for either S or S_N.

The suggested lambda=pi-(2c+1)/L is admissible when L>(2c+1)/pi.
An exact minimizer of the displayed t_1 bound is
lambda=2 arctan(2L/(2c+1)), which lies in (0,pi) for every L>0.
Neither choice is required for validity or asserted to minimize the
whole sum mathcal L. In the script, L is n h with n=ceil(cutoff/h),
not necessarily the nominal cutoff supplied as input.

### Combined scope

At D=3/2, let Q_1 be the exact tree entropy coefficient, and let
Q_(N,h,n) be the exact entropy integral of the finite-pole, finite-lattice
expression, including the exact explicit leading-pole corrections in
all three channels. The triangle inequality gives

\[
 \boxed{|Q_1-Q_{N,h,n}|
 \le T_N\Phi_A(c,c)+\mathcal E_{\rm mesh}(A)
       +\mathcal L\Phi_A(c,c).}
\]

The decomposition compares the full spectral inverse with its N-term
inverse, that inverse with its infinite lattice, and then that lattice
with its retained square. All bounds use the same normalization and
can therefore be added. The mesh and lattice bounds themselves hold
for any real D>1; the displayed T_N certificate is specific to D=3/2
and N>=2.

This is an analytic error certificate for Mellin pole truncation and
Mellin quadrature in exact arithmetic, propagated through the exact
entropy integral. An additional error bound is still needed for the
final x quadrature, floating-point computations, and any approximate
evaluation of the explicit pole formula. Refinement checks do not supply
those bounds. No part of this argument controls higher orders in G.
