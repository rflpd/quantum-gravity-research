# Independent first verdict on the second cusp

**Yes.** Under the stated assumptions, as the positive integer \(j\to\infty\),
with \(p=2\pi,\ c_0=\pi a,\ D=\sqrt{2j/a},\ d=1/(2D)\) and \(r=8\),
\[
\begin{aligned}
&\sum_{J=j}N e^{-p(d+r)V}
-\int_0^\infty k(j+v)k(v)e^{-p(d+r)v}\,dv\\
&\qquad =(-1)^j\,\frac{e^{\pi a/32}(1+e^{-\pi/16})}{2\sqrt{8a}}\,
\frac{e^{c_0D}}{D}\,(1+o(1)).
\end{aligned}
\]
The correction is positive for even spin and negative for odd spin. I find no fatal issue.

## Proof

Write \(W\) for the nonvacuum sum. Absolute convergence at positive real temperatures gives normal convergence on the product of right half-planes by domination at the lower bounds of the real parts on each compact set. Use principal square roots throughout. The \(S\) identity extends holomorphically by uniqueness in each variable. Even if initially given only on the physical slice, the coordinates \((l+r)/2,(r-l)/(2i)\) make that slice real, so uniqueness holds first on a small polydisc and then throughout the connected domain. Opposite integer imaginary shifts preserve \(Z\) termwise by integrality of spin and the vacuum formula.

Set \(l=d-ix,\ b=r+ix\). For \(j>1\) the vacuum has zero Fourier coefficient, since its spins are \(0,\pm1\). Thus the discrete term equals
\[
 e^{pjd}\int_{-1/2}^{1/2}e^{-ipjx}Z(l,b)\,dx,\qquad pjd=c_0D/2.
\]
The continuous term has the same representation with integration over the real line and integrand factor \(Z(l,b)\) replaced by \(F(l)F(b)\), where
\[
 F(s)=s^{-1/2}e^{c_0/s}(1-e^{-p/s})
 =\int_0^\infty k(u)e^{-psu}\,du.
\]
The transform follows by putting \(u=h^2\) and integrating the two Gaussian cosh terms. Fourier inversion applies to the density of the difference \(u-v\) formed from the two exponentially weighted kernels extended by zero. They are continuous, bounded and integrable since \(k(u)=O(\sqrt u)\) at zero and grows at most exponentially in \(\sqrt u\) at infinity. The transform product is integrable, with tail \(O(|x|^{-3})\). In fact on \(|x|\ge1/3\) the product is bounded by \(C(1+|x|)^{-3}\) uniformly for \(0<d\le1\), directly from \(F\). Discarding this continuous tail costs \(O(e^{c_0D/2})\).

### Uniform control of the transformed sums

For \(B\) in any fixed compact subinterval of \((0,\infty)\) and \(A>0\),
\[
 |W(A+i\alpha,B+i\beta)|\le W(A,B)
 \le C(1+A^{-1/2})e^{c_0/A}.
\]
Indeed for \(A\ge1\) use monotonicity. For \(A<1\) use \(W(A,B)\le Z(A,B)=(AB)^{-1/2}Z(1/A,1/B)\), bounding the latter nonvacuum sum by monotonicity and the vacuum by \(C e^{c_0/A}\).

On \(|x|\le1/3\), the \(S\)-transformed vacuum is exactly \(F(l)F(b)\). The remaining term has
\[
 A=\Re(1/l),\quad A^{-1}=d+x^2/d\le d+2D/9,\qquad
 B=r/(r^2+x^2).
\]
On the remaining arcs, translate the negative arc by one, then put \(x=1/2+t\), \(|t|\le1/6\), \(z=d-it,\ w=r+it\). Periodicity joins the two pieces into one integral. Applying \(S\), shifting the transformed arguments by \((-2i,2i)\), and applying \(S\) again gives
\[
 Z(z-i/2,w+i/2)=\frac{1}{2\sqrt z\sqrt w}
 Z\left(\frac1{4z}+\frac i2,\frac1{4w}-\frac i2\right).
\]
Indeed the products of the original and shifted arguments are \(-2iz,2iw\), respectively. The square roots combine with the displayed sign by conjugacy at positive real \(z,w\) for the respective phase factors \(e^{\mp i\pi/4}\), then by continuity. Here
\[
 A^{-1}=4(d+t^2/d)\le4d+2D/9,\qquad B=r/[4(r^2+t^2)].
\]
In both cases \(B\) stays in a fixed positive compact interval and the modular prefactor is \(O(\sqrt D)\). Thus the total projected nonvacuum error is \(O(D e^{(1/2+2/9)c_0D})\), negligible on the claimed scale.

### The half-integer cusp

The imaginary shifts cancel in the vacuum exponential and change both descendant factors to plus signs. The remaining projected integral is
\[
 (-1)^j\int_{-1/6}^{1/6}
 \frac{H(w)}{2\sqrt z}
 e^{pjz+c_0/(4z)}(1+e^{-p/(4z)})\,dt,\qquad
 H(w)=w^{-1/2}e^{c_0/(4w)}(1+e^{-p/(4w)}).
\]
Put \(y=t/d\). The exponent is
\[
 \frac{c_0D}{2}\left(1-iy+\frac1{1-iy}\right)
\]
with real part \(c_0D-(c_0D/2)y^2/(1+y^2)\). For \(|y|\ge1\) this gives at most \(3c_0D/4\) and the other factors are \(O(\sqrt D)\). For \(|y|\le1\) set \(s=\sqrt D\,y\). After removing \(e^{c_0D}\), the exponential tends to \(e^{-c_0s^2/2}\) and is bounded by \(e^{-c_0s^2/4}\). The factors \((1-iy)^{-1/2}\), \(H(w)\) and \(1+e^{-p/(4z)}\) are bounded and tend pointwise to \(1,H(r),1\). Dominated convergence therefore gives the multiplier of \((-1)^j e^{c_0D}\) as
\[
 \frac{\sqrt d}{2\sqrt D}\left(H(r)\sqrt{2\pi/c_0}+o(1)\right)
 =\frac{H(r)+o(1)}{2\sqrt a\,D}.
\]
Substitution of \(r=8\) proves the formula. The two endpoints together contribute one full Gaussian.
