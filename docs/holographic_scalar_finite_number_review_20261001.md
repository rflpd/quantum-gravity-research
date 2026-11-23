# Independent crossed-number finite scalar review

Date: 2026-10-01. This review derives only the two crossed number-channel
contributions from the existing complete single-exchange Mellin inverse.
The direct annihilation channel is the parent's calculation. In the final
comparison, its scalar finite coefficient `a_pair = -3/8` is an explicitly
supplied input, not an independently derived result of this review.
All coefficients below multiply G, at fixed physical external dimension
D and unit external two-point normalization, with zero independent quartic.

## Result

The proposed per-crossed-channel coefficients are correct:

\[
 K_\times=-2D^2+C_0J,\qquad
 B_\times=-4D^2+\frac{8D^2}{\Gamma(D)^2}L
 +C_0J[4\psi(D)-2\psi(2D)+2\gamma_E],
\]
\[
 J=\frac{\Gamma(D)^4}{\Gamma(2D)},\qquad
 C_0=\frac{2D^2\Gamma(2D-1)}{\Gamma(D)^4},\qquad
 L=\int_{c-i\infty}^{c+i\infty}\frac{d\alpha}{2\pi i}
 \Gamma(\alpha)^2\Gamma(D-\alpha)^2\alpha S_D(2\alpha),
 \quad 0<c<\min(1,D).
\]

Here a crossed diagram contributes
\(z^{2D}[2K_\times\log z+B_\times]+o(z^{2D})\) on the physical
diagonal. Each of the two crossed diagrams occurs once.

The proposed real integral is also correct:

\[
 \boxed{L=\frac J2-\frac{JD}{4}\int_0^1
 [{}_2F_1(1-D,1-D;2;x)-1]
 {}_2F_1(D+1,D+1;2D+1;1-x)\,dx.}
\]

At D=3/2, entirely analytic bounds give

\[
 \boxed{\frac{\pi^2}{64}+\frac\pi8-\frac49
 \le L\le\frac{\pi^2}{64}.}
\]

Together with the parent-supplied direct coefficient, these imply

\[
 a_{1,\mathrm{EFT}}=\frac{33}{8}+\frac{144L}{\pi}-36\log2,
 \qquad
 \boxed{I_{\mathrm{EFT}}-I_{\mathrm{formal}}
 =\frac{141}{8}+\frac{144L}{\pi}>\frac{505}{24}>0.}
\]

Thus the same derivative-free quartic cannot match both stipulated formal
data, conditional on the parent's direct scalar coefficient and the common
normalization and stress subtraction. This exclusion uses no numerical fit
or uncertified decimal. Numerical integration independently supports
`L = pi/24`, but that equality is not proved or used here.

## 1. Complete inverse and the contour collision

The starting point is the complete inverse in
[the existing inverse argument](holographic_mellin_inverse_argument_20261001.md)
and [its contour review](holographic_mellin_inverse_review_20261001.md).
Write its arguments as A,B to distinguish them from the external U,V:

\[
 E(A,B)=P(B)+\int\frac{d\alpha\,d\beta}{(2\pi i)^2}
 A^{\alpha+\beta}B^{-\beta}
 \Gamma(\alpha)^2\Gamma(\beta)^2
 \Gamma(D-\alpha-\beta)^2
 \left[\frac{8D^2}{\Gamma(D)^2}\alpha\beta
 S_D(2\alpha+2\beta)-C_0\right],
\]
\[
 S_D(2q)=\frac12\sum_{m=0}^\infty\frac{w_m}{q-m},\qquad
 w_m=\frac{(1-D)_m^2}{m!(m+1)!},\qquad
 P(B)=2D^2\left[\log B\,\coth\frac{\log B}{2}-2\right].
\]

Use upward contours with Re(alpha)=c, Re(beta)=b and
\(c,b>0\), \(c+b<\min(1,D)\). The inverse measure and the factor 1/2
in S are both essential.

There are two distinct contour operations. First, in the dimensional
regulator H=d_boundary/2>1, the leading exchange pole lies at
\(t=2(H-1)\). Moving the upward t contour to a fixed line to its right
gives old integral = new integral minus one half its t-residue, since the
measure is \(dt/(4\pi i)\). Its inner contour must still satisfy
\(-2(H-1)<\Re s<0\). This strip collapses at H=1. The previously
evaluated, complete residue is

