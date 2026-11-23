# Independent review of the finite entropy projection

Date: 2026-10-01. Scope: the static quadratic affine-mixture coefficient,
at fixed physical external dimension D=3/2 and unit two-point normalization.
The projection algebra confirms

\[
 Q_1(\theta)=\frac{\theta^4}{40}
 -\frac9{140}\theta^6\log\theta+C\theta^6+o(\theta^6),
 \qquad
 \boxed{C=\frac{a_1}{280}+\frac{2941}{58800}.}
\]

The exact rational input certificate implies

```text
C:                         [-0.0029417302845, -0.0029410658366]
entropy finite coefficient: [0.0029410658366,  0.0029417302845]
```

The entropy entry is the coefficient of G epsilon^2 theta^6 without its
logarithm. The entropy correction is -G epsilon^2 Q1. These are certified
enclosures of asymptotic coefficients, not numerical error coverage for
the full Q1 at a specified angle.

## Inputs and scope

Reviewed the current [finite-scalar argument](holographic_scalar_finite_argument_20261001.md),
[results](holographic_scalar_finite_results_20261001.md),
[finite script](../scripts/holographic_scalar_finite.py), both finite-scalar
channel reviews, the [four-point entropy argument](holographic_fourpoint_entropy_argument_20261001.md),
[results](holographic_fourpoint_entropy_results_20261001.md), and
[projection script](../scripts/holographic_fourpoint_entropy.py).
The contact comparison uses the convention in the
[contact results](holographic_contact_matching_results_20261001.md).

The supplied, proven correlator input is

\[
 F_1(z,z)=T(z)+z^3[2K\log z+a_1]+r(z),\qquad
 T(z)=\frac32z^2{}_2F_1(2,2;4;z),\qquad r(z)=o(z^3),
\]
\[
 K=-\frac92,\qquad
 a_1=\frac{33}{8}+\frac{9\pi}{4}
             -\frac{27\pi}{16}\mathcal B-36\log2,
\]
\[
 \mathcal B=\int_0^1
 \frac{{}_2F_1(-1/2,-1/2;2;t)-1}{t}
 {}_2F_1(3/2,3/2;4;1-t)\,dt.
\]

The positive integral and its rational enclosure are imported inputs.
This review independently checks their entropy projection; it does not
rederive gravitational exchange, the pointwise remainder constants, or
the continuum interacting Hessian identification. No novelty or independent
gravitational calculation follows from projecting shared input.

## Normalization, moments, and angle conversion

For the affine mixture rho=sigma+epsilon(tau-sigma), the convention is

\[
 D(\rho\Vert\sigma)=\epsilon^2 Q+o(\epsilon^2),\qquad
 D''(0)=2Q,\qquad Q=Q_0+GQ_1+\cdots,
\]
\[
 Q_1=\frac12\int_0^1F_1(A(1-x^2),A(1-x^2))\,dx,
 \qquad A=\sin^2(\theta/2).
\]

In particular the factor 1/2 is part of every moment below. Replacing Q
by the Hessian D'' doubles all displayed coefficients. At fixed physical
D there is no additional D1 partial_D Q0 term.

Put w=1-x^2. For p>-1, the substitution t=x^2 gives

\[
 J(p)=\frac12\int_0^1w^p\,dx
 =\frac14\operatorname{Beta}(1/2,p+1)
 =\frac{\sqrt\pi\,\Gamma(p+1)}{4\Gamma(p+3/2)},
\]
\[
 d_p=\psi(p+1)-\psi(p+3/2),\qquad
 \frac12\int_0^1(Aw)^p\log(Aw)\,dx
 =J(p)A^p(\log A+d_p).
\]

The logarithmic moment is absolutely integrable for p>-1, so the beta
derivative is justified on any compact subinterval of that exponent range.
The needed values are

\[
 J(2)=\frac4{15},\qquad J(3)=\frac8{35},\qquad
 J(4)=\frac{64}{315},\qquad
 d_3=2\log2-\frac{319}{210}.
\]

For example, psi(4)=11/6-gamma_E and
psi(9/2)=-gamma_E-2 log2+2(1+1/3+1/5+1/7), which fixes both signs
in d3. The stress series starts with T(z)=(3/2)(z^2+z^3)+O(z^4).
Consequently its projection through A^3 is

