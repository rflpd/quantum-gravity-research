# First verdict — proved

The normalized difference in the brief is eventually positive and its logarithm divided by R tends to \(3a/4\). This review uses the brief alone for mathematical inputs, with the two requested skills and quota instructions. No solver, project evidence, external work or delegation.

## Controlling all spins

Write \(N=\max(23,q^4-m^2)\), \(u=s^2\), \(w=N+u\), so \(w\ge q^4\) including both interval endpoints. Use \(\theta=ph/q,\ d=\min(h,q-h),\ D=q/d,\ E=e^{iph'/q}\). For fixed R sufficiently large the original series is absolutely integrable and summable. Indeed \(q\le(j+s^2)^{1/4}\), the q,h count is polynomial, and the growth is at most a constant times \(e^{a(\sqrt j+2s)/2}\) before the damping. This justifies grouping j first, with a separate uniform estimate below for passage to large R.

For \(c=a,b\), put
\[
 H_c(v)=v^{-1/2}\cosh(c\sqrt v/q),\quad
 T_c(u)=\sum_{n\ge0} e^{-i\theta n-\lambda n}H_c(w+n),
 \qquad M_c=w^{-1/2}e^{c\sqrt w/q}.
\]
For \(k=0,1\) we have
\[
 \partial_u^k T_c=C_h H_c^{(k)}(w)
 +O\left(M_c q^{-3k}(\lambda+q^{-3})D^2\right),\qquad
 C_h=(1-e^{-i\theta})^{-1}.
 \tag{1}
\]
Differentiation at fixed parameters follows by exponential n decay locally uniformly in u. To prove the uniform bound let \(f(z)=e^{-\lambda z}H_c^{(k)}(w+z)\), with principal square root. Direct differentiation for \(0\le l\le2\) gives
\[
 |H_c^{(l)}(w+it)|\ll M_c q^{-3l}e^{a|t|/(2q^3)} .
\]
Indeed each differentiation introduces factors bounded by constants times \(1/w+1/(q\sqrt w)\), and the square root changes by at most \(|t|/(2\sqrt w)\).

Integrate
\[
 \frac{e^{-i\theta z}}{e^{-ipz}-1}\,[f(z)-f(0)e^{-\epsilon z}]
\]
up the imaginary axis closing clockwise at positive half-integer real part, for \(\epsilon>0\). The origin is removable. Residues give the twisted sum of the bracket over nonnegative integers. Horizontal edges vanish first by subexponential square-root growth against decay at least \(e^{-p|t|/D}\) up to a constant for large heights. On the right edge at L the kernel is bounded by \(e^{-p|t|/D}\), and the two terms have decay \(e^{-\lambda L}\) and \(e^{-\epsilon L}\) up to growth \(O_{w,q}(e^{a(\sqrt L+\sqrt{|t|})/q})\), so that edge also vanishes.

On the axis the kernel is bounded by \(1/(e^{p|t|/D}-1)\), and the bracket by
\[
 O(M_c q^{-3k}(\lambda+q^{-3}+\epsilon)|t|e^{a|t|/(2q^3)})
\]
by integrating the derivative. Since \(aD/(2q^3)\le a/8<p\), scaling \(t=Dv\) gives a uniform integral bound with factor \(D^2\). Letting \(\epsilon\downarrow0\) in the geometric sum proves (1).

## Discarded regions

The contribution before s integration carries the factor \(4e^{-\lambda N-i\theta N}/q\) multiplying
\((T_a-\bar E T_b)(\cosh(as/q)-E\cosh(bs/q))\) and the Gaussian. Since
\[
 \sqrt w\le q^2+5+s,\qquad -\lambda N\le-\lambda q^4+\lambda s^2,
\]
(1), \(|C_h|\ll D\), and \(D\le q\) bound its normalized absolute value after summing h by
\[
 \ll \sqrt B(1+q)^3 e^{P(q)}e^{-pBs^2/2},\qquad
 P(q)=aq-\lambda q^4.
\]
Here the linear growth in s is absorbed uniformly for large R. The exact loss is
\[
 P(R)-P(q)=\frac{a(q-R)^2}{4R}((q/R)^2+2q/R+3).
\]
Consequently all \(m\ge1\) and all \(|q-R|>R^{2/3}\) together cost
\(O(R^K e^{P(R)-\eta R^{1/3}})\) for fixed \(K,\eta>0\). Indeed the s tail starting at 1 gains \(e^{-pB/4}\), and half the displayed quadratic loss suffices to sum every polynomial in q with polynomial cost in R. These estimates hold for both B values.

## Difference in the surviving window

For \(m=0,\ |q-R|\le R^{2/3}\) we have \(N=q^4,\ e^{-i\theta N}=1\). Set \(H=q^{-2}\cosh(aq)\). Uniformly on \(0\le u\le1\), (1) gives
\[
 (T_a(u)-\bar E T_b(u))/H=C_h+r_h+O(q^{-3}D u),
 \qquad |r_h|\ll q^{-3}D^2+e^{-(a-b)q}D.
\]
Here \(r_h\) is the error at zero, independent of B. The u-dependent remainder after normalized integration costs \(O(q^{-3}D/\sqrt R)\) by the Gaussian second moment, with \(4He^{-\lambda q^4}/q\) factored out. This control matters because a separate absolute error estimate at each B for the constant term could obscure the difference.

For the constant term extend the s integral to infinity at cost \(O(D e^{-\eta\sqrt R})\) in the same units. Completing the square and using evenness gives the normalized integral of the second bracket as
\[
 G\left(e^{L_a/B}-E e^{L_b/B}\right),\qquad
 G=\sqrt\pi/(2\sqrt p),\qquad L_c=(c^2/q^2-b^2/R^2)/(4p).
\]
Put \(\delta=1/(2\sqrt R)\). Subtracting the two values gives
\[
 G\delta\left[\frac{a^2-b^2}{4p q^2}+(1-E)L_b
 +O(R^{-4}/\sqrt R)\right].
\]
Throughout this window \(L_b=O(R^{-2-1/3})\). Thus the possibly correlated inverse phase is small even under absolute summation. In detail,
\[
 \sum_h D\ll q\log(2q),\quad \sum_h D^2\ll q^2,\quad
 \sum_h C_h=\varphi(q)/2
\]
by harmonic summation and pairing conjugates. Combining the estimates, the difference for each such q equals
\[
 \frac{4He^{-\lambda q^4}}q\,G\delta
 \left[\frac{(a^2-b^2)\varphi(q)}{8p q^2}
       +O(q^{-4/3}\log(2q))\right].
\]
In particular the \(r_h\) terms cost \(O(q^{-3})\) inside the square brackets and the u-dependent errors cost \(O(q^{-2}\log(2q))\). Conjugation under \(h\mapsto q-h\) makes the total real.

The main term dominates uniformly since
\[
 \frac{q}{\varphi(q)}
 =\prod_{\ell\mid q,\ \ell\ {\rm prime}}(1-\ell^{-2})^{-1}
 \sum_{d\mid q,\ d\ {\rm squarefree}}d^{-1}
 \le \left(\sum_{n\ge1} n^{-2}\right)(1+\log q).
\]
All surviving q terms are therefore positive for large R. The integer nearest R alone gives a lower bound of order at least
\(e^{P(R)}R^{-9/2}/\log(2R)\), since its exponent loss is \(O(1/R)\). The discarded regions are smaller than this bound, and the entire sum is bounded above by a polynomial times \(e^{P(R)}\). This proves the claimed limit since \(P(R)=3aR/4\).
