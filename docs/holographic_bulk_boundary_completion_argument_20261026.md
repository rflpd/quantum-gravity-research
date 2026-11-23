# Differentiated boundary remainder for the finite construction

2026-10-26. This closes the finite infinity-expansion derivative gap
left by the preceding partial boundary review. The common-domain
identification and actual-source coefficient ledger are separately
reviewed. No complete entropy or new-physics conclusion is asserted.

## BC1. Fixed finite hierarchy and infinity operator

Use N=10, s_n=3+n, delta=sqrt(5)-2 and Delta=3+delta. For the
same five-slot tensor operator and reflecting selection, take

```text
M_(3+n) F_n=-B_x partial_x F_(n-1)+partial_x^2 F_(n-2),
Q_N=sum_(n=0)^N z^(3+n) F_n(x,T/z),
LQ_N=z^(N+2)(B_x partial_x F_N-partial_x^2 F_(N-1))
                                  -z^(N+3)partial_x^2 F_N.       (BC1)
```

Missing negative-index profiles vanish. Initial coefficient functions
have the finitely many ordinary x derivatives used below. The
[front review](holographic_bulk_forced_parametrix_front_review_20261026.md)
establishes finite selected profiles, their matching, and H^b front
regularity for the exact N10 residual whenever b<6. This is a finite
linear combination of derivatives of the assigned coefficient functions;
no x-derivative series is summed.

Set D=r partial_r. The exact infinity form is

```text
M_s=C-(s-D)(s-2-D)+r^-1 B_T D+r^-2 D(D-1).             (BC2)
```

For r^k P(log r), the first term is
I_m+(2m-2)partial_t-partial_t^2, m=s-k,
I_m=C-m(m-2), t=log r. Stacking the finite levels and their first
Euler derivatives gives a regular-singular system in w=1/r: the
coefficient matrices are analytic near w=0, and lower-level forcing
enters with nonnegative integer powers of w. The finite regular-singular
theorems already checked and
[archived](../data/derived/holographic-forced-parametrix-20261026/milicic-de.pdf)
therefore give convergent power/log expansions, with finite log degree.

## BC2. Allowed powers and the differentiated remainder

At level n the homogeneous fast powers are n+1,n,n-delta; the excluded
slow powers are n+3,n+4,n+2+sqrt(5). A selected predecessor's forcing
has largest integer power n and largest noninteger power n-1-delta.
Induction in the finite hierarchy therefore leaves only the exponent sets

```text
{n+1-j : j>=0} union {n-delta-j : j>=0}                (BC3)
```

after the inherited slow branches and their coupled descendants are
removed. This removal is the fixed reflecting selection, not omission
of inconvenient forcing. The recursion BC2 only lowers powers by one
or two. A resonance may increase log degree, but introduces no new
exponent or larger power. The integer and noninteger sets cannot
resonate with each other because delta is irrational.

The top integer power n+1 is purely tangential and has no forcing at
that power, hence has a constant coefficient A_n(x). The power n is
mixed and has the single resonant logarithm B_n(t)=b_n t+c_n. The
leading noninteger term has the scalar eigenvector and coefficient D_n(x),
without a leading logarithm. All coefficients are fixed connection
coefficients, not fitted data. The next integer term is r^(n-1)C_n(t).
Direct comparison of coefficients gives

```text
F_n=r^(n+1)A_n+r^n B_n(t)+r^(n-delta)D_n+r^(n-1)C_n(t)+E_n,
b_n=[-B_x partial_x A_(n-1)-(n+1)B_T A_n]/4,
(I_4+6 partial_t-partial_t^2)C_n
 =-B_x partial_x B_(n-1)+partial_x^2 A_(n-2)
                       -B_T(n B_n+partial_t B_n)-n(n+1)A_n.     (BC4)
```

I_4 is invertible, so C_n is affine in t. No omitted term of power
greater than n-1-delta remains in BC3 after these four terms. For every
fixed k and finitely required x derivative order j, convergence of the
analytic coefficient series on a smaller w disk implies

```text
||(r partial_r)^k partial_x^j E_n(.,r)||_L2_x
 <= C_(n,k,j) r^(n-1-delta)(1+log r)^M_N, r>=R.        (BC5)
```

