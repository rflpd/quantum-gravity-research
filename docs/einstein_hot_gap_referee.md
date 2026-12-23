# Independent first verdict

**The bound holds** for each fixed integer spin \(j>1\) under the stated assumptions. Every sufficiently high open interval of dimension length \(L>2/\sqrt3\) contains a primary of that spin. This proves the limsup claim. The argument need not establish eventual occupancy at equality.

The delicate point in using \(S\) twice is that one real dual inverse temperature can be large while the other is small. I cap each at one **on the positive primary sum** before the second transformation. The vacuum saddle can then be evaluated directly in two real variables.

## Projection and uniform error

Write \(P\) for the primary sum, \(D=Z-P\), and
\(T_j(z)=\sum_{J=j}N e^{-pzV}\). Use \(B=2b\), \(y=x+\theta\),
\(l=b-ix,\ r=b+iy\) and \(I_\theta=[-\theta/2-1/2,-\theta/2+1/2]\).
Then
\[
 e^{-pbj}T_j(B+i\theta)
 =\int_{I_\theta}e^{-ipjx}Z(l,r)\,dx .
\]
Indeed the primary phase is \(e^{ipxJ-ip\theta V}\), with real weight
\(e^{-pb(J+2V)}\). The direct vacuum has only frequencies \(0,\pm1\).
Shifting the integration interval introduces no extra phase when the kernel is kept in \(x\). Absolute convergence gives local normal convergence in the two right half-planes. The real \(S\) identity extends there by separate analytic continuation, with the product of the two inverse square roots positive on positive reals.

Fix \(0<\Lambda<\sqrt3\) and \(|\theta|\le\Lambda\). For
\(t=b/(b^2+x^2),\ u=b/(b^2+y^2)\), put \(s=\min(t,1),\ q=\min(u,1)\).
By positivity and \(U,V\ge0\),
\[
 |P(1/l,1/r)|\le P(t,u)\le P(s,q)\le Z(s,q)
 =(sq)^{-1/2} Z(1/s,1/q)
 \le C(sq)^{-1/2} e^{c_0(1/s+1/q)} .
\]
The last primary sum is bounded by \(P(1,1)\), and the real vacuum factors in parentheses are at most one. Here \(s,q\gtrsim b\) for small \(b\) on the bounded strip and
\[
 1/s+1/q\le 2+2b+(x^2+y^2)/b,\qquad
 x^2+y^2=2(x+\theta/2)^2+\theta^2/2\le (1+\Lambda^2)/2 .
\]
Including the first \(S\) prefactor, the projected dual primary error is thus
\(O(b^{-2}e^{(2-\delta)c_0/b})\), with \(\delta=(3-\Lambda^2)/2>0\).
Simply retransforming \(Z(t,u)\) without the cap could lose the saving.

The remaining integrand is \(e^{-ipjx}(lr)^{-1/2}D(1/l,1/r)\).
Extending it to the full real line costs \(O(b^{-1}e^{c_0/b})\) uniformly.
Outside the period at least one of \(|x|,|y|\) is at least \(1/2\), so
\(t+u\le 1/b+4b\). On bounded sets use \(|lr|^{-1/2}\le b^{-1}\)
and bound each subtraction factor by two. For large \(|x|\) the prefactor and both subtraction factors together give \(O(|x|^{-3})\), by
\(|1-e^{-p/z}|\le p/|z|\) for \(\Re z>0\). Keep the subtractions together for this absolute tail estimate.

## Test and saddle

Use \(\widehat f(\theta)=\int f(v)e^{-ip\theta v}\,dv\). Take
\[
 h(\theta)=\widehat\psi(\theta)=
 \cos(\pi\theta/\Lambda)\mathbf1_{|\theta|\le\Lambda/2},
 \qquad f(v)=(1-v^2/R^2)|\psi(v)|^2 .
\]
The endpoint values of \(h\) vanish, so its weak first derivative has no point masses. Plancherel gives \(f\in L^1\) and
\[
 \widehat f(0)=\|h\|_2^2-\|h'\|_2^2/(pR)^2
 =\frac{\Lambda}{2}\left(1-\frac{1}{4R^2\Lambda^2}\right)>0
 \quad\text{if }R>1/(2\Lambda).
\]
The autocorrelation of \(h\) and its distributional second derivative are supported in \([-\Lambda,\Lambda]\), hence so is the continuous \(\widehat f\). Fourier inversion applies, and \(f\) is even, bounded and nonpositive for \(|v|\ge R\).

Set \(W=2a/B^2=c_0/(pb^2)\). By inversion and evenness,
\[
 M=\sum_{J=j}N e^{-pBV} f(V-W)
 =\int_{-\Lambda}^{\Lambda}\widehat f(\theta)
 e^{ip\theta W}T_j(B+i\theta)\,d\theta .
\]
Absolute convergence justifies the exchange. Use the projected dual vacuum on the original period and change from \((x,\theta)\) to \((x,y)\) with unit Jacobian. The region is \(|x+y|\le1,\ |y-x|\le\Lambda\).
The combined exponent apart from the fixed spin factor \(e^{pbj-ipjx}\) is exactly
\[
 c_0/l+c_0/r+ip(y-x)W
 =2c_0/b-\frac{c_0x^2}{b^2(b-ix)}-\frac{c_0y^2}{b^2(b+iy)} .
\]
Thus the large linear phases cancel. If either absolute coordinate exceeds \(b\), the real exponent drops by at least \(c_0/(2b)\), enough on this bounded region with prefactor at most \(1/b\).

In the remaining square put \((x,y)=b^{3/2}(X,Y)\). After removing \(e^{2c_0/b}\) the exponential is bounded by
\(e^{-c_0(X^2+Y^2)/2}\) and tends to \(e^{-c_0(X^2+Y^2)}\).
The square eventually contains each fixed scaled point. Both subtraction factors tend to one, as do \(b(lr)^{-1/2}\) and the spin factor. These factors are uniformly bounded, and \(\widehat f(y-x)\to\widehat f(0)\).
Dominated convergence with Jacobian \(b^3\), including the negligible projection error, yields
\[
 M=b^2e^{2c_0/b}\left(\frac{\pi}{c_0}\widehat f(0)+o(1)\right)>0 .
\]

## Consecutive gaps

Every sufficiently large real \(W\) occurs by varying \(B\). Positivity forces a spin-\(j\) primary strictly inside \((W-R,W+R)\), since the test vanishes at the endpoints. Convergence and integer multiplicities give local finiteness at fixed spin. Centering at any sufficiently high consecutive midpoint excludes \(V\)-gaps of size at least \(2R\), hence dimension gaps of size at least \(4R\). For each \(L>2/\sqrt3\) take \(R=L/4\) and \(2/L<\Lambda<\sqrt3\). This gives
\[
 \limsup_{n\to\infty}(\Delta_{n+1}-\Delta_n)\le 2/\sqrt3 .
\]
At \(\Lambda=\sqrt3\) the uniform exponential saving disappears, and at \(R=1/(2\Lambda)\) the main coefficient vanishes. Neither endpoint is used.