\[
 C_H(A,B)=\frac{2\pi^{1-H}D^2\Gamma(H+1)^3}
 {H(2H-1)\Gamma(2H+2)}A^{H-1}(1-B)^2
 {}_2F_1(H+1,H+1;2H+2;1-B).
\]

At fixed positive A,B, its H->1 limit is P(B). Consequently the
collapsing-contour contribution must be retained before taking B small.
Setting H=1 in the amplitude on the fixed contour alone loses this term.
This review takes the already defined H=1 inverse first; it does not assert
uniformity of the H limit at B=0.

In particular, the exact elementary expansion is

\[
 P(B)=-2D^2\log B-4D^2
       -\frac{4D^2 B\log B}{1-B}.
\]

The collision therefore contributes both the logarithm and the finite
constant. Retaining only its known logarithmic coefficient would miss
\(-4D^2\) per crossed channel.

## 2. The beta=0 residue

Now set A=1 and B=U with 0<U<1. Move the beta contour left to
Re(beta)=-eta, where \(0<\eta<\min(c,1)\). This crosses only the
double pole of Gamma(beta)^2 at beta=0. In particular, the exchange
pole beta=-alpha remains to the left, since -eta>-c. The other exchange
poles are beta=m-alpha with m>=1 and remain to the right of the original
line. Gamma(D-alpha-beta) poles are also to the right. There is no
additional alpha=0 collision during this local deformation.

An upward contour moved left gives old integral = new integral plus
the residue. At beta=0, put
\(W_\alpha=\Gamma(\alpha)^2\Gamma(D-\alpha)^2\). The expansions are

\[
 \Gamma(\beta)^2=\beta^{-2}-2\gamma_E\beta^{-1}+O(1),
 \quad U^{-\beta}=1-\beta\log U+O(\beta^2),
\]
\[
 \Gamma(D-\alpha-\beta)^2
 =\Gamma(D-\alpha)^2[1-2\beta\psi(D-\alpha)+O(\beta^2)].
\]

The exchange term already contains beta. Its residue is precisely
\(8D^2 L/\Gamma(D)^2\); it has no log(U) at this pole. The constant
Mellin term contributes

\[
 C_0\int\frac{d\alpha}{2\pi i}W_\alpha
 [\log U+2\gamma_E+2\psi(D-\alpha)].
\]

Barnes' first lemma and its D derivative give

\[
 \int\frac{d\alpha}{2\pi i}W_\alpha=J,\qquad
 \int\frac{d\alpha}{2\pi i}W_\alpha\psi(D-\alpha)
 =\frac12\partial_DJ
 =J[2\psi(D)-\psi(2D)].
\]

Combining this residue with P(U) proves

\[
 E(1,U)=K_\times\log U+B_\times+O(U^\eta)
           +O(U|\log U|),
\]

with the coefficients stated above. Differentiation under the Barnes
integral is allowed on a fixed admissible contour by exponential Gamma
decay, including the logarithmic growth of the digamma factor.

## 3. Both crossed paths, stress, and the remainder

The two diagrams in the 12-34 prefactor are

\[
 F_\times^{(1)}=(U/V)^D E(V,U),\qquad
 F_\times^{(2)}=U^D E(1/U,V/U)=U^D E(1/V,U/V).
\]

The last equality uses the within-pair identity
\(E(A,B)=E(A/B,1/B)\); it introduces no multiplicity or branch change
for positive arguments. With U=z^2, V=(1-z)^2, both first arguments
tend to one, while the second arguments tend to U with relative error
O(z). Also V^{-D}=1+O(z) and log(U/V)=log U+O(z).

The beta-residue coefficients are continuously differentiable in A in a
compact positive neighborhood of one. Differentiating A^(alpha+beta)
only adds a polynomial Mellin factor. The shifted double inverse has
absolute value O(B^eta) uniformly there: its Gamma product has exponential
decay proportional to
\(\exp[-\pi(|y_\alpha|+|y_\beta|+|y_\alpha+y_\beta|)]\), and its
spectral denominators remain a fixed distance from their poles.
The positive weight sum is finite. These facts bound the horizontal
contour-closing segments and justify the preceding residue operation.

For example, c=b=1/4 and eta=1/8 are admissible at D=3/2. Each crossed
diagram therefore obeys

