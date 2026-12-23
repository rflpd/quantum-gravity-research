# Independent first verdict on fixed-spin spacing

**Pass under the stated hypotheses.** I obtain both the proposed coefficient and the interval bound, including arbitrary choices of endpoint inclusion. The count is for one sign of spin. The spacing conclusion concerns the number of distinct dimensions, with no simplicity assumption. All estimates below are for fixed theory as the positive integer \(j\) tends to infinity.

## Physical trace and projection

Write \(d=D^{-1}\), \(p=2\pi\), \(c_0=\pi a\), \(a=(c-1)/12\). Use \(q=e^{-p x}\), \(\bar q=e^{-p y}\). Multiplication of the physical trace by \(\eta(ix)\eta(iy)\) gives
\[
 Z(x,y)=Q(x)Q(y)+P(x,y),\quad Q(x)=e^{c_0 x}(1-e^{-p x}),
 \qquad P(x,y)=\sum N e^{-p(xU+yV)}.
\]
Indeed each chiral shift after removing descendants is \((c-1)/24=a/2\), and the vacuum loses its level-one descendant in each chirality. At \(c>25\) the nonvacuum weights here are strictly positive and have ordinary nondegenerate Virasoro characters (the degenerate weights are nonpositive). The multiplicity \(N\) counts primary copies.

Both variables may independently range over the right half-plane. Normal convergence on compact sets follows by comparison with a common positive real temperature using \(U,V\ge0\) and trace finiteness. Physical S invariance and the eta transformation give
\[
 Z(x,y)=x^{-1/2}y^{-1/2}Z(1/x,1/y)
\]
with positive roots on the positive axis. Equality extends from \(y=\bar x\) by holomorphic uniqueness, for instance in coordinates \((x+y)/2,(x-y)/(2i)\) real on that slice.

Set \(B=8+k\), \(x=d+it,\ y=B-it\). Integer spin and absolute convergence give, for \(j>1\),
\[
 M_k:= D e^{-2c_0D}\sum_{J=j}N e^{-p(B+d)V}
 =D e^{-c_0D}\int_{-1/2}^{1/2}e^{ipjt}Z(x,y)\,dt.
\]
The direct vacuum has spins only \(0,\pm1\), and \(pjd=c_0D\). This is a Fourier coefficient on a unit period with no extra angular factor.

## Uniform error through \(0\le k\le D/2\)

In the S image the absolute nonvacuum sum is at most \(P(u,v)\), where
\[
 u=\frac d{d^2+1/4},\qquad v=\frac B{B^2+1/4}.
\]
These are simultaneous lower bounds on the real parts of \(1/x,1/y\). Positivity, monotonicity and a second S transformation imply
\[
 P(u,v)\le Z(u,v)=(uv)^{-1/2} Z(1/u,1/v)
 \le C(uv)^{-1/2}\exp[c_0(1/u+1/v)].
\]
Both reciprocal arguments exceed one for large \(D\), so the last primary sum is bounded by \(P(1,1)\). Crucially,
\[
 1/u+1/v=d+D/4+B+1/(4B)\le 3D/4+9.
\]
All square-root prefactors grow at most polynomially. Thus the normalized error is \(O(e^{-\gamma D})\), for example with \(\gamma=c_0/8\).

The S vacuum is \(F(x)F(y)\) with
\[
 F(z)=z^{-1/2}\big(e^{c_0/z}-e^{(c_0-p)/z}\big).
\]
On \(|t|\ge1/2\) each factor is \(O(|t|^{-3/2})\) by taking the difference of exponentials before estimating. Extending only this term to the full real line costs \(O(D e^{-c_0D})\).

Define for \(s>0\)
\[
 f(s)=\sqrt{2/s}\left[
 \cosh(2\sqrt{pc_0s})-\cosh(2\sqrt{p(c_0-p)s})\right].
\]
Here \(c_0>p\), so \(f\) is positive. Gaussian integration after \(s=r^2\) gives \(F(z)=\int_0^\infty e^{-pzs}f(s)\,ds\), with no point mass. Extend \(f\) by zero for \(s\le0\). Fourier inversion in \(t\) on the first factor evaluates its damped density at \(j+V\) after expanding the second as a Laplace integral. This interchange is absolute since \(F(d+it)\) is integrable and \(F(B)<\infty\). The frequency convention \(p=2\pi\) gives unit Jacobian.

Consequently, for the two measures on \(V\ge0\)
\[
 \mu=D e^{-2c_0D}\sum_{J=j}N e^{-p(8+d)V}\,\delta_V,\qquad
 d\nu=D e^{-2c_0D}e^{-p(8+d)V} f(j+V) f(V)\,dV,
\]
the second is exactly the normalized full-line S-vacuum projection, and
\[
 \left|\int e^{-pkV}\,d(\mu-\nu)\right|\le C e^{-\gamma D}
 \qquad(0\le k\le D/2).                                      \tag{1}
\]

## Localization including the hard edge

Push forward by \(\theta=2\arcsin\sqrt{1-e^{-pV}}\) and then split mass equally between \(\theta\) and \(-\theta\) on the circle. Write \(\mu_e,\nu_e\) for these even measures. At zero the two halves recombine. Write \(|t|_*\) for circle distance to zero.

