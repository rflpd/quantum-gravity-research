# Direct-channel finite residue and stress subtraction

Date: 2026-10-01. Independent analytic review at fixed external dimension
`D=3/2`, in the normalization of the existing
[Mellin inverse argument](holographic_mellin_inverse_argument_20261001.md)
and [contour review](holographic_mellin_inverse_review_20261001.md).
Scope: the direct pairing only. No crossed-channel finite number is assumed
or computed here. No numerical fitting, baseline changes, or code changes.

The result is

\[
 E(z^2,(1-z)^2)-\frac{2D^2}{3}k_4(z)
 =-\frac38 z^3+o(z^3),\qquad D=\frac32,
\]

where \(k_4(z)=z^2{}_2F_1(2,2;4;z)=z^2+z^3+O(z^4)\).
The direct scalar logarithm at order \(z^3\) vanishes. Both the quadratic
and cubic stress coefficients are exactly \(2D^2/3=3/2\).

## 1. Fixed-contour inverse and its deformation

Use upward contours, \(0<c<1/2\), and put \(q=\alpha+\beta\). Define

\[
 w_m=\frac{(1-D)_m^2}{m!(m+1)!},\qquad
 S_D(2q)=\frac12\sum_{m\geq0}\frac{w_m}{q-m},
\]
\[
 B_D=\frac{8D^2}{\Gamma(D)^2},\qquad
 C_0=\frac{2D^2\Gamma(2D-1)}{\Gamma(D)^4},
\]
\[
 \mathcal A(q,V)=\int_{\Re\alpha=c}\frac{d\alpha}{2\pi i}
 \Gamma(\alpha)^2\Gamma(q-\alpha)^2 V^{\alpha-q}
 \left[B_D\alpha(q-\alpha)S_D(2q)-C_0\right].
\]

The direct diagram is

\[
 E(U,V)=P(V)+\int_{\Re q=2c}\frac{dq}{2\pi i}
 U^q\Gamma(D-q)^2\mathcal A(q,V),
\]
\[
 P(V)=2D^2\left[\log V\coth\left(\frac{\log V}{2}\right)-2\right].
\]

The change from the two original frequencies to
\((\Im\alpha,\Im q)\) has unit Jacobian. Absolute convergence justifies
this change and the iterated integral. Keep \(\Re\alpha=c\) fixed while
moving the \(q\) contour right. Then \(\Re(q-\alpha)>0\) throughout;
no pole of either inner Gamma factor is crossed. The inner Barnes
integrals, with or without the polynomial insertion, are holomorphic for
\(\Re q>c\). Their only additional singularities after multiplication by
the spectral sum are its explicit poles \(q=m\).

For \(D=3/2\), \(w_m=O(m^{-4})\). The spectral sum and its derivatives
converge normally on compact sets away from the nonnegative integers.
On each vertical line avoiding them it is bounded by
\(\sum_m w_m/[2\operatorname{dist}(\Re q,\mathbb Z_{\geq0})]\).
With \(\alpha=c+iy\) and \(q=\sigma+it\), the Gamma product has,
up to polynomial factors, the decay

\[
 \exp\{-\pi(|y|+|t-y|+|t|)\}.
\]

This is integrable over both frequencies and remains so after the
polynomial insertions and any fixed number of \(V\) derivatives near
\(V=1\). For positive real \(V\) in a compact neighborhood of one,
\(|V^{\alpha-q}|=V^{c-\sigma}\) is uniformly bounded. A small complex
neighborhood also works: the extra exponential from \(\arg V\) is
absorbed by the Gamma decay. Thus the coefficient functions used below
are analytic in \(V\), locally uniformly in \(q\) away from their poles.

Shift to a line \(\Re q=r\) with \(3/2<r<2\). At fixed \(U>0\),
the horizontal segments vanish by the same exponential estimate. Only
\(q=1\) and \(q=D\) are crossed. With upward contours, the old integral
equals the new integral **minus** the sum of residues. There is no factor
of one half in the \(dq/(2\pi i)\) convention. The new integral satisfies