\[
 Q_T=\frac25A^2+\frac{12}{35}A^3+O(A^4)
 =\frac{\theta^4}{40}+\frac{\theta^6}{840}+O(\theta^8).
\]

Here A=theta^2/4-theta^4/48+theta^6/1440+O(theta^8).
The theta^6 stress coefficient includes the conversion of its leading
A^2 term; retaining only the cubic stress descendant would be incorrect.
For the scalar terms,

\[
 A^3=\frac{\theta^6}{64}+O(\theta^8),\qquad
 \log A=2\log\theta-2\log2+O(\theta^2),
\]
\[
 J(3)A^3[a_1+2K(\log A+d_3)]
 =\frac{\theta^6}{280}
   \left[a_1+2K\left(2\log\theta-\frac{319}{210}\right)\right]
   +O(\theta^8(1+|\log\theta|)).
\]

The kinematic log2 cancels the digamma log2 exactly. The log2 already
present in the physical a1 remains. Thus, for general K and a1 with the
same stress normalization,

\[
 Q_1=\frac{\theta^4}{40}+\frac K{70}\theta^6\log\theta
      +C(K,a_1)\theta^6+o(\theta^6),\qquad
 \boxed{C(K,a_1)=\frac1{840}+\frac{a_1}{280}
                         -\frac{319K}{29400}.}
\]

There is no uncontrolled integration of a pointwise asymptotic series:
if omega(A)=sup_{0<z<=A}|r(z)|/z^3, the given little-o statement implies
omega(A)->0 and the projected remainder is at most omega(A)J(3)A^3.
The stronger explicit estimate below supplies a quantitative replacement.

## Physical coefficient and entropy sign

At K=-9/2 the exact integral representation of the finite coefficient is

\[
 \boxed{C=\frac{15229}{235200}+\frac{9\pi}{1120}
                   -\frac{27\pi}{4480}\mathcal B-\frac9{70}\log2.}
\]

Equivalently, with the finite argument's
\(L=\pi^2/64-3\pi^2\mathcal B/256\),
\(C=15229/235200+18L/(35\pi)-(9/70)\log2\).
No conjectured elementary value of L or \(\mathcal B\) is used.

The interval in the opening result was obtained by evaluating
`certificate(64,256)` from the finite script in memory and applying
C=a1/280+2941/58800 to its exact Fraction endpoints. The displayed
13-place decimals are rounded outward using the script's integer
conversion, not rounded from floating point or from the printed a1 bounds.

Since the vacuum modular expectation is affine in epsilon, the quadratic
entropy change equals minus the relative entropy coefficient. Therefore
the order-G, order-epsilon^2 entropy contribution is

\[
 -G\epsilon^2Q_1
 =G\epsilon^2\left[-\frac{\theta^4}{40}
       +\frac9{140}\theta^6\log\theta-C\theta^6
       +o(\theta^6)\right].
\]

The finite coefficient -C is positive. The positive coefficient of
log(theta) multiplies a negative logarithm for 0<theta<1; it does not
mean that the logarithmic contribution itself is positive. This formula
specifies the quadratic mixture coefficient, not an interacting bound
on omitted powers of epsilon or G.

## Uniform projection of the supplied remainder bound

Assume the other review supplies finite nonnegative B1, B2 and eta>0,
uniformly for 0<z<=A0=1/16, such that

\[
 |r(z)|\le B_1z^{3+\eta}+B_2z^4(1+|\log z|).
\]

For 0<A<=A0 all points sampled by the projection satisfy this estimate.
Because log(Aw)<=0, its absolute value can be integrated exactly as
-log A-log w. Triangle inequality and the beta moments give

\[
 \boxed{|R_r(A)|\le E_r(A):=
 B_1J(3+\eta)A^{3+\eta}
 +B_2J(4)A^4[1-\log A-d_4],}
\]
\[
 R_r(A)=\frac12\int_0^1r(Aw)\,dx,\qquad
 d_4=2\log2-\frac{1879}{1260}.
\]

In particular the second term is explicitly

\[
 \frac{64B_2}{315}A^4
 \left[1-\log A-2\log2+\frac{1879}{1260}\right].
\]

This is a uniform, finite-A inequality. The endpoint w=0 is handled by
the integrable limiting majorant, not by evaluating log(0) separately.
For general exponents p,q>-1 and A<=A0<1, the hypothesis
|r(z)|<=B1 z^p+B2 z^q(1+|log z|) gives

