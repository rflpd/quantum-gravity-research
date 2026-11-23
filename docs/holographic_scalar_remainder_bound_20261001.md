# Explicit fixed-tree scalar remainder bound

Date: 2026-10-01. This note bounds the exact, fixed-physical-D=3/2,
unit-normalized minimal Einstein-real-scalar tree correlator, with no
independent quartic. It uses the complete Mellin inverse, including its
explicit collision term P. It does not bound higher orders in G or mixture
epsilon, and its optional floating evaluations are not outward certificates.

Inputs: the [finite coefficient argument](holographic_scalar_finite_argument_20261001.md),
the independent [direct review](holographic_scalar_finite_direct_review_20261001.md)
and [number review](holographic_scalar_finite_number_review_20261001.md),
and the gamma-moment method in
[holographic_mellin_error_budget.py](../scripts/holographic_mellin_error_budget.py).
Only this document is written. Entropy/coefficient implementation remains
with the parent; section 8 supplies its analytic bound interface.

## 1. Statement and fully specified constants

Fix any cutoff 0<r<=1/16. For every 0<z<=r, put

\[
 R(z)=F_1(z,z)-T(z,z)-z^3[-9\log z+a_1],\qquad
 T(z,z)=\frac32z^2{}_2F_1(2,2;4;z).
\]

Here a1 is the exact coefficient established in the finite argument,
not a rounded estimate:

\[
 a_1=\frac{33}{8}+\frac{144L}{\pi}-36\log2,\quad
 L=\frac{\pi^2}{64}-\frac{3\pi^2}{256}
 \int_0^1\frac{{}_2F_1(-1/2,-1/2;2;t)-1}{t}
 {}_2F_1(3/2,3/2;4;1-t)\,dt.
\]

The integral is convergent and its rigorous coefficient enclosure is
already supplied by the finite argument. The bound below requires no
numerical evaluation of it. The result is

\[
 \boxed{|R(z)|\le C_X z^{13/4}+C_D z^{7/2}
       +C_{4\ell}z^4|\log z|+C_4z^4+C_{5\ell}z^5|\log z|.}       \tag{1}
\]

Every constant below is an explicit function of r using only Gamma,
Euler's constant, logarithms, rational operations and square roots.
There are no unknown suprema or unevaluated frequency tails.
One may use r=1/16 uniformly, or r=A when applying the entropy bound.

Define

\[
 D=\frac32,\quad c=\frac14,\quad e=\frac18,\quad b=D-c=\frac54,
 \quad v=(1-r)^2,\quad \lambda=-\log v,\quad h=\frac2{1-r},
\]
\[
 B=\frac{72}{\pi},\quad C=\frac{72}{\pi^2},\quad W=\frac{32}{9\pi},
 \quad g(a)=\frac{\Gamma(2a)}{2^{2a}}.
\]

For nonnegative integers k, let

\[
 M_{2k}(a)=g(a+k),\qquad
 M_{2k+1}(a)=\sqrt{g(a+k)g(a+k+1)}.
\]

If p(X)=sum_n p_n X^n has nonnegative coefficients, define the finite
algebraic functional

\[
 \mathcal M[p]=\sum_n p_n M_n(c).                         \tag{2}
\]

Only polynomials of degree at most four occur. Put

\[
 p_0=\gamma_E+|b-1|(b^{-1}+2),\qquad p_1=b^{-2}+b^{-1},
 \quad s=\frac{64}{45\pi},\quad s_1=\frac{1024}{675\pi},
\]
\[
 P_*(X)=BsX(X+1)+C,\qquad F=v^{-b}\Gamma(b)^2,
\]
\[
 N_A=F\mathcal M[(X+1)P_*(X)],
\]
\[
 N_Q=F\mathcal M\left[
 \{(X+1)(2p_0+2p_1X+\lambda)+1\}P_*(X)
 +B X(X+1)\{s+s_1(X+1)\}\right].                       \tag{3}
\]

The constants controlling the crossed residue derivatives are

\[
 K'=v^{-c}\Gamma(b)^2 C M_1(c),
\]
\[
 H'=v^{-c}\Gamma(b)^2
 \left[2BW M_2(c)+C\{(2\gamma_E+2p_0+\lambda)M_1(c)
                         +2p_1M_2(c)+M_0(c)\}\right],
\]
\[
 k_* =\frac94,\qquad h_* =\frac94+18\log2+\frac{9\pi}{8}.
                                                               \tag{4}
\]