\[
 R_r(U,V)=O(U^r),
\]

uniformly for \(V\) near one as \(U\downarrow0\). In particular,
\(R_{7/4}(z^2,(1-z)^2)=O(z^{7/2})=o(z^3)\).
The Gamma pole \(q=D+1\) and exchange pole \(q=2\) are not crossed;
\(q=0\) is already to the left of the original contour. This is a finite
contour shift, with a bound on the remaining integral, not a presumed
convergent expansion obtained by closing at infinity.

## 2. The double pole and its finite term

At \(V=1\), Barnes' first lemma and its polynomial moment give

\[
 J(q)=\frac{\Gamma(q)^4}{\Gamma(2q)},\qquad
 T(q)=\frac{q^2(q+1)}{2(2q+1)},\qquad
 A(q):=\mathcal A(q,1)=J(q)[B_DT(q)S_D(2q)-C_0].
\]

For \(\delta=q-D\),

\[
 \Gamma(-\delta)^2=\frac1{\delta^2}
      +\frac{2\gamma_E}{\delta}+O(1).
\]

Consequently the negative residue at \(q=D\), before taking \(V=1\), is

\[
 U^D\left[-\mathcal A(D,V)\log U
 -\partial_q\mathcal A(D,V)-2\gamma_E\mathcal A(D,V)\right].
\]

In particular,

\[
 K_{\rm pair}=-A(D),\qquad
 a_{\rm pair}=-A'(D)-2\gamma_E A(D).
\]

Every \(q\) derivative here holds the external \(D\) fixed. Differentiating
the identity for \(S_D(2D)\) with respect to \(D\) would also differentiate
the weights and would give the wrong finite residue.

For completeness, the exact spectral identities follow from
\((-D)_m/(1-D)_m=D/(D-m)\) and Gauss summation:

\[
 S_D(2D)=\frac1{2D}{}_2F_1(1-D,-D;2;1)
 =\frac{\Gamma(2D)}{D^2(D+1)\Gamma(D)^2},
\]
\[
 \sum_{m\geq0}\frac{w_m}{(D-m)^2}
 =\frac1{D^2}{}_2F_1(-D,-D;2;1)
 =\frac{\Gamma(2D+2)}{D^2\Gamma(D+2)^2},
\]
\[
 \left.\partial_q S_D(2q)\right|_{q=D}
 =-\frac12\sum_{m\geq0}\frac{w_m}{(D-m)^2}.
\]

No terminating-parameter subtlety occurs at \(D=3/2\). The needed values
are

\[
 J(D)=\frac{\pi^2}{32},\quad T(D)=\frac{45}{64},\quad
 T'(D)=\frac{111}{128},\quad B_D=\frac{72}{\pi},\quad
 C_0=\frac{72}{\pi^2},
\]
\[
 S_D(2D)=\frac{64}{45\pi},\qquad
 \left.\partial_q S_D(2q)\right|_{D}=-\frac{1024}{675\pi}.
\]