\[
 F_\times^{(j)}
 =z^{2D}[2K_\times\log z+B_\times]
 +O(z^{2D+2\eta})+O(z^{2D+1}|\log z|),\qquad j=1,2.
\]

This sufficient remainder is o(z^3) at D=3/2. No assertion about the
optimal subleading power is needed. In particular neither crossed
diagram contains a z^2 stress contribution. A more aggressive beta shift
through beta=-alpha would require further residues and is unnecessary.

The Ward stress block of the complete correlator is

\[
 F_T(z,z)=\frac{2D^2}{3}z^2{}_2F_1(2,2;4;z).
\]

At D=3/2 it contains both \(3z^2/2\) and \(3z^3/2\). To identify the
lowest scalar OPE correction a1, subtract this entire block, or at least
both these terms, before reading the z^3 constant of the full correlator.
The stress z^3 term is a descendant of the protected spin-two family,
not a new scalar. The crossed coefficients obtained here need no such
internal subtraction: they start at z^3 log(z) and z^3. The parent's
`a_pair = -3/8` must be its scalar coefficient after consistent stress
subtraction. This review does not recompute that direct contribution.

Under the isolated lowest scalar convention
\(C_{OOX}^2=2+Ga_1+O(G^2)\), \(\Delta_X=2D+GK+O(G^2)\), the leading
scalar term is \(z^{2D}[2K\log z+a_1]\). Normalized scalar descendants
and dimension derivatives of their nonleading terms start at higher
powers of z. The preceding expansion therefore identifies the two
crossed contributions to these coefficients without a finite-z fit.

## 4. Real one-dimensional representation

Define

\[
 W(x)=\sum_{m=0}^\infty w_mx^m={}_2F_1(1-D,1-D;2;x),
 \qquad
 H_D(x)={}_2F_1(D+1,D+1;2D+1;1-x).
\]

Separate the m=0 term before doing any integral:

\[
 \alpha S_D(2\alpha)=\frac12
 +\frac12\sum_{m\ge1}w_m\frac{\alpha}{\alpha-m}.
\]

For c<1 and every m>=1,
\((\alpha-m)^{-1}=-\int_0^1x^{m-\alpha-1}dx\).
Introduce the Barnes kernel

\[
 \mathcal B(x)=\int\frac{d\alpha}{2\pi i}W_\alpha x^{-\alpha}
 =J\,{}_2F_1(D,D;2D;1-x).
\]

One derivation is to convolve the two beta integrals for
Gamma(alpha)Gamma(D-alpha), obtaining

\[
 \mathcal B(x)=\Gamma(D)^2\int_0^1
 \frac{q^{D-1}(1-q)^{D-1}}{[1-(1-x)q]^D}\,dq.
\]