Now set

\[
 C_D=16v^{-3/2}\Gamma(3/4)^2
       [2BW M_1(c)M_1(3/2)+C M_0(c)M_0(3/2)],
\]
\[
 X_0=v^{-e}\Gamma(D-c+e)^2g(1-e)
         [4BW M_1(c)/e+C M_0(c)/e^2],
 \qquad C_X=(v^{-D}+v^{-e})X_0,                            \tag{5}
\]
\[
 C_T=9+\frac{63}{5v}+\frac{27}{20(1-r)},
\]
\[
 C_{4\ell}=2hN_A+2h\{v^{-D}(Dk_*+K')+K'\},
\]
\[
 C_4=C_T+h(N_Q+2\gamma_EN_A)
       +h\{v^{-D}(Dh_*+H')+k_*+K'\lambda+H'\},
\]
\[
 C_{5\ell}=\frac{18(v^{-D}+v^{-1})}{1-r^2/v}.             \tag{6}
\]

All denominators are positive on the stated cutoff range. In particular
r^2/v<=1/225. Formulas (2)-(6), not the decimals below, define the bound.

## 2. Moment and spectral inequalities

For a>0 the beta integral/Fourier inversion identity gives

\[
 \int_{\mathbb R}|\Gamma(a+iy)|^2\frac{dy}{2\pi}=g(a).
\]

For example, write Gamma(a+iy)Gamma(a-iy) as Gamma(2a) times
the beta integral on (0,infinity); Fourier integration picks its value
at log(t)=0 and gives the displayed normalization. The identity can
equivalently be justified first with a Gaussian Fourier regulator and
then its approximate-identity limit.
Since each factor |a+j+iy|>=|a+iy|,

\[
 |a+iy|^{2k}|\Gamma(a+iy)|^2
       \le |\Gamma(a+k+iy)|^2.
\]

Integration and Cauchy-Schwarz for the odd powers prove

\[
 \int_{\mathbb R}|a+iy|^n|\Gamma(a+iy)|^2\frac{dy}{2\pi}
       \le M_n(a).                                      \tag{7}
\]

These are whole-line bounds; no truncated numerical integral is used.
In the script's notation, g(a+k)=gamma_moment(a,2k).
Also |Gamma(a+iy)|<=Gamma(a) follows directly from Euler's integral.

Write S(q)=S_D(2q)=sum_m w_m/[2(q-m)]. Positivity and the Gauss sum
sum_m w_m=W imply

\[
 |S(q)|\le\frac{W}{2\delta},\qquad
 \delta=\operatorname{dist}(\Re q,\mathbb Z_{\ge0})>0.     \tag{8}
\]

At q=D, S(D)=s and |S'(D)|=s1, with the derivative at fixed external D.
For later derivatives of Gamma, the convergent digamma series gives

\[
 |\psi(b+iy)|\le p_0+p_1|y|.                            \tag{9}
\]

Indeed |psi(b)|<=gamma_E+|b-1|(1/b+2), using
sum_(n>=1) n^(-2)<=2 in the difference from psi(1). Also
|psi(b+iy)-psi(b)|<=|y|sum_(n>=0)(n+b)^(-2)
<=|y|(b^(-2)+b^(-1)). This proves (9) without an unspecified digamma norm.

## 3. Direct shifted contour

Use the complete inverse and upward contours of the direct review:

\[
 E(U,V)=P(V)+\int\frac{dq}{2\pi i}U^q\Gamma(D-q)^2
                    \mathcal A(q,V),
\]
\[
 \mathcal A(q,V)=\int_{\Re\alpha=c}\frac{d\alpha}{2\pi i}
 \Gamma(\alpha)^2\Gamma(q-\alpha)^2 V^{\alpha-q}
          [B\alpha(q-\alpha)S(q)-C].                    \tag{10}
\]

Move Re(q)=1/2 to 7/4, crossing precisely q=1 and q=D. The new
integral is denoted R_D. Set beta=q-alpha; the imaginary-variable change
has unit Jacobian, and Re(beta)=3/2. On this line (8) gives |S|<=2W.
The apparently negative-real-part Gamma factor is handled explicitly:

\[
 |\Gamma(-1/4-it)|
 =\frac{|\Gamma(3/4-it)|}{|-1/4-it|}
 \le4\Gamma(3/4).
\]

On U=z^2 and V=(1-z)^2>=v, |U^qV^(-beta)|<=z^(7/2)v^(-3/2).
Drop the bounded Gamma(D-q) factor, then use the independent alpha and
beta moments (7). This proves

\[
 |R_D(z^2,(1-z)^2)|\le C_D z^{7/2}.                    \tag{11}
\]

The finite contour deformation is justified by the exponential Gamma
decay established in the direct review; its horizontal sides vanish.
The recurrence above supplies an explicit bound for its remaining line,
not an attempt to apply Euler's integral at a negative real part.

## 4. Direct scalar residue and its V variation

The negative q=D residue equals

\[
 z^3[-\mathcal A(D,V)\log U
       -\partial_q\mathcal A(D,V)-2\gamma_E\mathcal A(D,V)].
                                                               \tag{12}
\]

The reviewed exact identities are A(D,1)=0 and partial_q A(D,1)=3/8.
To bound the variation, let tau=log V, alpha=c+iy, beta=b-iy and
X=|alpha|. Then |beta|<=X+1, |y|<=X and |tau|<=lambda.
The absolute polynomial in (10) is at most P_*(X), while
|Gamma(beta)|^2<=Gamma(b)^2 and |V^(-beta)|<=v^(-b).
Consequently (3) and (7) give, uniformly for log v<=tau<=0,

\[
 |\partial_\tau\mathcal A(D,e^\tau)|\le N_A,\qquad
 |\partial_\tau\partial_q\mathcal A(D,e^\tau)|\le N_Q.    \tag{13}
\]

For clarity, differentiating the integrand in q replaces its bracket
M=B alpha beta S-C by

\[
 (2\psi(\beta)-\tau)M+B\alpha(S+\beta S').
\]

A subsequent tau derivative multiplies this expression by -beta and
adds -M. Bounding these terms with (9) gives exactly the polynomial
defining N_Q, including its +1 term. This also includes the derivative
of the factor beta in the exchange numerator.

Since |log V|=-2log(1-z)<=hz, (13) implies

\[
 |\mathcal A(D,V)|\le hzN_A,\quad
 |\partial_q\mathcal A(D,V)-3/8|\le hzN_Q.
\]

Subtracting -3z^3/8 from (12) therefore costs at most

\[
 2hN_Az^4|\log z|+h(N_Q+2\gamma_EN_A)z^4.               \tag{14}
\]

This deliberately uses a first-derivative bound. The stronger cancellation
A(D,V)=O((1-V)^2) in the direct review would improve its logarithmic
power, but is not needed for this explicit estimate.

## 5. Complete stress subtraction

Let x=1-V=2z-z^2, f(t)=2F1(2,2;4;t), and j(t)=2F1(1,2;4;t).
The exact collision term and q=1 residue are

\[
 P(V)=\frac34 x^2f(x),\qquad E_{q=1}=-\frac32z^2j(x).
\]

The coefficients of f are 6(n+1)/[(n+2)(n+3)]; after n=1 they
are at most 9/10. The coefficients of j are 6/[(n+2)(n+3)];
after n=1 they are at most 3/10. Thus, for 0<=t<1,

\[
 |f(t)-1-t|\le\frac{9t^2}{10(1-t)},\qquad
 |j(t)-1-t/2|\le\frac{3t^2}{10(1-t)}.
\]

Use x<=2z, 1-x=V>=v, x/2-z=-z^2/2, and
x^2+x^3-4z^2-4z^3=z^4(-11+6z-z^2). Its absolute coefficient
is at most 11 on the stated range. These give

\[
 |P(V)-3(z^2+z^3)|\le(33/4+54/(5v))z^4,
\]
\[
 |E_{q=1}+\tfrac32(z^2+z^3)|\le(3/4+9/(5v))z^4,
\]
\[
 |T(z,z)-\tfrac32(z^2+z^3)|\le\frac{27}{20(1-r)}z^4.
\]

Adding proves

\[
 |P(V)+E_{q=1}-T(z,z)|\le C_Tz^4.                      \tag{15}
\]

In particular the bound subtracts the complete stress block, not just
its primary or its first descendant, and P alone is not identified with T.

## 6. Crossed shifted contour and collision remainder

By the reviewed within-pair identity the crossed sum is

\[
 z^3V^{-D}E(V,U)+z^3E(V^{-1},U/V),\qquad U=z^2.
\]

Temporarily write E(a,t) for either exchange. On alpha=c+iy shift
beta from 1/4+iR to -e+iR. Only beta=0 is crossed: throughout the
strip 0<Re(alpha+beta)<1, so no exchange pole is crossed.
Let R_X(a,t) be the shifted double integral. The spectral gap is e,
so |S(alpha+beta)|<=4W. On the new line,

\[
 |\Gamma(\beta)|^2\le e^{-2}|\Gamma(1-e+i\Im\beta)|^2,
\]
\[
 |\beta|\,|\Gamma(\beta)|^2
       \le e^{-1}|\Gamma(1-e+i\Im\beta)|^2.
\]

Also |Gamma(D-alpha-beta)|<=Gamma(D-c+e), and for a in [v,1/v],
|a^(alpha+beta)|<=v^(-e), because c-e=e. The independent moments
(7) now prove

\[
 |R_X(a,t)|\le X_0 t^e.
\]

Including both external prefactors and t=U or U/V gives exactly

\[
 z^3V^{-D}|R_X(V,U)|+z^3|R_X(V^{-1},U/V)|
                  \le C_X z^{13/4}.                    \tag{16}
\]

Again the reviewed Gamma decay justifies the shift and differentiation;
the explicit majorant above integrates the entire remaining line.
In addition the exact elementary collision term is

\[
 P(t)=-2D^2\log t-4D^2-\frac{4D^2t\log t}{1-t}.
\]

For the two paths, t<=r^2/v<1 and |log t|<=2|log z|. The last term,
with both prefactors, is therefore bounded by

\[
 C_{5\ell}z^5|\log z|.                                \tag{17}
\]

## 7. Crossed residue variation and assembly

The beta=0 residue at general a, combined with the first two terms of
P(t), is k(a)log t+H(a), where

\[
 J_a=\int_{\Re\alpha=c}\frac{d\alpha}{2\pi i}
       \Gamma(\alpha)^2\Gamma(D-\alpha)^2a^\alpha,
 \qquad k(a)=-2D^2+CJ_a,
\]
\[
 H(a)=-4D^2+\int_{\Re\alpha=c}\frac{d\alpha}{2\pi i}
 \Gamma(\alpha)^2\Gamma(D-\alpha)^2a^\alpha
 [B\alpha S(\alpha)+C\{2\gamma_E+2\psi(D-\alpha)-\log a\}].
                                                               \tag{18}
\]

The -C log(a) term is essential because the Mellin power is a^(alpha+beta).
The number review gives

\[
 k(1)=-\frac94,\quad
 H(1)=\frac94-18\log2+\frac{72L}{\pi},\quad
 0<L\le\frac{\pi^2}{64}.
\]

Hence |k(1)|=k_* and |H(1)|<=h_*. Differentiate (18) with respect
to log(a). For a in [v,1/v], bound a^c<=v^(-c), Gamma(D-alpha) by
Gamma(b), |S(alpha)|<=2W, and psi by (9). Equation (7) gives

\[
 |\partial_{\log a}k(a)|\le K',\qquad
 |\partial_{\log a}H(a)|\le H'.                         \tag{19}
\]

In H' the final +C M_0(c) is the derivative of -C log(a); thus the
bound retains the full finite residue, including numerator derivatives.
It follows that |k(a)-k(1)|<=K'|log a|,
|H(a)-H(1)|<=H'|log a| and |k(a)|<=k_*+K'lambda.
Finally

\[
 |V^{-D}-1|\le Dhv^{-D}z,\qquad |\log V|\le hz.
\]

For the first path, subtract z^3[k(1)log U+H(1)] from
z^3V^(-D)[k(V)log U+H(V)]. Its absolute error is at most

\[
 hz^4v^{-D}\{2(Dk_*+K')|\log z|+Dh_*+H'\}.
\]

For the second path the corresponding difference from
z^3[k(V^(-1))(log U-log V)+H(V^(-1))] is at most

\[
 hz^4\{2K'|\log z|+k_*+K'\lambda+H'\}.
\]

Together with (11), (14)-(17), these prove (1) with exactly (5)-(6).
The retained coefficients assemble to
4k(1)log z=-9log z and -3/8+2H(1)=a1. Thus no leading scalar or
stress contribution is hidden inside a remainder constant.

## 8. Exact-amplitude entropy handoff

Use the parent's established projection, keeping A=sin^2(theta/2) exact:

\[
 Q_1(A)=\frac12\int_0^1F_1(z,z)\,dx,\qquad z=A(1-x^2),
 \quad 0<A\le1/16.
\]

For p>-1 define the explicitly evaluable moments

\[
 J_p=\frac{\sqrt\pi\Gamma(p+1)}{4\Gamma(p+3/2)},\qquad
 d_p=\psi(p+3/2)-\psi(p+1)>0.
\]

They give (the endpoint z=0 is understood by continuity)

\[
 \frac12\int_0^1z^p dx=J_pA^p,\qquad
 \frac12\int_0^1z^p|\log z|dx=J_pA^p(|\log A|+d_p).
\]

No numerical integration or frequency tail is required. Only d4 and d5
are needed in the bound; these may be evaluated without digamma via

\[
 d_n=-2\log2+2\sum_{j=1}^{n+1}\frac1{2j-1}
                         -\sum_{j=1}^{n}\frac1j,\quad n=4,5.
\]

With the parent's

\[
 Q_{\rm small}(A)=\frac25 A^2
 +A^3\left[\frac8{35}(a_1-9\log A-9d)+\frac{12}{35}\right],
 \quad d=2\log2-\frac{319}{210},
\]

choose the constants above at r=A or at the common cutoff r=1/16.
Then the requested computable bound is

\[
 \boxed{\begin{aligned}
 |Q_1(A)-Q_{\rm small}(A)|\le{}&C_XJ_{13/4}A^{13/4}
                   +C_DJ_{7/2}A^{7/2}\\
 &+C_{4\ell}J_4A^4(|\log A|+d_4)+C_4J_4A^4\\
 &+C_{5\ell}J_5A^5(|\log A|+d_5)
                   +\frac{32}{105}\frac{A^4}{1-A}.
 \end{aligned}}                                                    \tag{20}
\]

The last term is the known complete-stress Taylor tail: its coefficients
after factoring (3/2)z^2 are nonnegative and at most one, so its projected
tail is at most (3/2)J4 A^4/(1-A), with J4=64/315. It is not a second
copy of (15): (15) bounds the difference between direct collision plus
exchange residue and the complete stress block, while this last term
truncates that complete block in Qsmall.

If a rounded coefficient a1_hat is used in Qsmall, add
(8/35)|a1-a1_hat|A^3, using an independently established coefficient
enclosure. Equation (20) otherwise concerns the exact a1.
No trigonometric truncation is used. The parent's theta^6 coefficient
C_theta6=a1/280+2941/58800 is separate coefficient bookkeeping;
(20) certifies the remainder against Qsmall at exact A, not a new
finite-theta error estimate against a truncated theta polynomial.

## 9. Evaluation and limitations

This callable transcription evaluates the constants, with the caller's
mpmath precision. It implements no entropy or coefficient extraction and
does not provide interval arithmetic. Rational inputs should be constructed
as mpmath values, for example `remainder_constants(mp.mpf(1)/16)`.

```python
import mpmath as mp

def remainder_constants(r):
    r = mp.mpf(r)
    if not 0 < r <= mp.mpf(1)/16:
        raise ValueError("Require 0 < cutoff <= 1/16")
    D, c, e, b = (mp.mpf(n)/d for n, d in [(3, 2), (1, 4), (1, 8), (5, 4)])
    v, h = (1-r)**2, 2/(1-r)
    lam = -mp.log(v)
    B, C, W = 72/mp.pi, 72/mp.pi**2, 32/(9*mp.pi)
    g = lambda a: mp.gamma(2*a)/2**(2*a)
    M = lambda a, n: (g(a+n//2) if n % 2 == 0 else
                       mp.sqrt(g(a+n//2)*g(a+n//2+1)))
    m0, m1, m2, m3, m4 = [M(c, n) for n in range(5)]
    p0, p1 = mp.euler+abs(b-1)*(1/b+2), 1/b**2+1/b
    s, s1 = 64/(45*mp.pi), 1024/(675*mp.pi)
    k, u, w = B*s, 2*p0+lam, 2*p1
    fac = v**(-b)*mp.gamma(b)**2
    NA = fac*(k*m3+2*k*m2+(k+C)*m1+C*m0)
    NQ = fac*(w*k*m4+k*(u+2*w)*m3+(k*(2*u+w+1)+w*C)*m2
              +(k*(u+1)+(u+w)*C)*m1+(u+1)*C*m0
              +B*(s1*m3+(s+2*s1)*m2+(s+s1)*m1))
    KP = v**(-c)*mp.gamma(b)**2*C*m1
    HP = v**(-c)*mp.gamma(b)**2*(2*B*W*m2
         +C*((2*mp.euler+2*p0+lam)*m1+2*p1*m2+m0))
    ks, hs = mp.mpf(9)/4, mp.mpf(9)/4+18*mp.log(2)+9*mp.pi/8
    CD = 16*v**(-D)*mp.gamma(1-c)**2*(2*B*W*m1*M(D, 1)+C*m0*g(D))
    X0 = v**(-e)*mp.gamma(D-c+e)**2*g(1-e)*(4*B*W*m1/e+C*m0/e**2)
    CX = (v**(-D)+v**(-e))*X0
    CT = 9+63/(5*v)+27/(20*(1-r))
    C4log = 2*h*NA+2*h*(v**(-D)*(D*ks+KP)+KP)
    C4 = CT+h*(NQ+2*mp.euler*NA)+h*(v**(-D)*(D*hs+HP)+ks+KP*lam+HP)
    C5log = 18*(v**(-D)+v**(-1))/(1-r*r/v)
    return dict(CX=CX, CD=CD, C4log=C4log, C4=C4, C5log=C5log)
```

As a diagnostic of scale, a 50-digit mpmath evaluation of the formulas
at r=1/16 gives the following approximate values:

| Constant | Approximate value |
| --- | ---: |
| C_X | 506.699177593224 |
| C_D | 422.122779269441 |
| C_4ell | 161.306657317300 |
| C_4 | 688.293942609927 |
| C_5ell | 42.514285714286 |
| C_T | 24.776 |
| N_A | 26.273983560498 |
| N_Q | 166.881290678282 |
| K' | 3.359308236893 |
| H' | 35.184113890694 |

These displayed rounded numbers must not replace the defining expressions
in a rigorous inequality. This is an analytic exact-arithmetic bound;
floating evaluation of its constants needs its own outward control if
certified numerical endpoints are wanted.

The estimate is intentionally conservative and may be much larger than
the leading scalar effect at the upper cutoff. To make this limitation
concrete, evaluating (20) with r=A gives these diagnostic sizes:

| A | Bound in (20), approximately | (8/35) abs(a1) A^3, approximately |
| --- | ---: | ---: |
| 1/16 | 2.28230e-2 | 8.27475e-4 |
| 0.01 | 4.20325e-5 | 3.38934e-6 |
| 0.001 | 2.03001e-8 | 3.38934e-9 |

The scalar scale column uses a1 approximately -14.82835 solely for
comparison. At A=1/16, Qsmall is approximately 2.27789e-3, so even the
complete approximation is smaller than this conservative error bound.
This bound does not resolve the finite scalar term at these amplitudes,
nor by itself numerically distinguish its smaller theta^6 combination.
Any different chosen A should be assessed by (20); uniform validity does
not imply useful resolution at a given amplitude. The parent's exact
finite-coefficient certificate remains a separate result and is not
weakened by this slack remainder estimate.

Read-only exact symbolic checks verified the positive polynomial in N_Q,
the stress subtraction polynomial, C_T=3097/125 at r=1/16, and the
logarithmic moments d4 and d5. The callable transcription was executed
directly from this document; its 60/90-digit constant evaluations differed
by less than 2e-61 relatively. This checks transcription and numerical
stability, not outward rounding or the analytic proof by itself.

Nevertheless all constants
stay finite as r decreases to zero, and the leading error powers are
strictly above z^3 and A^3. It provides an explicit rate for the fixed-tree
coefficient extraction. No obstruction was found within the stipulated
complete inverse and spectrum. Omitting P, omitting the -C log(a) residue
term, using the negative-real-part Gamma bound without recurrence, or
subtracting only the stress primary would invalidate the stated bound.

No claim is made about finite-G errors, higher-epsilon terms, additional
operators, source novelty, or outward-certified floating computations.