\[
 |R_r(A)|\le B_1J(p)A^p+B_2J(q)A^q[1-\log A-d_q].
\]

The restriction p,q>-1 suffices for integration. To infer o(A^3) from
this general bound with nonzero constants requires p>3 and q>3.
Finite sums of such majorants project term by term by the same inequality.

## Exact-A truncation and finite-radius enclosure

The parent's proposed truncation is correct:

\[
 \boxed{Q_{\rm tr}(A;a_1)=\frac25A^2+
 A^3\left[\frac8{35}(a_1-9\log A-9d_3)+\frac{12}{35}\right].}
\]

It retains the exact sine angle and therefore requires no trigonometric
Taylor remainder in a finite-radius enclosure. To bound the omitted
stress terms, write

\[
 {}_2F_1(2,2;4;z)=\sum_{n\ge0}c_nz^n,\qquad
 c_n=\frac{6(n+1)}{(n+2)(n+3)},\qquad c_0=c_1=1.
\]

For integers n>=0, c_n>0 and c_n<=1, since
(n+2)(n+3)-6(n+1)=n(n-1)>=0. Hence

\[
 0\le T(z)-\frac32(z^2+z^3)
       \le\frac32\frac{z^4}{1-z},
\]
\[
 0\le R_T(A)\le\frac32\frac{J(4)A^4}{1-A}
       =\boxed{E_T(A):=\frac{32}{105}\frac{A^4}{1-A}.}
\]

With the exact a1, Q1=Qtr+RT+Rr, so

\[
 Q_{\rm tr}(A;a_1)-E_r(A)\le Q_1(A)
 \le Q_{\rm tr}(A;a_1)+E_r(A)+E_T(A).
\]

For certified a_-<=a1<=a_+, monotonicity in a1 gives the usable enclosure

\[
 \boxed{Q_{\rm tr}(A;a_-)-E_r(A)\le Q_1(A)
 \le Q_{\rm tr}(A;a_+)+E_r(A)+E_T(A).}
\]

The coefficient uncertainty contributes exactly
J(3)A^3(a_+-a_-) to the width. Evaluation of sin and log at a numerical
angle must also be enclosed before claiming numerical certified coverage.
Neither the positive-series a1 certificate nor ordinary quadrature error
estimates supply that coverage automatically. This review does not choose
or prove B1, B2, eta, or certify any full numerical Q1 value.

For the small-angle branch 0<theta<=2 arcsin(1/4), the explicit bound
also yields the asymptotic theta remainder
O(theta^(6+2 eta))+O(theta^8(1+|log theta|)); the second term includes
the angle conversion and stress truncation. The finite-radius statement
above deliberately uses exact A rather than this asymptotic notation.

## Formal target and contact invariant

In the stipulated formal convention K=-9, a1=-36, while keeping the same
stress term, the projection gives

\[
 C_{\rm formal}=-\frac{437}{14700},\qquad
 (-G\epsilon^2Q_1)_{\rm formal}
 =G\epsilon^2\left[-\frac{\theta^4}{40}
 +\frac9{70}\theta^6\log\theta
 +\frac{437}{14700}\theta^6+o(\theta^6)\right].
\]

This is a formal projection of the specified two scalar data, not a
construction of a physical correlator or a remainder certificate for it.

Let ell and f denote the entropy logarithmic and finite coefficients,
respectively, after factoring out G epsilon^2 theta^6. Then
ell=-K/70 and f=-C(K,a1). The restricted derivative-free contact response
delta a1=(5-8 log2)delta K leaves I=a1-(5-8 log2)K invariant. Its entropy
form, with the known stress finite coefficient removed, is

\[
 \boxed{\mathcal E=f+\frac1{840}
       -\left(\frac{103}{210}-2\log2\right)\ell=-\frac I{280}.}
\]

Thus the inherited invariant gap is

\[
 \mathcal E_{\rm physical}-\mathcal E_{\rm formal}
 =-\frac1{280}\left[\frac{141}{8}+\frac{9\pi}{4}
                              -\frac{27\pi}{16}\mathcal B\right],
\]