Here R is a fixed sufficiently large number; any finite interval from
2 to R is controlled by ordinary smooth ODE dependence. To see why
convergence supplies DERIVATIVE bounds, write each remaining series
as r^lambda (log r)^h a(1/r), with a analytic. On a smaller closed
disk every finite Euler derivative of a is bounded by its convergent
derivative series or Cauchy's estimate. Euler differentiation preserves
the leading radial power and cannot increase the log degree. There
are finitely many exponent families and log degrees. The x-dependent
coefficients are finite linear maps on finitely many derivatives of
the original coefficient functions, so the same argument applies in
their L2_x norm. This proves BC5 rather than assuming that an ordinary
pointwise asymptotic can be differentiated.

## BC3. Finite subtraction and the repaired forcing

Let l=log(z/T). The complete terms of LQ_N through radial power3 are

```text
z R_1+z^2 R_2(l)+z^(2+delta)R_delta+z^3 R_3(l),
R_1=T^(N+1) B_x partial_x A_N,
R_2=T^N[B_x partial_x B_N(-l)-partial_x^2 A_(N-1)]
                                      -T^(N+1)partial_x^2 A_N,
R_delta=T^(N-delta) B_x partial_x D_N,
R_3=T^(N-1)[B_x partial_x C_N(-l)-partial_x^2 B_(N-1)(-l)]
                                      -T^N partial_x^2 B_N(-l). (BC6)
```

The derivative remainder BC5 shows that all subsequent terms begin
at3+delta, with the required finite conormal and x derivatives.
Use the explicit polynomial inverses of the
[boundary review](holographic_bulk_forced_parametrix_boundary_review_20261026.md):

```text
J_m=I_m+(2-2m)partial_l-partial_l^2,
K=B_T(partial_T-T^-1 partial_l)+B_x partial_x,
H=(partial_T-T^-1 partial_l)^2-partial_x^2,
J_3 P_3=-R_1,                 P_3=l R_1/4,
J_4 P_4=-R_2-K P_3,
J_(4+delta) P_(4+delta)=-R_delta,
J_5 P_5=-R_3-K P_4-H P_3.                             (BC7)
```

R_1 is mixed; its resonant inverse is the displayed logarithm.
R_delta is mixed and P_(4+delta)=R_delta/(2Delta).
I_4 and I_5 are invertible, and all their polynomial inputs are affine.
Set p=theta(T/z)sum_m z^m P_m, m=3,4,4+delta,5, with theta zero
below2 and one above3. The correction leaves the characteristic front
untouched, has zero initial tensor value and velocity, and inserts no
slow trace. All commutator terms are retained on 1/3<=z/T<=1/2.

With a fixed upper radial localization outside the initial causal past,
Q_app=chi(z)(Q_N+p). On the corner region its residual is a finite sum
T^(N+2+j)G_j(x,z/T), j<=4. Each G_j has boundary power3+delta with
finite logarithms and BC5 derivatives. The exact N10 front bound is
H^(5+sigma), for0<sigma<delta. The theta transition is smooth.
Consequently the
[proved source-norm criterion](holographic_bulk_forced_parametrix_argument_20261026.md)
applies with gamma=3+delta and gives

```text
J_sigma(LQ_app(T)) <= C(1+T^(N-1-sigma)),
integral_0^T0 J_sigma(LQ_app(T))dT < infinity.          (BC8)
```

The constant contains the finite spatial coefficient norms required
by the construction. No assertion of a uniform constant in N or a
numerically measured connection coefficient is needed. The region
z>2T and the fixed upper transition use the separate pre-front smooth
bound, as in the preceding criterion. All time-dependent powers and
their cutoff derivatives are included in BC8.

## BC4. Scope of the assembled implication

Together BC5, the exact boundary cancellations and the existing front
theorem close the analytic hypotheses of the sufficient forcing norm
for this finite integer hierarchy. The common compatible-core passage
must identify its retarded error with the same original reflecting
kernel; the domain review checks that step. Under that identification,
Q_app-Retarded(LQ_app) has the assigned initial family and controlled
TD8 tail. It does not thereby become the complete prepared cap.

The actual initial a, c, U, gamma and trace coefficients must be matched
without overlap. The separate source review records that ledger; no
coefficient is set to zero just because the U-only hierarchy omitted it.
The actual compact interaction, physical fold and entropy remain open.
