# Independent first verdict on the fixed-spin bound

**Pass under the stated hypotheses.** For each integer \(j\ge67200\), either sign separately, the multiplicity in the specified open interval is greater than
\[
 \frac{4}{4096\,D n^3} e^{2cD}
 >\frac{e^{2cD}}{200D^4},\qquad n=\lfloor D/10\rfloor.
\]
I used only the conjecture and route in the brief as mathematical inputs. The argument below is conditional on the given spectral and inversion assumptions. It does not establish existence of such a spectrum.

## Projection and a uniform error estimate

Write \(P\) for the primary sum, \(Z_0\) for the vacuum, and \(v\) for the right shifted weight. Use \(p=2\pi,\ a=21/4,\ c=\pi a,\ D=\sqrt{2j/a}\ge160,\ d=1/D\). In particular \(pdj=cD\). Work first at spin \(+j\), where \(U=j+v\) and \(\Delta-j-a=2v\).

On the product of right half-planes the series converges normally by comparison with real temperatures. The inversion identity extends there by the one-variable identity theorem applied successively, with principal square roots. For \(z=d-ix,\ w=r+ix\), define
\[
 M(r)=D e^{-cD}\int_{-1/2}^{1/2} e^{-ipjx}Z(z,w)\,dx
 =D e^{-2cD}\sum_{J=j} N e^{-p(r+d)v}.
\]
Indeed the direct vacuum has only frequencies \(0,\pm1\), and the series can be projected term by term.

Let \(F(s)=s^{-1/2}(e^{c/s}-e^{(c-p)/s})\) and define
\[
 B(r)=D e^{-cD}\int_{\mathbb R} e^{-ipjx}F(z)F(w)\,dx .
\]
I claim that for \(8\le r\le0.55D\),
\[
 |M(r)-B(r)|<e^{-3D}. \tag{1}
\]

First, \(U+v\ge 11/4\) gives
\[
 P(1,1)\le Z(1/2,1/2)=2Z(2,2)
 \le 2e^{4c}+2e^{-11p/4}P(1,1),
\]
so \(P(1,1)<3e^{4c}\). On the projection interval,
\[
 \Re(1/z)\ge 3.9/D,\qquad
 \Re(1/w)\ge 1/(r+0.032).
\]
Put \(A=D/3.9,\ R=r+0.032\). Positivity, coordinatewise monotonicity of \(P\), then a second real inversion give
\[
 |P(1/z,1/w)|\le P(1/A,1/R)
 \le \sqrt{AR}\,Z(A,R)
 \le \sqrt{AR}\,(e^{c(A+R)}+3e^{4c}).
\]
Here \(A,R\ge1,\ A+R<0.81D,\ \sqrt{AR}<D\).
Since \(|zw|^{-1/2}\le\sqrt{D/8}\), the normalized dual primary contribution has modulus at most
\(2D^{5/2}e^{-0.19cD}\).

For the omitted vacuum tails, integrate \(e^{b/s}/s\) over \(c-p\le b\le c\) to obtain
\(|F(s)|\le p|s|^{-3/2}e^{c\Re(1/s)}\).
At \(|x|\ge1/2\) the two real parts sum to at most \(4/D+1/8\le0.15\). Thus the unnormalized absolute tail is at most
\(4p^2 e^{0.15c}<2000\), using the integral of \(|x|^{-3}\) on both rays. After normalization the combined error is bounded by
\[
 2D^{5/2}e^{-0.19cD}+2000D e^{-cD}
 \le 3D^{5/2}e^{-0.19cD}<e^{-3D}.
\]
For the last inequality \((0.19c-3)D-\log(3D^{5/2})>7.6\) at 160 and is increasing. This proves (1).

## Exact continuous comparison measure

Set, for \(t>0\),
\[
 g(t)=\sqrt{2/t}\left[\cosh(2\sqrt{cpt})-
                 \cosh(2\sqrt{(c-p)pt})\right]
\]
and set \(g=0\) elsewhere. Then \(F(s)=\int_0^\infty e^{-pst}g(t)\,dt\). For each cosh term substitute \(t=q^2\) and use the Gaussian integral, with prefactor \(\sqrt{2\pi/p}=1\). This holds first for real \(s>0\), then by analyticity. The difference is \(O(\sqrt t)\) at zero and grows at most as \(O(e^{2\sqrt{cpt}})\) at infinity. Thus the exponentially damped functions are in both \(L^1\) and \(L^2\). With Fourier convention \(e^{ipxt}\), \(e^{-ipjx}F(z)\) is the transform of \(g(t+j)e^{-pd(t+j)}\) and \(F(w)\) is the conjugate transform of \(g(t)e^{-prt}\). Plancherel yields
\[
 B(r)=\int_0^\infty H(v)g(v)e^{-prv}\,dv,\qquad
 H(v)=D e^{-2cD-pdv}g(j+v).
\]

