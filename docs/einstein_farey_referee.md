# Independent first verdict

**Pass.** Count images by reduced denominator \(q\le K\), including every residue at that denominator. The proposed uniform bound holds. In fact the proof below gives a polynomial factor \(O(1+K^5)\). The full-line integral needs oscillatory inversion. Absolute integration of the individual vacuum terms would fail.

Write \(e(t)=\exp(2\pi i t)\), \(c_m=c_0-pm\) for \(m=0,1\), and let \(\bar h\) be the inverse of \(h\bmod q\) (use \(h=\bar h=0\) for \(q=1\)). Define
\[
 g_{m,q}(s)=\sqrt{2/s}\,\cosh(2\sqrt{p c_m s}/q),\qquad s>0.
\]
My denominator-\(q\) image is
\[
 I_q(j,B)=\frac1q\sum_{h\bmod q}^{*}
 \sum_{m,n=0}^1(-1)^{m+n}
 e\!\left(\frac{-jh+(n-m)\bar h}{q}\right)
 \int_0^\infty e^{-p B v} g_{m,q}(j+v)g_{n,q}(v)\,dv .
\]
Then for large positive integer \(j\), uniformly on the stated range,
\[
 \sum_{U-V=j}N e^{-pBV}=\sum_{q=1}^K I_q(j,B)
 +O\!\left((1+K^5)\exp\!\left[c_0\left(\frac{2D}{K+1}+BK^2\right)\right]\right).
\]
Constants may depend on the fixed partition function, \(a\), and the compact \(B\)-interval.

## Projection and modular phases

The series is normally convergent on the product of right half-planes by majorization at the two minimum real parts on each compact set. Physical data suffice. In the coordinates \(l=y-ix,\ r=y+ix\), the physical slice has real \(x,y\) with \(y>0\). On a small complex polydisc about any physical point, apply the one-variable identity theorem successively in \(x,y\), then continue over the connected domain. Thus the modular identities extend whenever the indicated holomorphic factors and maps are defined. Equivalently compose \(S,T\) first on the physical slice, where the inverse weight for a matrix with bottom row \((q,-h)\) is \(1/|q\tau-h|\), \(\tau=il\). This follows by multiplication of the absolute-value factors for the generators.

Set \(d=1/((K+1)D)\), \(r=B-d\), so \(r\) stays bounded away from zero. For \(j>1\) the original vacuum has no such Fourier mode. The desired sum equals
\[
 e^{pjd}\int_{\text{one period}} e(-jx)Z(d-ix,r+ix)\,dx,
 \qquad pjd=c_0D/(K+1).
\]
At \(x=h/q+t\) put \(z=d-it,\ w=r+it\). Choose a determinant-one matrix with top row \((A,C)\) and bottom row \((q,-h)\), so \(A\equiv-\bar h\bmod q\). Its action is
\[
 \gamma\tau=A/q-1/[q(q\tau-h)].
\]
Using \(\tau=h/q+iz\) and the second coordinate \(h/q-iw\), the transformed temperatures and prefactor are
\[
 l'=1/(q^2z)-iA/q,\quad r'=1/(q^2w)+iA/q,\quad
 \frac{1}{q\sqrt z\sqrt w}.
\]
The separate principal roots give the physical positive factor and extend holomorphically. In \(e^{c_m l'+c_n r'}\) the constant phase is \(e((m-n)A/q)\). Including the Fourier factor gives precisely the phase in \(I_q\).

## Arcs and nonvacuum bound