with outward rational-certificate interval
`[-0.0843751362898, -0.0843744718419]`. If a contact is chosen to match K,
the remaining entropy finite-coefficient difference equals this gap.
Its nonvanishing is the same two-observable exclusion expressed through
entropy coefficients, not an additional independent discriminator or a
statement about arbitrary derivative interactions.

## Verification record

Read-only, in-memory checks under system `python3 -B` reproduced the
digamma differences, the stress and scalar theta series, the general and
formal finite coefficients, and the contact-invariant identity using
SymPy. The existing finite script's refined exact certificate supplied
the outward intervals above. Fifteen ordinary quadratures checked the
beta/log-beta majorants at five exponents and three amplitudes; three
stress quadratures checked the sign and proposed upper tail bound.
These numerical checks are diagnostics; the displayed integral inequalities
and rational interval propagation establish the stated bounds.

Only this review document was written. No script, test, report, or baseline
was edited. Full numerical Q1 coverage awaits the separate pointwise
constants and enclosed evaluation. Independent generalized-entropy
reconstruction, finite-G control, the interacting epsilon remainder,
time dependence, and novelty remain outside this review.

## Follow-up challenge of the explicit pointwise bound

Date: 2026-10-01, after the preceding projection review. I challenged the
[explicit scalar remainder bound](holographic_scalar_remainder_bound_20261001.md)
against the complete inverse and both channel reviews. No correctness
defect was found in its defining inequalities or constants. This finding
is conditional on the stipulated complete tree inverse and previously
proved residue data. The new bound supplies the previously pending
pointwise constants; outward numerical evaluation remains a separate task.

The audit specifically checked negative-real-part Gamma recurrences,
spectral gaps, both crossed prefactors, the general-a finite residue,
its derivatives, complete stress subtraction, and powers under projection.
It does not rederive the gravitational amplitude or provide another
implementation. The parent's newly available
[remainder implementation](../scripts/holographic_scalar_remainder.py)
and its [entropy handoff](../scripts/holographic_entropy_finite.py) were
also read and checked within this scope.

### Gamma factors, moments, and contour powers

The whole-line moment normalization is
\(\int |\Gamma(a+iy)|^2dy/(2\pi)=g(a)=\Gamma(2a)/2^{2a}\).
Gamma recurrence bounds the even polynomial moments by g(a+k), while
Cauchy-Schwarz bounds odd moments by the geometric mean of adjacent even
bounds. Thus the note's M_n are upper bounds, not presumed equalities
for every n. There is no missing 2 pi or projection factor in this step.

On the direct shifted line Re(q)=7/4, the potentially dangerous factor is

\[
 |\Gamma(D-q)|^2
 =\frac{|\Gamma(3/4-i\operatorname{Im}q)|^2}
              {1/16+(\operatorname{Im}q)^2}
 \le16\Gamma(3/4)^2.
\]

This accounts for the factor 16 in C_D. After beta=q-alpha the imaginary
Jacobian is one, Re(beta)=3/2, and |S(q)|<=2W. The spatial factor is
z^(7/2) v^(-3/2), exactly as used in C_D. The shift crosses q=1 and
q=D only; Gamma(q-alpha) has no intervening pole with alpha fixed.

On the crossed line beta=-e+iy, e=1/8, recurrence gives

\[
 |\Gamma(\beta)|^2\le e^{-2}|\Gamma(1-e+iy)|^2,\qquad
 |\beta||\Gamma(\beta)|^2\le e^{-1}|\Gamma(1-e+iy)|^2.
\]

The different e powers in the constant and exchange terms of X0 are
therefore required and correct. Re(alpha+beta)=c-e=e gives spectral
gap e and |S|<=4W. The remaining Gamma bound is Gamma(D-c+e)^2.
The shift crosses beta=0 only: beta=-alpha lies strictly to its left.
For a in [v,1/v], |a^(alpha+beta)|<=v^(-e). Including the actual paths

\[
 z^3V^{-D}E(V,z^2),\qquad z^3E(V^{-1},z^2/V)
\]

gives the additional factors v^(-D) and v^(-e), respectively. Hence
C_X=(v^(-D)+v^(-e))X0 and power z^(3+2e)=z^(13/4) are correct.
Neither crossed channel is missing or counted twice.

### Residues and derivative terms

Expanding the beta=0 residue at general a, before adding P(t), gives
the bracket