We need \(0\le H\le1\) everywhere and \(H>0.4\) for \(0\le v\le0.001\). In fact \(E(t)=2\sqrt{cpt}\) satisfies \(E(j)=2cD,\ E'(j)=pd\), so concavity and \(\cosh E\le e^E\) give \(H\le2/\sqrt a<1\). For the lower estimate let \(\rho=\sqrt{1-p/c}\). For \(t\ge j\),
\[
 \cosh E(t)-\cosh(\rho E(t))
 \ge \tfrac12 e^{E(t)}(1-2e^{-(1-\rho)E(t)})
 >0.99\,e^{E(t)}/2
\]
since \((1-\rho)2cD>1100\). Hence for the small interval
\(H\ge 0.99e^{-0.001p/160}/\sqrt{a+0.002/160^2}>0.4\).

Change variables to \(y=e^{-pv},\ u=1-y\). At \(r=8\) the comparison density in \(du\) is
\[
 W(u)=H(v)g(v)e^{-7pv}/p .
\]
For \(0<u<1\) we have
\[
 0\le W(u)\le100\sqrt u,\qquad
 W(u)\ge2\sqrt u\quad(0<u\le1/n^2). \tag{2}
\]
To see this, differentiate \(\cosh(2\sqrt{bpv})\) in \(b\). Its derivative is \(2pv\,\sinh q/q\) with \(q=2\sqrt{bpv}\). Since \(1\le\sinh q/q\le e^q\), integration over a length \(p\) yields
\[
 2\sqrt2\,p^2\sqrt v\le g(v)\le
 2\sqrt2\,p^2\sqrt v\,e^{2\sqrt{cpv}} .
\]
Use \(u\le pv\le u e^{pv}\). The upper coefficient in (2) can therefore be taken as
\(2\sqrt{2p}\exp(c/6.5)<90\), by maximizing \(2\sqrt{cpv}-6.5pv\).
For the lower bound \(n\ge16\) gives \(v\le-\log(255/256)/p<0.001\), and the coefficient is at least
\(0.4\cdot 2\sqrt{2p}(255/256)^7>2\).

## A signed polynomial and its cost

Write \(\alpha=0.001,\ \beta=128,\ s=n^2u\). With \(\theta=2\arcsin\sqrt u\), put
\[
 K(y)=\left(\frac{\sin(n\theta/2)}{n\sin(\theta/2)}\right)^2,\qquad
 Q(y)=(u-\alpha/n^2)(\beta/n^2-u)K(y)^5=\sum_k q_k y^k .
\]
Use \(K(1)=1\). Squaring the modulus of the normalized geometric sum gives both \(0\le K\le\min(1,1/s)\) for \(s>0\) and
\[
 K=n^{-2}\left(n+2\sum_{m=1}^{n-1}(n-m)T_m(2y-1)\right)
\]
with \(T_m\) the Chebyshev polynomials. In the sum of absolute monomial coefficients, \(\|T_m(2y-1)\|_1\le 7^m\) by the recurrence with multipliers \(2(2y-1)\) and \(-1\), starting at norms 1 and 3. The displayed weights sum to one. By submultiplicativity,
\[
 \deg Q\le5n-3,\qquad \sum_k|q_k|\le6\cdot7^{5n}\le6e^D
\]
since the two linear factors have norms bounded by \(2+\alpha/n^2\) and \(2+\beta/n^2\), and \((\log 7)/2<1\).
All \(8+k\) lie in the range of (1), as \(5n+5\le0.55D\). Consequently
\[
 \left|\sum_k q_k M(8+k)-\int_0^1 Q(1-u)W(u)\,du\right|
 <6e^{-2D}<n^{-7}. \tag{3}
\]
Indeed \(2D-7\log D-\log 6>0\) and increases for \(D\ge160\).

For \(1/2\le s\le1\) put \(t=n\arcsin\sqrt u\). Then
\(\sqrt s\le t\le\sqrt s/\sqrt{1-u}<1.01\), so
\(K=(\sin t/\sqrt s)^2\ge(1-1.01^2/6)^2>0.68\).
After multiplying the integral in (3) by \(n^7\), the contribution from this subinterval is at least
\[
 2\cdot\tfrac12\cdot0.7\cdot0.499\cdot127\cdot0.68^5>6.44.
\]
Here the powers come from \(n^{-4}(s-\alpha)(\beta-s)\), \(du=ds/n^2\), and \(\sqrt u=\sqrt s/n\) in (2). The rest of \([\alpha,\beta]\) contributes nonnegatively. The two possible negative contributions in the same scaled units have magnitudes at most
\[
 100\alpha\beta\int_0^\alpha\sqrt s\,ds<0.00027,\qquad
 100\int_\beta^\infty s^2s^{-5}\sqrt s\,ds
 =\frac{200}{3\beta^{3/2}}<0.047 .
\]
The second bound uses \(K^5\le s^{-5}\) and extends a positive majorant beyond \(n^2\). Thus (3) gives \(\sum_k q_k M(8+k)>4/n^7\).

## Open interval and removal of weights

Only \(\alpha<s<\beta\) can give positive weight. There
\[
 2v=\frac{-2\log(1-u)}p>\frac{2\alpha}{pn^2}
 \ge\frac{0.2}{pD^2}>\frac1{12j}
\]
because \(0.2\cdot6a=6.30>2\pi\). At the other end \(u<128/n^2\le1/2\), so
\[
 2v\le\frac{4u}p<\frac{512}{pn^2}
 <\frac{512}{pD^2}\left(\frac{10\cdot17}{16}\right)^2
 <\frac{26000}j .
\]
Indeed \(D<10(n+1)\), and the final ratio to \(26000/j\) is below \(0.929\). Both polynomial endpoints give zero. No mass on either boundary of the requested interval can help the lower bound.

Let \(C_j\) count the multiplicities in that interval at spin \(+j\). The quadratic factor is at most \((\beta-\alpha)^2/(4n^4)<4096/n^4\), and the exponential weight and \(K^5\) are at most one. Dropping all negative terms gives
\[
 \frac4{n^7}<D e^{-2cD}\sum_{J=j}N e^{-p(8+d)v}Q(e^{-pv})
 \le D e^{-2cD}\frac{4096}{n^4}C_j .
\]
Thus \(C_j>4 e^{2cD}/(4096 D n^3)\). Since \(n\le D/10\), the coefficient of \(e^{2cD}/D^4\) is at least \(4000/4096>1/200\). Applying the same argument to \(Z(r,l)\) exchanges the shifted weights and counts spin \(-j\) alone. No equality between the two spin populations is required.
