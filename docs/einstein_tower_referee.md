# Independent first verdict on the two towers

**Pass for signed integer spins.** Both towers satisfy the stated uniform
Laplace estimate. Per signed spin the window contains exactly 140 and 211
distinct levels respectively, and the limiting multiplicity count is larger
for \(b=3\). This refutes uniqueness of that count under the stated
approximation and spectral conditions alone. It gives no conclusion about
exact modular invariance.

I use \(a=21/4,\ p=2\pi,\ D=\sqrt{2j/a}\ge160,\ d=1/D,\ h=1/(bD)\)
and abbreviate
\[
A=p\sqrt{2a},\quad B=p\sqrt{2a-4},\quad
E=A\sqrt j=paD=2c_0D,\quad t=d+r .
\]
Write \(C(z)=\cosh(Az)-\cosh(Bz)\), so \(k(x)=\sqrt{2/x}\,C(\sqrt x)\).

## Spectrum and traces

For \(v=(mh)^2,\ m\ge1\), the weight
\(W_m=2h\sqrt v\,k(j+v)k(v)\) is strictly positive since \(A>B>0\).
Thus \(N_m=\lceil W_m\rceil\) is a positive integer. An energy cutoff on
\(\Delta=a+j+2v\) bounds \(j\), then \(m\) for each such \(j\).
This uses discrete spins. Including every real spin in a single spectrum
would violate local finiteness.

For \(x>0\), \(C(x)\le e^{Ax}\), hence
\[
 N_m\le 1+\frac{4h}{\sqrt{j+v}}
             e^{A\sqrt{j+v}+A\sqrt v}.
\]
For every \(\beta>0\), applying \(A\sqrt u\le\beta u/2+A^2/(2\beta)\)
to both roots bounds \(N_m e^{-\beta\Delta}\) by a constant depending
only on \(\beta\) and the fixed parameters times
\(e^{-\beta j/2-\beta v}\). The sum over \(m\ge1\) of the Gaussian is at
most \(\sqrt\pi/(2h\sqrt\beta)=O_\beta(\sqrt j)\) by integral comparison.
Summing over both signs and all \(j\) proves thermal convergence.

## Laplace error

Let \(M_W\) denote the normalized sum with \(W_m\) in place of \(N_m\).
The ceiling contributes
\[
0\le M-M_W\le De^{-E}\sum_{m\ge1}e^{-pt(mh)^2}
\le \frac{bD^2}{2\sqrt{2t}}e^{-E}
\le \tfrac38 D^2e^{-E}.
\]

The even function to integrate on the full line is
\[
 F(z)=De^{-E}\sqrt2\,k(j+z^2) C(z)e^{-ptz^2}.
\]
Indeed \(\sqrt2 C(x)=xk(x^2)\) for \(x>0\). Substituting \(v=x^2\)
and using \(F(0)=0\) gives exactly
\[
 M_0=\int_{\mathbb R}F(x)\,dx,\qquad
 M_W=h\sum_{m\in\mathbb Z} F(mh).
\]
In particular no absolute value needs to be continued through the origin.

For \(z=x+iy,\ |y|\le1\), \(w=j+z^2\) has real part at least \(j-1>0\).
The principal square root is analytic there and
\[
 (\Re\sqrt w)^2=\frac{|w|+\Re w}{2}\le j+x^2,
 \qquad A\Re\sqrt w\le E+pd\,x^2.
\]
The first bound uses \(|w|\le j+x^2+y^2\), the second uses concavity
and \(A/(2\sqrt j)=pd\). Since \(|C(u)|\le2e^{A|\Re u|}\),
\[
 |F(x+iy)|\le \frac{8D}{\sqrt{j-1}}
       e^{pt y^2-prx^2+A|x|}
 \le 5e^{pt-prx^2+A|x|}.
\]
Completing the square on each half-line gives
\[
 \int_{\mathbb R}|F(x+iy)|\,dx
 \le \frac{10}{\sqrt{2r}}\exp\!\left[p\left(t+\frac{a}{2r}\right)\right]
 \le 100e^{0.55pD}.
\]
Here \(r\ge8,\ r\le0.55D\) and \(p(1/160+a/16)<3\).

The uniform Gaussian decay also bounds derivatives on the real line by
Cauchy's estimates, so Poisson summation applies. With Fourier kernel
\(e^{-2\pi i\xi x}\), moving to \(y=-\operatorname{sgn}\xi\) gives
\(|\widehat F(\xi)|\le100e^{0.55pD-2\pi|\xi|}\). The vertical ends vanish
by the same strip bound. Summing the nonzero frequencies yields
\[
 |M_W-M_0|\le
 \frac{200e^{-p(b-0.55)D}}{1-e^{-pbD}}
 \le400e^{-9D}.
\]
Since \(E>32D\) and \(D\ge160\), this and the ceiling bound give
\(\boxed{|M-M_0|\le3D^2e^{-3D}}\) throughout the requested range.

## Counts in the open window

Multiplying by \(j\) gives the exact condition
\[
 1/12<2jv=a m^2/b^2<26000 .
\]
The first index is 1 in each case. The upper endpoints follow from
\(21\cdot140^2<16\cdot26000<21\cdot141^2\) and
\(21\cdot211^2<36\cdot26000<21\cdot212^2\).
Thus the last indices are \(L_2=140,\ L_3=211\), independent of spin.

For each of these finitely many indices, \(v=m^2/(b^2D^2)\).
Taylor expansion gives \(k(v)\sim 2\sqrt2\,p^2\sqrt v\), since
\(A^2-B^2=4p^2\). Also \(k(j+v)\sim e^E/(\sqrt a D)\), since
\(A(\sqrt{j+v}-\sqrt j)=O(D^{-3})\) and \(B<A\).
The normalized ceiling correction is at most \(L_bD^4e^{-E}\to0\).
Consequently
\[
 \lim_{j\to\infty}D^4e^{-E}\sum_{m=1}^{L_b}N_m
 =4p^2\sqrt{2/a}\,\frac{L_b(L_b+1)(2L_b+1)}{6b^3}.
\]
The rational factors after \(4p^2\sqrt{2/a}\) are \(462245/4\)
and \(1051202/9\), respectively. Their difference in the order
\(b=3\) minus \(b=2\) is \(44603/36>0\). Combining the two signs
doubles both multiplicity counts.