Use consecutive reduced fractions of order \(K\) extended periodically, cutting at their mediants. For a neighbor of denominator \(q'\) the distance from the center to that cut is
\[
 T=\frac{1}{q(q+q')},\qquad K+1\le q+q'\le 2K .
\]
Indeed consecutive fractions have determinant of absolute value one and denominator sum above \(K\). These properties follow inductively from order one, since between determinant-one neighbors every interior reduced vector is a positive integer combination of the two, and the mediant is the unique first insertion. The two widths can differ. Include the full arc about zero by choosing the period accordingly.

On each arc let \(X=\Re l'\), \(Y=\Re r'\). Then
\[
 X^{-1}=q^2(d+t^2/d)\le K^2d+D/(K+1),\qquad
 Y^{-1}=q^2(r+t^2/r)\le BK^2+O(1).
\]
Here \(K^2d\le1\). Write \(P\) for the nonvacuum sum and put \(u=\min(X,1),\ v=\min(Y,1)\). Positivity and \(U,V\ge0\) imply
\[
 |P(l',r')|\le P(u,v)\le Z(u,v)
 =(uv)^{-1/2}Z(1/u,1/v)
 \le C(uv)^{-1/2}e^{c_0(1/u+1/v)}.
\]
The last inequality uses \(P(1,1)<\infty\) and the real vacuum bound. Capping both arguments before the second modular estimate avoids uncontrolled growth when \(X\) is large. The exponent after projection is at most \(c_0(2D/(K+1)+BK^2)+O(1)\).

For clarity, the integrated prefactor also admits a bound independent of \(D\) up to powers of \(K\). We have \(v^{-1/2}\ll 1+q\) and
\[
 \frac{u^{-1/2}}{q|zw|^{1/2}}
 \ll \frac1{q|z|^{1/2}}+\frac{|z|^{1/2}}{\sqrt d}.
\]
The second term here can grow with \(D\). To remove that growth, retain the slack in the first exponent bound. Put \(H=D/(K+1)\) and \(s=q(K+1)|t|\le1\). Then
\(X^{-1}=q^2d+Hs^2\).
On the arc,
\[
 \int \frac{|z|^{1/2}}{\sqrt d}\,
 e^{-c_0H(1-s^2)}\,dt
 \ll \frac{1+\sqrt{D/q}}{q(K+1)(1+H)}
 \ll 1 ,
\]
using \(1-s^2\ge1-s\) and \(D=(K+1)H\). The first term integrates to \(O(1)\) by \(|z|\ge |t|\). Thus the nonvacuum cost over at most \(K^2\) arcs is \(O((1+K)^3)\) times the claimed exponential.

## Full-line replacement

After removing constant phases and signs, the vacuum amplitude is
\[
 F(t)=\frac{\exp(c_m/(q^2 z)+c_n/(q^2 w))}{q\sqrt z\sqrt w}.
\]
On either omitted tail \(|t|\ge T\) for its own endpoint,
\[
 \Re(1/(q^2z))\le d(q+q')^2\le4,\qquad
 \Re(1/(q^2w))\le 1/r.
\]
Consequently for \(T\le |t|\le1\), \(|F|\ll q^{-1}|t|^{-1/2}\) and
\(|F'|\ll q^{-1}|t|^{-5/2}\) by differentiating the roots and the two reciprocal arguments. For \(|t|\ge1\) these bounds become \(O(1/(q|t|))\) and \(O(1/(q|t|^2))\), respectively. In fact \(|F|\sim1/(q|t|)\) at infinity. Integration by parts against \(e(-jt)\) gives separate improper convergence at each end and a bound per tail
\[
 \ll \frac{1+T^{-3/2}}{jq}\ll K^3/j
\]
since \(T\ge1/(2K^2)\). Summing costs \(O(K^5 e^{pjd}/j)\) after projection. No cancellation over fractions is needed.

## Laplace formula and inversion

For \(\Re z>0\), substitution \(s=b^2\) and the Gaussian integral give
\[
 \int_0^\infty e^{-pzs}g_{m,q}(s)\,ds
 =\sqrt{2\pi/p}\,z^{-1/2}e^{c_m/(q^2z)}
 =z^{-1/2}e^{c_m/(q^2z)}.
\]
Thus \(qF(t)\) is the Fourier transform with positive sign of the difference density of two finite measures with densities
\(e^{-pds}g_{m,q}(s)\) and \(e^{-prs}g_{n,q}(s)\) on \(s>0\). This follows by absolute Fubini in the two positive variables. The difference density belongs to \(L^1(\mathbb R)\) and at \(x>0\) equals
\[
 f(x)=e^{-pdx}\int_0^\infty e^{-pBv}g_{m,q}(x+v)g_{n,q}(v)\,dv .
\]
It is smooth near \(j>0\) by exponential decay at infinity and the integrable \(v^{-1/2}\) endpoint. Fourier inversion there gives
\(\int_{\mathbb R}e(-jt)F(t)\,dt=f(j)/q\).
Indeed one may first insert \(e^{-\epsilon |t|}\), obtaining convolution with the approximate identity \(2\epsilon/(\epsilon^2+p^2 x^2)\). As \(\epsilon\downarrow0\) the result agrees with ordinary improper inversion by the separate tail convergence above (integrate the damping factor against the bounded convergent partial integrals). The projection factor cancels \(e^{-pdj}\). This proves the stated image formula and bound.

## Scope

Taking \(K=\lfloor D^{1/3}\rfloor\) is valid and gives exponent at most \(c_0(2+B)D^{2/3}\) before the polynomial factor. The bound controls the total remainder. It need not resolve the last included images individually, imply a relative approximation for all \(K\), or justify sending \(K\) to infinity at fixed \(j\). The argument uses no continuation to the boundary of either half-plane. A direct absolute tail estimate or an unqualified Fourier interchange on the full line would leave a gap.