Thus \(B_DT(D)S_D(2D)=C_0\), so \(A(D)=0\); the term proportional
to \(J'(D)\) vanishes as well. The remaining derivative is

\[
 A'(D)=\frac{\pi^2}{32}\frac{72}{\pi}
 \left[\frac{111}{128}\frac{64}{45\pi}
       -\frac{45}{64}\frac{1024}{675\pi}\right]
 =\frac38.
\]

This establishes \(K_{\rm pair}=0\) and \(a_{\rm pair}=-3/8\) exactly.

## 3. The q=1 pole supplies the missing stress subtraction

Put \(x=1-V\). For any of the symmetric Barnes insertions above,
\(V^{\alpha-q}=1+(q-\alpha)x+O(x^2)\). Symmetry under
\(\alpha\leftrightarrow q-\alpha\), with contour shifts inside the
pole-free Barnes strip, makes its linear coefficient \(q/2\) times its
constant coefficient. In particular, away from spectral poles,

\[
 \mathcal A(q,V)=A(q)\left(1+\frac q2x\right)+O(x^2).
\]

The analogous identity holds for the residue at a spectral pole.
Since \(\operatorname{Res}_{q=1}S_D(2q)=w_1/2\),
\(w_1=(D-1)^2/2\), and \(J(1)T(1)=1/3\), the negative residue
contribution to the inverse is

\[
 E_{q=1}(U,V)
 =-U\Gamma(D-1)^2\frac{4D^2w_1}{\Gamma(D)^2}
       \frac13\left[1+\frac x2+O(x^2)\right]
 =-\frac{2D^2}{3}U\left[1+\frac{1-V}{2}+O((1-V)^2)\right].
\]

Along \(U=z^2,V=(1-z)^2\), \(x=2z-z^2\), giving

\[
 E_{q=1}=-\frac{2D^2}{3}(z^2+z^3)+O(z^4).
\]

Writing \(L=\log V=2\log(1-z)\), the explicit pole term gives

\[
 P(V)=\frac{D^2}{3}L^2+O(L^4)
 =\frac{4D^2}{3}(z^2+z^3)+O(z^4).
\]

Therefore

\[
 P(V)+E_{q=1}(U,V)
 =\frac{2D^2}{3}(z^2+z^3)+O(z^4)
 =\frac{2D^2}{3}k_4(z)+O(z^4).
\]

This proves the stress normalization through precisely the descendant
order needed for the finite scalar extraction. In particular, subtracting
only the \(z^2\) stress term would shift the inferred scalar coefficient
by \(+3/2\). Treating \(P(V)\) alone as the stress block would also be
incorrect.

## 4. Remainder and the finite-coefficient limit

Analyticity and the Barnes symmetry identity imply, at \(D=3/2\),

\[
 \mathcal A(D,V)=O(x^2),\qquad
 \partial_q\mathcal A(D,V)=A'(D)(1+Dx/2)+O(x^2).
\]

Thus the \(q=D\) residue on the diagonal is

\[
 E_{q=D}=-\frac38 z^3+O(z^4)+O(z^5|\log z|).
\]

In particular, setting \(V=1\) for the leading finite coefficient was
legitimate: neither its variation nor the vanishing leading logarithm
produces an additional \(z^3\) contribution. Combining this with the
\(q=1\) calculation and the shifted-contour estimate yields

\[
 E(z^2,(1-z)^2)=\frac32 z^2+\frac98 z^3+O(z^{7/2}),
\]
\[
 \boxed{\lim_{z\downarrow0}
 \frac{E(z^2,(1-z)^2)-(3/2)k_4(z)}{z^3}=-\frac38.}
\]

The remainder can also be sharpened to \(O(z^4)\): move instead to
\(2<r<5/2\). The only additional pole is the simple exchange pole
\(q=2\), whose coefficient is analytic near \(V=1\) and whose
contribution is \(O(U^2)=O(z^4)\). The next Gamma pole is still outside
the shift. This sharpening is unnecessary for existence of the limit.

There is no unaccounted analytic \(z^3\) term in the direct pairing:
the explicit \(P\) term and the \(q=1\) residue have both been expanded
through cubic order, the \(q=D\) residue is evaluated above, the inner
Barnes contour crosses no poles, and the remaining integral is
\(o(z^3)\).

For the parent's full-correlator extraction, let the sum of the two
crossed pairings have the independently established expansion
\(z^3[b\log z+a_{\rm cross}]+o(z^3)\). Then the direct result proves

\[
 \lim_{z\downarrow0}\left\{
 \frac{F_1(z,z)-(3/2)k_4(z)}{z^3}-b\log z\right\}
 =-\frac38+a_{\rm cross}.
\]

If the crossed review supplies \(b=-9\), this is the convention with
\(+9\log z\) in the defining limit. Existence and the value of the
crossed finite term remain the crossed review's responsibility; this
note establishes the complete direct contribution and its remainder.

Verification: exact SymPy arithmetic independently checked all displayed
special values, \(A(D)=0\), \(A'(D)=3/8\), the \(q=1\) normalization,
and the Taylor coefficients of \(P((1-z)^2)\). The contour estimates
and Barnes/Gauss reductions above provide the analytic justification;
no inverse-Mellin quadrature or fitted coefficient was used.

## 5. Challenge of the completed finite argument

The direct section of the completed
[finite-coefficient argument](holographic_scalar_finite_argument_20261001.md)
agrees with this review. No direct-channel coefficient or subtraction
error was found. Its passage from the Barnes value at V=1 to the diagonal
limit requires the local analyticity and uniform contour remainder in
sections 1 and 4 above. The Gauss-identity test in
`../tests/test_holographic_scalar_finite.py` checks useful algebra but
does not establish those analytic steps. For a self-contained proof,
the parent should include or cite these estimates.

An additional explicit challenge removes reliance on symmetry alone.
With x=1-V define the unweighted and weighted Barnes integrals

\[
 H_0(q,V)=\int\frac{d\alpha}{2\pi i}
 \Gamma(\alpha)^2\Gamma(q-\alpha)^2 V^{\alpha-q},
\]
\[
 H_1(q,V)=\int\frac{d\alpha}{2\pi i}
 \alpha(q-\alpha)\Gamma(\alpha)^2\Gamma(q-\alpha)^2
 V^{\alpha-q}.
\]

Their exact local forms are

\[
 H_0(q,V)=J(q){}_2F_1(q,q;2q;x),\qquad
 H_1(q,V)=J(q)T(q){}_2F_1(q,q+1;2q+2;x).
\]

To derive them, take each Taylor coefficient under the integral using
the analytic domination already proved. The nth derivative contributes
\((q-\alpha)_n\). Barnes' lemma gives, before division by n!,

\[
 [\partial_x^n H_0]_{x=0}
 =\frac{\Gamma(q+n)^2\Gamma(q)^2}{\Gamma(2q+n)},
\]
\[
 [\partial_x^n H_1]_{x=0}
 =\frac{\Gamma(q+n+1)\Gamma(q+2)
         \Gamma(q+n)\Gamma(q+1)}{\Gamma(2q+n+2)}.
\]

Dividing by J and JT respectively gives the hypergeometric coefficients.
This derivation uses finite differentiation and local analyticity; no
unjustified interchange with an infinite Taylor series is needed.

First, at q=1 the exact exchange-pole contribution becomes

\[
 E_{q=1}(U,V)=-\frac{2D^2}{3}U\,
 {}_2F_1(1,2;4;1-V).
\]

Its series begins \(1+x/2+3x^2/10+\cdots\). This independently fixes
the linear term responsible for the stress descendant subtraction.
As a check away from the diagonal, with U=z\bar z and
V=(1-z)(1-\bar z), it gives

\[
 P(V)+E_{q=1}(U,V)=\frac{D^2}{3}
 (z^2+\bar z^2+z^3+\bar z^3)
 +O((|z|+|\bar z|)^4).
\]

Both mixed quadratic and mixed cubic monomials cancel. This is the
two-chirality stress expansion, so the diagonal cancellation is not an
accident of setting the two cross-ratios equal.

Second, the full residue coefficient at q=D is exactly

\[
 \mathcal A(D,V)=\frac94\left[
 {}_2F_1(3/2,5/2;5;x)-{}_2F_1(3/2,3/2;3;x)\right]
 =-\frac{45}{512}x^2+O(x^3).
\]

The two hypergeometric functions have the same constant and linear
coefficients; their quadratic coefficients are 35/64 and 75/128.
The surviving double-pole logarithm therefore starts at
\((45/64)z^5\log z\) on the diagonal. It cannot create a hidden
\(z^3\log z\), \(z^4\log z\), or finite \(z^3\) term.
The finite residue remains controlled by the fixed-D q derivative
already evaluated, and is exactly -3/8 at leading order.

The two general Taylor-coefficient identities and the quadratic
coefficient -45/512 were also simplified symbolically with exact
arithmetic. These checks supplement the analytic derivation above.
The parent's rational B rectangles and crossed-number integral are
outside this direct review; their correctness is neither assumed in
nor certified by the direct calculation.
