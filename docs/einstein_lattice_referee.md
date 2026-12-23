# Independent first verdict

**Impossible for every fixed integer spin \(j>1\).** The normalized thermal mass of any one value of \(V\), including its full multiplicity at that spin, is \(O_j(B^{3/2})\). A window carrying a positive limiting fraction of the mass contains only \(O_h(B^{-1/2})\) candidate squares. The argument works for every fixed real shift \(\eta\).

## Projection and the dual primary sum

Write \(Z=W+P\) for the stated vacuum and primary terms, and put \(b=B/2\). Use
\[
 l=b-ix,\qquad r=b+i(x+\theta),\qquad
 I_\theta=[-1/2-\theta/2,1/2-\theta/2].
\]
Then \(lU+rV=lJ+(B+i\theta)V\). The vacuum has only spin modes \(0,\pm1\), so
\[
 T_j(B+i\theta)=e^{pbj}\int_{I_\theta}e^{-ipjx} Z(l,r)\,dx .
\]
Absolute convergence on smaller real parts gives local normal convergence and permits projection. If S is given on positive real arguments, analytic continuation in each variable gives
\(Z(l,r)=l^{-1/2}r^{-1/2}Z(1/l,1/r)\) with branches positive on the positive axis.

Set \(y=x+\theta\), \(u=b/(b^2+x^2)\), \(v=b/(b^2+y^2)\). A potential problem is growth of the dual primary sum when just one dual real part is small. Cap the two arguments separately at one, writing \(s=\min(u,1)\), \(t=\min(v,1)\). Positivity and \(U,V\ge0\) give
\[
 |P(1/l,1/r)|\le P(u,v)\le P(s,t)\le Z(s,t)
 =(st)^{-1/2}Z(1/s,1/t)
 \le C(st)^{-1/2}e^{c_0(1/s+1/t)} .
\]
Indeed \(P(1/s,1/t)\le P(1,1)\), and the real vacuum is positive and bounded by its leading exponential. This second use of S is on real arguments. For \(|\theta|\le1\) the centered interval gives
\[
 x^2+y^2=2(x+\theta/2)^2+\theta^2/2\le1,\qquad
 1/s+1/t\le 2+2b+1/b .
\]
Thus \((st)^{-1/2}=O(b^{-1})\). Including the first S prefactor, bounded by \(b^{-1}\), the dual primary contribution is uniformly \(O_j(b^{-2}e^{c_0/b})\) after projection. This leaves an exponential gap to the real vacuum saddle.

## Real normalization

For \(\theta=0\) the transformed vacuum integrand before the spin phase is
\[
 \frac{e^{2c_0 b/(b^2+x^2)}}{\sqrt{b^2+x^2}}\,
 |1-e^{-p/(b-ix)}|^2 .
\]
For \(|x|>b\) its integral is \(O(b^{-1}e^{c_0/b})\). On \(|x|\le b\) set \(x=b^{3/2}z\). After extracting \(b^{1/2}e^{2c_0/b}\), the exponential becomes
\(\exp[-2c_0 z^2/(1+bz^2)]\le e^{-c_0 z^2}\).
The remaining factors are bounded and tend pointwise to one, including the spin phase for fixed \(j\). Dominated convergence and the dual primary bound give
\[
 T_j(B)\sim \sqrt{\frac{\pi}{2c_0}}\, b^{1/2}e^{2c_0/b}
 =\sqrt{\frac{\pi}{4c_0}}\,B^{1/2}e^{4c_0/B}.
 \tag{1}
\]

## Frequency integral and individual atoms

The absolute transformed vacuum is at most \(4b^{-1}e^{c_0(u+v)}\). Under \((x,\theta)\mapsto(x,y)\) the Jacobian is one and the domain lies in \([-1,1]^2\). Hence the integrated absolute value of its projection is bounded by
\[
 \frac{4e^{pbj}}{b}
 \left(\int_{-1}^1 e^{c_0 b/(b^2+x^2)}\,dx\right)^2
 =O_j(b^2 e^{2c_0/b}).
\]
Indeed on \(|x|\le b\) the exponent is at most \(c_0/b-c_0x^2/(2b^3)\), and elsewhere at most \(c_0/(2b)\). Adding the exponentially smaller dual primary bound and dividing by (1) yields
\[
 \int_{-1}^1 \frac{|T_j(B+i\theta)|}{T_j(B)}\,d\theta
 =O_j(B^{3/2}). \tag{2}
\]

Let \(\mu_B\) assign to each value \(V\) its aggregate weight at spin \(j\) divided by \(T_j(B)\), with each term weighted by \(N e^{-pBV}\). For any real \(w\), absolute summability and \(p=2\pi\) give
\[
 \mu_B(\{w\})\le
 \int \left(\frac{\sin\pi(V-w)}{\pi(V-w)}\right)^2 d\mu_B(V)
 =\int_{-1}^1(1-|\theta|)e^{ip\theta w}
 \frac{T_j(B+i\theta)}{T_j(B)}\,d\theta
 =O_j(B^{3/2})
\]
uniformly in \(w\). The squared sinc is one at zero and nonnegative everywhere. No spacing assumption enters this bound.

## Concentration and contradiction

Put \(A=4c_0\). For each fixed real \(q\), (1) gives
\[
 \mathbb E_{\mu_B}\exp\!\left[q B^{3/2}(pV-A/B^2)\right]
 =e^{-qA/\sqrt B}\frac{T_j(B-qB^{3/2})}{T_j(B)}
 \longrightarrow e^{Aq^2}.
\]
The shifted argument stays positive for small \(B\). The exponent difference after centering is \(Aq^2/(1-q\sqrt B)\), and the power prefactor tends to one. By convergence of moment generating functions the scaled variable tends in law to a centered normal of variance \(2A\). This avoids differentiating a relative asymptotic.

Thus \(B^2V\to A/p=2a\) in probability. For every fixed \(L>0\), the window
\[
 |pV-A/B^2|\le L B^{-3/2}
\]
has strictly positive limiting probability. Its lower edge tends to infinity, excluding every fixed finite set of exceptions. Across the window the range of \(\sqrt V\) has length \(O_L(B^{-1/2})\), by dividing the width in \(V\) by the sum of the endpoint square roots, of order \(B^{-1}\). Since \(\sqrt V=h|m+\eta|\) on the proposed set, the two signs allow only \(O_{h,L}(1+B^{-1/2})\) distinct values. Their total probability is \(O_{j,h,L}(B)\), a contradiction.

In fact the entire proposed set has vanishing thermal fraction, by taking \(B\downarrow0\) first and then \(L\to\infty\) to remove the Gaussian tails. This allows infinitely many individual coincidences. The proof concerns a fixed integer spin and fixed spacing. It gives no uniform claim for growing spin, no exclusion of arbitrarily many lattices with varying spacings, and no existence result for a spectrum satisfying the premises. Noninteger spins are empty by hypothesis.