First, \(\nu_e\) has density bounded by \(C|\theta|_*^2\) with respect to angular length. Indeed \(j=aD^2/2\), and concavity gives
\[
 2\sqrt{pc_0(j+V)}\le 2c_0D+pdV.
\]
Thus \(d\nu/dV\le C e^{-8pV}f(V)\). Near zero \(f(V)=O(\sqrt V)\), \(V\sim\theta^2/(4p)\), and \(dV/d\theta=\tan(\theta/2)/p\). Near \(\pi\) this derivative is at most \(e^{pV/2}/p\), absorbed by the exponential decay even with \(f(V)=O(e^{C\sqrt V})\) there.

Second, with \(z=e^{-pV}\) one has \(\cos(n\theta)=T_n(2z-1)\). The coefficient absolute sum is at most \(7^n\) by the Chebyshev recurrence (initial sums 1 and 3, next bounded by six times the current plus the preceding). Choose a fixed \(\lambda>0\) with \(\lambda<1/2\) and \(\lambda\log 7<\gamma/2\). By (1) and evenness every Fourier coefficient of \(\mu_e-\nu_e\) through \(|n|\le\lambda D\) is \(O(e^{-\gamma D/2})\).

Take \(m=\lfloor\lambda D/3\rfloor\), \(r=1/m\asymp d\), and use the nonnegative kernel
\[
 K(t)=A_m\left(\frac{\sin(mt/2)}{\sin(t/2)}\right)^6,\qquad
 \int_{-\pi}^{\pi}K(t)\,dt=1 .
\]
It has degree \(3(m-1)\). The quotient in absolute value is at most \(C\min(m,1/|t|_*)\) and at least \(c' m\) on \(|t|_*\le r\), by the elementary sine bounds. Hence \(A_m\asymp m^{-5}\),
\[
 K(t)\le C r^{-1}(1+|t|_*/r)^{-6},\qquad
 K(t)\ge c''/r\quad (|t|_*\le r).
\]
Expanding the polynomial and using its unit integral yields
\(\|K*(\mu_e-\nu_e)\|_\infty\le C m e^{-\gamma D/2}\).
The density bound and kernel second moment \(O(r^2)\) give
\(K*\nu_e(t)\le C(|t|_*+r)^2\). The kernel lower bound now proves for either \(\sigma=\mu_e,\nu_e\)
\[
 \sigma\{s:|s-t|_*\le r\}\le C r(|t|_*+r)^2.                 \tag{2}
\]

For any interval \(I\subset[0,b]\), \(b\le b_0<\pi\), take \(E=\{t:|t|_*\in I\}\), preserving all endpoint conventions. The indicator and its convolution differ at \(s\) by at most
\[
 C\sum_{q\in\partial E}(1+|s-q|_*/r)^{-5}.
\]
This follows by integrating the kernel tail up to the nearest possible change of membership, using the trivial bound one on the boundary itself. For each boundary point the shell of distances \([\ell r,(\ell+1)r]\) is covered by at most two radius-\(r\) balls with centers within \((\ell+1)r\) of that point. By (2) its mass is at most \(C r(b+(\ell+2)r)^2\). Summing against \((1+\ell)^{-5}\) costs \(O(r(b+r)^2)\) for each measure. The smoothed integrals differ by at most \(2\pi C m e^{-\gamma D/2}\) by evenness of \(K\) and Fubini. With at most four boundary points this proves
\[
 \boxed{\left|\mu\{\theta\in I\}-\nu\{\theta\in I\}\right|
       \le C D^{-1}(b+D^{-1})^2.}
\]
In particular an atom at zero has normalized mass \(O(D^{-3})\), and any single angle up to \(b\) has mass \(O(d(b+d)^2)\). No assumption excluding threshold primaries has entered.

## Removing the weight and counting dimensions

Put \(b=\theta(W/2)\sim\sqrt{2pW}\). The hypothesis \(jW\to\infty\) gives \(b/d\to\infty\), so the interval error for \((0,b)\) is \(o(W^{3/2})\). Expanding the two coshes at zero gives
\[
 f(V)=2\sqrt2\,p^2\sqrt V\,(1+O(V)).
\]
At the opposite argument, uniformly for \(0\le V\le W/2\),
\[
 f(j+V)=\frac{e^{2c_0D}}{\sqrt{2j}}(1+o(1)).
\]
Indeed the leading exponent increases by at most \(pdW/2\) and the second cosh is exponentially smaller for fixed \(a\). The weight \(e^{-p(8+d)V}\) is uniformly \(1+O(W)\) here. Hence
\[
 \mu(0<V<W/2)\sim\nu(0<V<W/2)
 \sim \frac{D}{\sqrt{2j}}\,
       2\sqrt2\,p^2\frac{2}{3}(W/2)^{3/2}
 =\frac{D}{\sqrt{2j}}\,\frac{2p^2}{3}W^{3/2}.
\]
Positivity allows removal of the weight with relative error \(O(W)\). For \(\delta=2V\) this proves
\[
 \boxed{N_j(0<\delta<W)\sim
 \frac{2p^2}{3\sqrt2}\,
 \frac{e^{2c_0D}}{\sqrt j}\, W^{3/2}.}
\]

Finally the normalized mass in the open window is of order \(b^3\), whereas each distinct \(V\) there carries at most \(Cdb^2\), including its entire multiplicity. Their ratio is bounded below by a constant times \(b/d\asymp\sqrt{jW}\). Since \(\Delta=j+a+2V\) at this spin, this is also a lower bound on the number of distinct dimensions. At \(W\) of order \(1/j\) the interval error can match the main term, so this argument gives no corresponding relative asymptotic at that scale.
