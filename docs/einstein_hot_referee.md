# Independent first verdict on the fixed-spin hot limit

**Exclusion passes for both \(b=2\) and \(b=3\).** Under the trace assumptions in the Farey brief, the proposed row exceeds what modularity allows by
\[
 \left(\frac{\sqrt{\pi}}{2\sqrt{c_0}}+o(1)\right)
 \sqrt B\,\exp\!\left(\frac{4c_0}{163^2 B}\right)
 \qquad (B\downarrow0)
\]
in its \(e^{-pBV}\)-weighted sum. This holds for every choice of the indicated integer roundings. The constants in bounds for a hypothetical completion may depend on that trace.

I use \(p=2\pi,\ e(x)=\exp(ipx),\ c_m=c_0-pm,\ c_0=pa/2\), the last normalization also following from \(pj=c_0D^2\) in the brief. Here \(a=21/4,\ j=68891,\ D^2=551128/21\), so \(162<D<163\). Set \(Q=163\). Write \(I_q\) for the brief's full-line image with all residues and signs, and
\[
 L(B)=\sum_{q<Q} I_q(j,B)=\int_0^\infty e^{-pBv}G_j(v)\,dv .
\]
All limits below keep \(j\) fixed.

## What the modular projection forces

Let \(R(B)=\sum_{U-V=j}N e^{-pBV}\). I assume the brief's reduced modular law, the indicated vacuum and a convergent positive remainder \(P\) supported on \(U,V\ge0\). At \(d=r=B/2\) the projection is physical,
\[
 R(B)=e^{pjd}\int_{\rm period}e(-jx)Z(d-ix,d+ix)\,dx ,
\]
since the original vacuum has spins only \(0,\pm1\). The compact-\(B\) estimate in the brief does not give the needed limit. Use a *fixed* Farey partition of order \(Q\), cut at mediants. On the arc of \(u/q\), set \(s=x-u/q,\ z=d-is\). The two transformed real parts coincide at \(X=d/(q^2|z|^2)\), with prefactor \(1/(q|z|)\). For the neighbor of denominator \(q'\) on the corresponding side,
\[
 |s|\le T=\frac1{q(q+q')},\qquad
 X^{-1}\le Q^2d+\frac1{(Q+1)^2d}.
\]
Putting \(w=\min(1,X)\), the transformed nonvacuum has absolute value at most
\[
 P(w,w)\le Z(w,w)=w^{-1}Z(1/w,1/w)
 \le C w^{-1}e^{2c_0/w}.
\]
Here positivity, the support condition and \(P(1,1)<\infty\) suffice. Since \(w^{-1}\le1+X^{-1}\), the integrated cost including projection is
\(O(B^{-2}\exp[4c_0/((Q+1)^2B)])\).

For each transformed vacuum term the amplitude after extracting the constant phases is
\[
 \frac{1}{q|z|}\exp\!\left(\frac{c_m}{q^2z}+
                         \frac{c_n}{q^2\bar z}\right).
\]
On each omitted tail \(|s|\ge T\ge1/(2Q^2)\) it is \(O_Q(1/|s|)\) and its derivative is \(O_Q(|s|^{-2}+|s|^{-3})\), uniformly as \(d\downarrow0\). Integration by parts against \(e(-js)\) gives \(O_{Q,j}(1)\) for the extension. For each positive \(B\) the oscillatory full-line inversion in the brief applies with these \(d,r\). The phase including projection is \(e((-ju+(n-m)\bar u)/q)\), where \(\bar u\) denotes the modular inverse. Thus
\[
 R(B)=L(B)+I_Q(j,B)+
 O\!\left(B^{-2}\exp\!\left[\frac{4c_0}{(Q+1)^2B}\right]\right).
 \tag{1}
\]

## Sign and size of the missing image

Put \(S(t)=\sqrt{j+t^2}\) and \(\lambda_{m,q}=2\sqrt{p c_m}/q\). Under \(v=t^2,\ t>0\), the integral for each pair before the residue coefficient becomes
\[
 \int_0^\infty e^{-pBt^2} H_{mn,q}(t)\,dt,\qquad
 H_{mn,q}(t)=\frac{4}{S(t)}
 \cosh(\lambda_{m,q} S(t))\cosh(\lambda_{n,q}t).
\]
Since \(t\le S(t)\le t+\sqrt j\), the integral at \(q=Q\) is
\(O(B^{-1/2}\exp[(\lambda_{m,Q}+\lambda_{n,Q})^2/(4pB)])\).
Only \(m=n=0\) reaches the rate \(4c_0/Q^2\), as \(0<c_1<c_0\).

Write \(\lambda=\lambda_{0,Q}\), \(t_*=\lambda/(pB)\).
Then \(A(t)=e^{-2\lambda t}H_{00,Q}(t)\) is bounded and
\(A(t)\sim 1/t\) since \(S(t)-t=O(1/t)\). Completing the square gives
\[
 \int_0^\infty e^{-pBt^2}H_{00,Q}(t)\,dt
 \sim e^{4c_0/(Q^2B)}\frac1{t_*}\sqrt{\frac{\pi}{pB}}
 =\frac{Q\sqrt{\pi B}}{2\sqrt{c_0}}e^{4c_0/(Q^2B)} .
\]
Indeed \(t_* A(t)\to1\) uniformly on \(|t-t_*|\le B^{-2/3}\), and outside, the Gaussian tail with bounded \(A\) is \(o(\sqrt B)\) after removing the peak exponential. Since \(Q\) is prime and \(j\equiv105\bmod Q\), the sum over nonzero residues of \(e(-ju/Q)\) is \(-1\). The sign of the \(00\) vacuum term is positive, so its net coefficient is \(-1/Q\). Equation (1) now forces
\[
 R(B)-L(B)\sim -\frac{\sqrt{\pi B}}{2\sqrt{c_0}}e^{4c_0/(Q^2B)} .
 \tag{2}
\]

## The midpoint row and its nonzero frequencies

Define \(F_B(t)=e^{-pBt^2}2tG_j(t^2)\) first for \(t>0\). Extend it evenly using the finite sum of \(e^{-pBt^2}H_{mn,q}(t)\) with the same signed residue coefficients for \(q<Q\). This removes the endpoint issue at zero. It is Schwartz for each \(B>0\), by Gaussian decay with at most exponential growth of the other factors and their derivatives. With \(\widehat F_B(\xi)=\int_{\mathbb R}F_B(t)e^{ip\xi t}\,dt\), the unrounded row has sum
\[
 h\sum_{\ell\ge0}F_B((\ell+1/2)h)
 =\frac12\sum_{k\in\mathbb Z}(-1)^k\widehat F_B(k/h),
 \qquad \tfrac12\widehat F_B(0)=L(B).
\]
I bound the nonzero frequencies absolutely and uniformly in small \(B\).

Take \(k\ge1,\ \xi=k/h\). With \(z=x+iy\), use the principal root \(S(z)=\sqrt{j+z^2}\), cut on the imaginary rays starting at \(\pm i\sqrt j\). Shift first to \(y=1<\sqrt j\). Keep \(|x|\le1\) there and move each exterior ray to \(Y=\xi/(2B)>1\), retaining both vertical segments at \(x=\pm1,\ 1\le y\le Y\). All swept regions avoid the cuts. The estimates
\[
 (\Re S(z))^2=\tfrac12(|j+z^2|+j+x^2-y^2)\le j+x^2,
 \qquad |S(z)|^2=|z-i\sqrt j|\,|z+i\sqrt j|\ge x^2
\]
give, on \(|x|\ge1\),
\[
 |F_B(z)e^{ip\xi z}|
 \le C\exp\!\left[-pBx^2+4\sqrt{pc_0}|x|+pBy^2-p\xi y\right].
 \tag{3}
\]
Here \(|\cosh w|\le e^{|\Re w|}\) and \(\sqrt{j+x^2}\le\sqrt j+|x|\). In particular the closing sides at infinity vanish for each fixed \(B,k\).

* The central segment costs \(O(e^{-p\xi})\) by compactness away from the cuts.
* The vertical segments together cost \(O(\xi^{-1} e^{-p\xi/2})\), since \(By^2-\xi y\le-\xi y/2\) throughout their length.
* On the lifted rays, integrating (3) by completing the square bounds the total by
\[
 C B^{-1/2}\exp\!\left[\frac{4c_0-p k^2/(4h^2)}{B}\right].
\]

The first two bounds sum geometrically. For the last, \(\delta=p/(4h^2)-4c_0=p(b^2D^2/4-2a)>0\) for either spacing. Factoring out \(B^{-1/2}e^{-\delta/B}\) leaves a sum bounded for \(B\le1\) by a constant times \(\sum_{k\ge1}\exp[-p(k^2-1)/(4h^2)]\). Evenness handles negative frequencies. Thus the total quadrature error is \(O(1)\), without a deformation across a branch point.

Finally each rounding costs at most one before weighting. The total change is at most
\[
 \sum_{\ell\ge0}\exp[-pBh^2(\ell+1/2)^2]=O_h(B^{-1/2})
\]
by integral comparison. Hence the specified row gives \(L(B)+O_h(B^{-1/2})\), contradicting (2). Other rows can affect the bound on the transformed nonvacuum through the fixed trace constant, but its strictly smaller exponential rate precludes repair.