\[
 B\alpha S(\alpha)
 +C[\log t+2\gamma_E+2\psi(D-\alpha)-\log a].
\]

In particular -C log(a) comes from differentiating a^beta against the
constant Mellin term. Its sign is negative. Differentiating in log(a)
then supplies an additional -C, whose absolute bound is precisely the
final +C M_0(c) in H'. The exchange term also retains the derivative of
its numerator beta. Both contributions are present in the note and code.

For the direct residue let M=B alpha beta S(q)-C, beta=q-alpha, and
tau=log V. The q derivative bracket is
\((2\psi(\beta)-\tau)M+B\alpha[S+\beta S']\).
Its subsequent tau derivative, including the prefactor, is

\[
 -\beta\{(2\psi(\beta)-\tau)M+B\alpha[S+\beta S']\}-M.
\]

Using |beta|<=|alpha|+1 and the stated digamma estimate yields exactly
N_Q, including its +1 times P_* term and its S' contribution. The
derivative holds external D fixed. The direct residue's factor log U
is 2 log z, giving 2hN_A in C_4ell, with no extra half factor.
The digamma estimate itself follows from its convergent difference series:
the real-part difference is bounded by
|b-1|(1/b+2), and the imaginary difference by |y|(b^(-2)+b^(-1)).

For the first crossed path, variation of V^(-D) contributes
Dhv^(-D)z; for the second, log(U/V)=log U-log V contributes
the k_*+K'lambda term. These recover the two crossed portions of C_4ell
and C_4. At a=1, 4k(1)=-9 and -3/8+2H(1)=a1, so no retained scalar
coefficient has been silently moved into the remainder.

### Collision and complete stress bookkeeping

The direct q=1 Barnes residue is
\(-\tfrac32z^2{}_2F_1(1,2;4;1-V)\), consistent with the note's j.
The collision term is \(\tfrac34(1-V)^2{}_2F_1(2,2;4;1-V)\).
Their positive series tails, the identity

\[
 (2z-z^2)^2+(2z-z^2)^3-4z^2-4z^3
 =z^4(-11+6z-z^2),
\]

and the full stress tail give
C_T=9+63/(5v)+27/[20(1-r)]. The numerical factors 54/(5v) and
9/(5v) in its two constituent estimates follow from x<=2z, including
the fourth and second powers of that factor two.

In the crossed collision remainder, t is either z^2 or z^2/V and obeys
z^2<=t<=r^2/v<1, so |log t|<=2|log z|. Combining
9t|log t|/(1-t) with the two external factors gives exactly
18(v^(-D)+v^(-1))/(1-r^2/v) times z^5|log z|. This verifies C_5ell
and the fifth power, including the differing V powers of the two paths.

C_T bounds direct collision plus q=1 residue minus the complete stress
block. The later entropy stress tail bounds that complete block minus
its quadratic and cubic truncation. They concern different differences;
including both is valid triangle-inequality bookkeeping.

### Integration with the reviewed projection

To avoid a sign collision with this review's earlier notation, write

\[
 \ell_p:=\psi(p+3/2)-\psi(p+1)=-d_p>0.
\]

The pointwise note calls this positive quantity d_p. In contrast, this
review's d3 in Qtr remains negative. The absolute logarithmic moments
must use |log A|+ell_p. In particular

\[
 \ell_4=\frac{1879}{1260}-2\log2,\quad
 \ell_5=\frac{20417}{13860}-2\log2,\quad J(5)=\frac{128}{693}.
\]

With constants evaluated once at any fixed r satisfying A<=r<=1/16,
define the projected scalar remainder bound

\[
 \begin{aligned}
 E_R(A;r)={}&C_XJ(13/4)A^{13/4}+C_DJ(7/2)A^{7/2}\\
 &+C_{4\ell}J(4)A^4(|\log A|+\ell_4)+C_4J(4)A^4\\
 &+C_{5\ell}J(5)A^5(|\log A|+\ell_5).
 \end{aligned}
\]

This is a direct integral inequality for the absolute majorant. Choosing
r=A is valid: A is fixed during the x integral and bounds every sampled
z. The endpoint z=0 is integrable in each term. Retaining the earlier
E_T=32A^4/[105(1-A)] and the rational coefficient enclosure gives

\[
 \boxed{Q_{\rm tr}(A;a_-)-E_R(A;r)\le Q_1(A)
 \le Q_{\rm tr}(A;a_+)+E_R(A;r)+E_T(A).}
\]

The bound note's symmetric estimate E_R+E_T is valid as well. The
parent implementation uses r=A, all five correct powers and moments,
the positive logarithmic shift, and the asymmetric interval above.
Its N_Q polynomial multiplication agrees with the derivative polynomial.
The constants remain finite as r tends to zero, so this supplies the
explicit A^(1/4) leading rate after dividing the scalar error by A^3.

### Usefulness and verification limits

The integer shorthand C_X=506, C_D=422, C_4ell=161, C_4=688 is below
the actual values and must not be substituted as upper bounds. The
defining expressions are valid; their displayed approximate values are
506.699177593224, 422.122779269441, 161.306657317300, and
688.293942609927. Finite working precision, including refinement, does
not turn these approximations into outward bounds.

For scale only, calling the parent's existing implementation with r=A
gave the following diagnostics. E=E_R+E_T and Qtr uses the midpoint of
the existing exact coefficient enclosure; no new constant implementation
or full-correlator integration was created for this check.

| A | E, approximately | E / Qtr | E / theta^6 |
| --- | ---: | ---: | ---: |
| 2^(-6) | 1.889485974e-4 | 1.57835 | 0.761866 |
| 2^(-8) | 1.828641245e-6 | 0.276308 | 0.477496 |
| 2^(-10) | 1.877607549e-8 | 0.0478778 | 0.314703 |
| 2^(-12) | 1.983057639e-10 | 0.00824539 | 0.212877 |

At the first amplitude this bound does not even establish the sign of
Q1 from Qtr. At all four amplitudes the bound alone cannot resolve the
much smaller finite theta^6 coefficient |C| approximately 0.002941.
E/theta^6 is only a scale comparison here: a bound against the truncated
theta polynomial additionally includes Qtr minus that polynomial.
Agreement of a numerical correlator integral with these broad intervals
is a consistency check, not a numerical determination of C. The exact
rational coefficient certificate is unaffected by this lack of resolution.

Read-only SymPy checks verified the general-a residue bracket, the mixed
direct derivative, stress polynomial, and both elementary logarithmic
moments. An initial check compared expanded and factored expressions
structurally; expanding their difference corrected the check and gave
zero. Existing parent functions reproduced the displayed constants and
the exact rational stress-tail expression; their p=4,5 log terms agreed
with the elementary moments above. Evaluations at 65 and 90 digits
agreed relatively within 1e-60 for the four amplitudes. This checks
transcription and stability, not outward rounding. No full numerical
Q1 coverage, finite-G control, or independent gravitational calculation
is certified by this follow-up. Only this review file was appended.

### Final N_Q implementation comparison

The positive-polynomial coding in `holographic_scalar_remainder.py`,
lines 41-54 at review time, agrees exactly with the proof. Its ascending
coefficient tuples represent

\[
 P(X)=C+BsX+BsX^2=P_*(X),
\]
\[
 \begin{aligned}
 F_1(X)&=(2p_0+\lambda+1)+(2p_0+\lambda+2p_1)X+2p_1X^2\\
       &=(X+1)(2p_0+2p_1X+\lambda)+1,
 \end{aligned}
\]
\[
 F_2(X)=(s+s_1)X+(s+2s_1)X^2+s_1X^3
       =X(X+1)[s+s_1(X+1)].
\]

Thus `product_moment(factor,P)+B*polynomial_moment(...)` is
\(\mathcal M[F_1P_*+BF_2]\), and the outer factor F is applied once.
`product_moment` correctly uses M_(i+j), preserving polynomial degree;
it does not multiply M_i M_j. An exact symbolic comparison of all
coefficients through degree four gave zero difference. No coefficient,
mixed term, or derivative contribution is missing.

All four existing tests in `test_holographic_scalar_remainder.py` passed
under `python3 -B -m unittest discover -s tests -p test_holographic_scalar_remainder.py -v`.
They cover the documented constants, moment majorants, independent
projection quadrature, validation, and decay. No tests or implementation
were added or edited. The entropy handoff's 60/90-digit diagnostic and
explicit non-outward flags are consistent with the reviewed scope; the
broad remainder enclosure is not a positive finite-coefficient interval
test and does not weaken the separate exact coefficient certificate.