Euler's hypergeometric integral evaluates this expression as written.
The standard identity uses ordinary 2F1 here; the regularized boldface
function in [DLMF 15.6.1](https://dlmf.nist.gov/15.6.E1) requires its
Gamma(c) conversion. Differentiating yields

\[
 \int\frac{d\alpha}{2\pi i}W_\alpha\alpha x^{-\alpha}
 =-x\mathcal B'(x)=\frac{JD}{2}\,x H_D(x).
\]

Substitution gives the real-integral formula in the result. The m=0
contribution J/2 is not optional; applying the integral representation
for (alpha-m)^{-1} to that term would be invalid on c>0.

All rearrangements are absolutely justified for D>1 and
0<c<min(1,D). Indeed W(x)-1=O(x) at zero and is bounded at one, while
the absolute x-dependent majorant before the Barnes integration is
\(x^{-c-1}[W(x)-1]\). It is integrable. The remaining absolute
Barnes moment with |alpha| is finite by Gamma decay. The weight series
can therefore be exchanged with both integrations.

For explicit endpoint control, Euler transformation gives

\[
 H_D(x)=x^{-1}{}_2F_1(D,D;2D+1;1-x),\qquad
 C_D=\frac{\Gamma(2D+1)}{\Gamma(D+1)^2}.
\]

Gauss summation gives the limiting numerator C_D at x=0 and
\(W(1)=\Gamma(2D)/\Gamma(D+1)^2\). These are the standard
[Euler transformation](https://dlmf.nist.gov/15.8.E1) and
[Gauss sum](https://dlmf.nist.gov/15.4.E20), with their convergence
conditions satisfied. Hence

\[
 \lim_{x\downarrow0}[W(x)-1]H_D(x)
 =\frac{(D-1)^2}{2}C_D,\qquad
 \lim_{x\uparrow1}[W(x)-1]H_D(x)=W(1)-1.
\]

At D=3/2 these limits are \(4/(3\pi)\) and
\(32/(9\pi)-1\), respectively. Although the individual H_D diverges
at zero, their product extends continuously to the closed interval.
It is real and nonnegative throughout.

## 5. Rigorous bounds and the invariant comparison

For 0<=x<=1, positivity of the coefficients and x^m<=x for m>=1 give

\[
 0\le W(x)-1\le[W(1)-1]x.
\]

The transformed hypergeometric series also has positive coefficients,
so its value at 1-x is at most its Gauss sum at one. Therefore

\[
 0\le[W(x)-1]H_D(x)\le[W(1)-1]C_D.
\]

Integrating over an interval of length one proves

\[
 \frac J2-\frac{JD}{4}[W(1)-1]C_D\le L\le\frac J2.
\]

At D=3/2, use
\(J=\pi^2/32\), \(W(1)=32/(9\pi)\), \(C_D=32/(3\pi)\).
The proposed lower bound simplifies exactly to
\(\pi^2/64+\pi/8-4/9\), confirming the parent's algebra. It is
strictly positive: pi>3 alone makes it greater than 41/576.

Also \(C_0J=9/4\) and
\(4\psi(3/2)-2\psi(3)+2\gamma_E=5-8\log2\). Thus

\[
 K_\times=-\frac94,\qquad
 B_\times=\frac94-18\log2+\frac{72L}{\pi},
\]
\[
 K_{\mathrm{number}}=-\frac92,\qquad
 a_{\mathrm{number}}=\frac92-36\log2+\frac{144L}{\pi}.
\]

Use the parent's direct scalar inputs \(K_{\mathrm{pair}}=0\) and
\(a_{\mathrm{pair}}=-3/8\). Then the complete scalar coefficients are

\[
 K_{\mathrm{EFT}}=-\frac92,\qquad
 a_{1,\mathrm{EFT}}=\frac{33}{8}-36\log2+\frac{144L}{\pi}.
\]

The contact relation and target are those fixed in the
[contact matching results](holographic_contact_matching_results_20261001.md):

\[
 I=a_1-(5-8\log2)K,\qquad
 (K_{\mathrm{formal}},a_{1,\mathrm{formal}})=(-9,-36),\qquad
 I_{\mathrm{formal}}=9-72\log2.
\]

Direct substitution cancels every logarithm from the difference:

\[
 I_{\mathrm{EFT}}-I_{\mathrm{formal}}
 =\frac{141}{8}+\frac{144L}{\pi}.
\]

The analytic interval is exactly

\[
 \boxed{\frac{285}{8}+\frac{9\pi}{4}-\frac{64}{\pi}
 \le I_{\mathrm{EFT}}-I_{\mathrm{formal}}
 \le\frac{141}{8}+\frac{9\pi}{4}.}
\]

Its lower endpoint increases with pi. Consequently the elementary
inequalities 3<pi<22/7 already give the fully rational certificate

\[
 \boxed{\frac{505}{24}<I_{\mathrm{EFT}}-I_{\mathrm{formal}}
 <\frac{1383}{56}.}
\]

There is no loophole from the size or sign of the contact: the
derivative-free contact leaves I unchanged. This conclusion addresses
only that one contact and the stipulated formal two-chirality target;
it is not an invariance under derivative interactions, a mass-scheme
change, or a different external normalization. No direct-channel
calculation or finite-G error control is supplied by this sidecar.

## 6. Independent numerical diagnostic, not the certificate

A standalone 45-digit mpmath quadrature of the real integral, subdivided
at x=1/10 and x=1/2, gave

```text
integral [W(x)-1] H_D(x) dx = 0.201564849124299834532382127128786758866065
L                          = 0.130899693899574718269276807636645953508215
```

The latter agrees with pi/24 to the 42 displayed significant digits.
Equivalently the integral agrees with 4/3-32/(9pi). These observations
were obtained by integrating the derived expression, without using the
hypothesized value as input, fitting a small-cross-ratio series, or
using a full-correlator numerical diagnostic. They do not prove an exact
identity. The exclusion in section 5 stands independently of them.

A separate 30-digit quadrature of the defining complex Barnes integral
on Re(alpha)=1/4, using 128 spectral weights and |Im(alpha)|<=15,
gave `0.1308996939082986598945916882`. Its difference from the real
integral is about `8.724e-12`. This supplies a second numerical check of
the sign and normalization, with spectral and frequency truncation
explicit; it is not an additional certified bound.

Only this review file is written. Read-only symbolic checks confirmed
the simplification of the L bound, both invariant endpoints, and the
rational certificate. The direct finite part remains the parent's
responsibility as requested.

## 7. Independent audit of the exact rational certificate

Follow-up review of the parent's
[finite-coefficient argument](holographic_scalar_finite_argument_20261001.md),
[implementation](../scripts/holographic_scalar_finite.py), and
[tests](../tests/test_holographic_scalar_finite.py). No correctness issue
was found in the proposed two tails, rectangle indexing, interval
propagation, or coefficient algebra. The direct-channel derivation remains
outside this sidecar; the assembled coefficient continues to use the
parent's direct result.

### Positive double series and coefficient bounds

Here B denotes the real integral in section 6, not the second argument
of E used earlier. Write

\[
 \widetilde W(x)=\frac{W(x)-1}{x}
 =\sum_{m\ge1}w_m x^{m-1},\qquad
 H(x)={}_2F_1(3/2,3/2;4;1-x)
 =\sum_{k\ge0}h_k(1-x)^k.
\]

All coefficients are nonnegative, so Tonelli's theorem gives

\[
 B=\sum_{m\ge1,k\ge0}w_mh_k\operatorname{Beta}(m,k+1),\qquad
 \operatorname{Beta}(m,k+1)=\frac{(m-1)!k!}{(m+k)!}.
\]

Integrability follows independently from the uniform bounds below.
This establishes that the exact rectangular sum is a lower bound, not
just a convergent numerical approximation.

Let \(c_j=\binom{2j}{j}/4^j\). The bound \(c_j^2\le1/(j+1)\)
starts with equality at j=0. Its induction step follows from

\[
 \frac{c_{j+1}}{c_j}=\frac{2j+1}{2(j+1)},\qquad
 4(j+1)^3-(2j+1)^2(j+2)=3j+2>0.
\]

The exact coefficient formulas and their consequences are

\[
 w_m=\frac{c_{m-1}^2}{4m^2(m+1)}
 \le\frac1{4m^3(m+1)}\le\frac1{4m^4},\quad m\ge1,
\]
\[
 h_k=\frac{6(2k+1)^2c_k^2}{(k+1)(k+2)(k+3)}
 \le\frac{24}{(k+1)^2},\quad k\ge0.
\]

For the latter inequality, after using the binomial bound the remaining
polynomial inequality is
\(4(k+2)(k+3)-(2k+1)^2=16k+23>0\).
Thus both quoted coefficient estimates hold even at the first retained
or omitted index; neither needs an asymptotic qualification.

### Rectangle complement and its endpoints

The rectangle is precisely 1<=m<M, 0<=k<K, with M>=2 and K>=1.
The omitted indices are covered by the two strips m>=M and k>=K.
Bounding each against the complete other index safely overcounts their
intersection. From pi>3 and Gauss summation,

\[
 0\le H(x)\le\frac{32}{3\pi}<\frac{32}{9},\qquad
 0\le\widetilde W(x)\le\frac{32}{9\pi}-1<\frac5{27}.
\]

Therefore the full m strip is bounded by

\[
 R_m\le\frac{32}{9}\sum_{m=M}^\infty
 \frac1{4m^4}\int_0^1x^{m-1}dx
 \le\frac89\sum_{m=M}^\infty m^{-4}
 \le\frac8{27(M-1)^3}.
\]

The last step uses the decreasing-function integral test on [M-1,infinity).
The parent has only discarded a favorable factor 1/m. Keeping it would
give the optional stronger bound \(2/[9(M-1)^4]\); the implemented
bound is valid as stated and does not need this improvement.

For the complete k strip,

\[
 R_k\le\frac5{27}\sum_{k=K}^\infty
 \frac{24}{(k+1)^2}\int_0^1(1-x)^kdx
 =\frac{40}{9}\sum_{k=K}^\infty(k+1)^{-3}
 \le\frac{20}{9K^2}.
\]

Here the integral test runs over [K,infinity), since the series starts
at k+1=K+1. The endpoints M-1 and K in the code are thus both correct.
The resulting exact enclosure is

\[
 B_{MK}\le B\le B_{MK}
 +\frac8{27(M-1)^3}+\frac{20}{9K^2}.
\]

The script's three recurrences agree with these definitions:

\[
 \frac{w_m}{w_{m-1}}=\frac{(2m-3)^2}{4m(m+1)},\quad
 \frac{h_{k+1}}{h_k}=\frac{(2k+3)^2}{4(k+1)(k+4)},\quad
 \frac{\operatorname{Beta}(m,k+2)}{\operatorname{Beta}(m,k+1)}
 =\frac{k+1}{m+k+1}.
\]

Its initial values w_0=h_0=1 and Beta(m,1)=1/m, and its exclusive
Python range endpoints, implement exactly the stated rectangle.

### Constants, signs, and exact arithmetic

The alternating atan series brackets its exact value between successive
partial sums for either parity of the number of terms. The Machin
combination uses the lower atan(1/5) and upper atan(1/239) for its lower
endpoint, reversing them for the upper endpoint. Its identity can be
checked with tan(4 atan(1/5))=120/119 and subtraction of atan(1/239),
which gives tangent one on the first-quadrant branch.

For N retained terms in the positive atanh series, the omitted log(2)
tail is at most

\[
 2\sum_{n=N}^\infty\frac{3^{-(2n+1)}}{2n+1}
 \le\frac{2\,3^{-(2N+1)}}{2N+1}\sum_{j\ge0}9^{-j}
 =\frac9{4(2N+1)3^{2N+1}},
\]

exactly the implemented rational expression.

Substituting \(L=\pi^2/64-3\pi^2B/256\) gives

\[
 a_1=\frac{33}{8}+\pi\left(\frac94-\frac{27B}{16}\right)
 -36\log2,\qquad
 \mathrm{gap}=\frac{141}{8}
 +\pi\left(\frac94-\frac{27B}{16}\right).
\]

The code bounds the parenthesis using reversed B endpoints, verifies
that its lower bound is positive, and then multiplies positive intervals.
It uses the upper log(2) bound for the lower a1 endpoint. These operations
give valid enclosures even though B and pi are not independent constants;
such interval propagation needs enclosure, not statistical independence.
The grouping of the pi terms also avoids unnecessary interval widening.

The certificate path uses integers and Fraction throughout. NumPy/SciPy
imports and subsequent diagnostics do not enter these expressions.
Decimal rendering uses floor on the signed rational before formatting
and a one-unit increment for the upper endpoint when needed. This is
outward rounding for negative a1 as well as positive gap.

### Verification and scope

The six existing tests passed under
`python3 -B -m unittest discover -s tests -p test_holographic_scalar_finite.py -v`.
This includes exact stored-certificate replay and a negative control that
perturbs a rational endpoint by 10^(-80). A separate in-memory calculation
using binomial coefficients and factorials, without the script's three
recurrences, reproduced its lower sums for rectangles (M,K)=(2,1),
(3,2), (6,8), and (8,5). Symbolic checks reproduced the two positive
polynomial slacks above and the assembled coefficient formulas.

Recomputing the refined (64,256) certificate with 24 constant-series
terms gives these outward decimal enclosures of exact rational intervals:

```text
B:    [  0.2015576508,   0.2015927443 ]
a1:   [ -14.8284463844, -14.8282603390 ]
gap:  [ 23.6248521157,  23.6250381612 ]
```

These endpoints are certificates, unlike the ordinary quadrature in
section 6. They exclude zero gap without proving any guessed exact value
of B or L. They certify the derived tree-order coefficient for the
specified fixed-physical-dimension, unit-normalization scalar problem,
using the established channel extraction and direct input. They do not
certify floating inverse-Mellin diagnostics, a finite-G remainder, an
arbitrary spectrum, general derivative interactions, or a publication
error. The scope flags in the parent script respect those distinctions.
No code, report, test, or other document was edited for this audit.
