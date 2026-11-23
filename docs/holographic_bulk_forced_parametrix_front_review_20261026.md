# Finite descendant front regularity: independent review

2026-10-26. Bounded independent proof. Only this file is owned. An early
partial was saved at 13:20 UTC. The original source, actual initial jets,
reflecting realization, normal Ward root and contact Z remain fixed.

**Result.** For every fixed finite N, the reflecting-selected hierarchy
has actual convergent local power/log expansions on BOTH sides of r=1.
After its common analytic part is subtracted, every term in f_n has
power at least alpha_n=floor((n+1)/2)+1/2. This holds even with arbitrary
finite additional five-slot value/velocity data at the higher levels.
Consequently the EXACT N=10 truncation residual is locally H^s for s<6
across the front, hence H^(5+sigma) for 0<sigma<sqrt(5)-2. The statement
is local where z=T>0, not a uniform estimate at the corner T=z=0 or at
the radial boundary. The parent handles those scaling questions.

This proves finite profile existence and local regularity, not convergence
of the infinite descendant series, matching of all physical source
families, or a complete physical-cap/compact-interaction theorem.

## 1. Equations, arbitrary finite data, and exact residual

Use precisely the five-slot matrices in the frozen
[tangential argument](holographic_bulk_tangential_corner_argument_20261026.md):

```text
M_s=(1-r^2)d_r^2+[(2s-3)r I+B_T]d_r+C-s(s-2)I,
M_(3+n) f_n=-B_x f_(n-1)+f_(n-2), f_-1=f_-2=0,
q_N=sum_(n=0)^N z^(3+n) U^(n)(x) f_n(T/z),
Lq_N=z^(N+2)U^(N+1)(B_x f_N-f_(N-1))
                              -z^(N+3)U^(N+2)f_N.       (FR1)
```

The previously selected f_0 is fixed. Finite value/first-r-derivative data
at r=0 specify each succeeding pre-front ODE; all its higher r jets are
then determined by that ODE. One cannot prescribe incompatible higher
r derivatives independently. The proof below does not require zero
higher data or, for n>=1, an alternating-sector restriction.

To retain independent source coefficients, the useful generalization is

```text
Q_N=sum_(n=0)^N z^(3+n) F_n(x,T/z),
M_(3+n) F_n=-B_x partial_x F_(n-1)+partial_x^2 F_(n-2),
R_N=LQ_N=z^(N+2)[B_x partial_x F_N-partial_x^2 F_(N-1)]
                                     -z^(N+3)partial_x^2 F_N.    (FR2)
```

Here F_n(x,0)=A_n(x), partial_r F_n(x,0)=V_n(x) are assigned finite
coefficient functions. Smoothness in x to the required finite orders
suffices locally; analytic x data certainly suffice. At finite N the
solution is a finite linear combination of derivatives of these initial
coefficient functions, with r-dependent profiles. Thus no convergence
of an x-derivative series is needed. All the following power statements
apply componentwise to FR2 as well as FR1.

## 2. A finite Fuchsian system, not just leading formal terms

Set t=1-r, h_n=t partial_t f_n, D_s=C-s(s-2)I and
G_n=-B_x f_(n-1)+f_(n-2). Direct substitution gives

```text
t partial_t f_n=h_n,
t partial_t h_n=
 [((2s-1)I+B_T-(2s-2)t I)/(2-t)] h_n
                 -[t/(2-t)]D_s f_n+[t/(2-t)]G_n,
s=3+n.                                                   (FR3)
```

Stack (f_n,h_n) for 0<=n<=N. This is a FINITE homogeneous linear system
tY'=A(t)Y with A analytic for |t|<2. The lower-level couplings in FR3
vanish at t=0. Its diagonal residue blocks are

```text
[[0,I],[0,H_s]],  H_s=((2s-1)I+B_T)/2.                   (FR4)
```

B_T is diagonalizable with eigenvalues -4,-2,0,2,4. Thus its indicial
roots in the full five-slot space are zero (multiplicity five) and

```text
n+1/2, n+3/2, n+5/2, n+7/2, n+9/2.                    (FR5)
```

The zero block is semisimple because H_s is invertible. In the original
alternating sectors the positive roots reduce to n+1/2,n+5/2,n+9/2
for even n and n+3/2,n+7/2 for odd n. All positive roots are half-integers;
there is no positive integer indicial root.

The regular-singular-system theorem gives local convergent logarithmic
series with analytic coefficient functions and finitely many log powers.
A directly relevant reference is Miličić, *Lectures on differential
equations in complex domains*, chapter II, sections 3 and 5, especially
Theorem 5.3 on convergence of formal logarithmic solutions
([University of Utah text](https://www.math.utah.edu/~milicic/Eprints/de.pdf)).
Its application here is to the finite explicitly displayed system FR3;
no theorem about convergence as N tends to infinity is used.

For FR2 one can either differentiate the coefficient functions finitely,
or stack the needed finite x derivatives of lower levels. In both cases
one again obtains a finite system of this same triangular form.

## 3. Every branch and logarithm obeys the lower-power bound

The indicial multiplier in the second-order equation is

```text
I_s(p)=p[2p I-(2s-1)I-B_T].                              (FR6)
```

Analytic forcing has a unique analytic solution for each chosen value
at t=0: the coefficient at t^k determines the next Taylor coefficient
through I_s(k+1), invertible for every integer k>=0. It creates no
integer-power logs. For nonanalytic forcing t^beta times a polynomial
in log|t|, a particular solution begins at p=beta+1. If I_s(p) is
singular, solving in polynomials of log|t| can increase their degree;
it never requires a smaller exponent. The homogeneous additions start
at the positive roots FR5 and their descendants have only nonnegative
integer shifts. Resonances between these roots may add logs, but cannot
lower their leading powers. Convergence follows from section 2.

Induction therefore gives, in the unrestricted five-slot problem,

```text
alpha_0=1/2,
alpha_n=min(n+1/2,alpha_(n-1)+1,alpha_(n-2)+1)
       =floor((n+1)/2)+1/2,                              (FR7)
```

where absent predecessor terms are omitted. In particular

```text
n:        0   1   2   3   4   5   6   7   8    9    10
alpha_n: 1/2 3/2 3/2 5/2 5/2 7/2 7/2 9/2 9/2 11/2 11/2.
```

This is a bound on ALL nonanalytic terms, not a computation of their
leading coefficient. Cancellations can improve the bound. On each side,
for a common analytic part a_n to be justified next and each fixed j,

```text
|partial_t^j(f_n-a_n)|
 <= C_j |t|^(alpha_n-j)(1+|log|t||)^K_N.                 (FR8)
```

The same estimate holds after any of the finitely required x derivatives
in FR2. K_N is finite, with no uniform-in-N assertion.

## 4. Distributional interface and matching of the analytic parts

Begin with the selected two-sided f_0. Suppose the lower profiles have
common analytic parts. Their forcing then has a common analytic part.
The analytic recurrence above provides a common particular analytic
solution, once the common front value is chosen. All the nonanalytic
pieces vanish at the front since alpha_n>0.

If an analytic part instead had jump J across r=1, the delta coefficient
in M_s f would be

```text
[(2s-1)I+B_T]J.                                        (FR9)
```

Indeed (1-r^2)delta'(r-1)=2delta(r-1), which must be included along
with the first-derivative coefficient. The determinant of this jump
matrix is (2n+1)(2n+3)(2n+5)(2n+7)(2n+9), strictly positive. The
forcing has no delta, so J=0. The analytic Taylor recurrence then forces
ALL analytic derivatives to match; there is no independent derivative
jump hidden by the vanishing principal coefficient.

The fractional pieces are interpreted as one-sided distributions
(t_+)^p log^k t and ((-t)_+)^p log^k(-t). Their differentiation identities
follow by analytic continuation in p from the ordinary integrable range,
and by p differentiation for the logs. Here p is a positive half-integer,
so there is no exceptional negative-integer pole generating an additional
point-supported term. In particular a p=1/2 second derivative must be
interpreted distributionally, not integrated as an ordinary function.
The indicial recurrence then proves M_s f=G on both sides with no new
front source. The analytic part is the single matched analytic function.

There is no missing purely point-supported homogeneous solution either.
For a putative highest term v delta^(k)(r-1), k>=0, its image has highest
coefficient [2k+2s+1+B_T]v times delta^(k+1). This matrix is invertible
for s>=3. Descending in k excludes every finite point-supported
combination. Thus the allowed freedom consists precisely of the one-sided
fractional homogeneous modes, whose powers already satisfy FR5.

This proves analytic matching and the two-sided FR8 bound by induction.
It also makes FR1 and FR2 exact distributional identities across the
front; no omitted characteristic delta belongs in their residuals.

## 5. Finite reflecting existence and uniqueness

The previous sections construct a real particular continuation with
matched analytic part and the already selected forcing. It continues by
ordinary ODE existence on every compact subinterval of r>1. All further
continuations differ by d one-sided homogeneous modes g_j of M_s, where
d=5 in the full space, d=3 in the even sector, and d=2 in the odd sector.

At infinity the homogeneous powers are

```text
m=s-1 +/- sqrt(1+C_j),  lambda=s-m,
A: lambda=0,2;  V: lambda=-1,3;
U: lambda=1-sqrt(5),1+sqrt(5).                           (FR10)
```

The system is regular singular there too: use (f,r f_r) and 1/r in
the finite triangular equations. Thus all solutions have power/log
expansions at infinity. For selected predecessors, their forcing has
largest growth at most r^(s-3) times finite logs. It therefore has only
fast forced radial tails; resonances can produce fast logs. The
homogeneous slow coefficients must still be extracted after their
coupled descendants have been separated, just as in frozen CA8/TA7.

Let L_- denote this inherited slow-trace vector, using its affine version
for a fixed inhomogeneous forcing, and let C_s=(L_- g_j)_j. Then

```text
f_n,ref=f_n,part+sum_j c_j g_j,
c=-C_s^(-1)L_-(f_n,part).                              (FR11)
```

To prove the inverse exists, suppose a homogeneous combination g has
zero slow traces. Put Y(T,z)=z^s theta(T-z)g(T/z). Section 4 proves its
homogeneous equation and zero initial data distributionally. Its Laplace
transform is

```text
Y_hat(p,z)=z^(s+1) integral_1^infinity exp(-pzr)g(r)dr,
p>0.                                                   (FR12)
```

The fast infinity powers are s-2,s-3,s-(1+sqrt(5)); all exceed -1
for s=3+n. They produce precisely the fast lower powers z^2,z^3,
z^(1+sqrt(5)), with permitted logarithmic descendants. More negative
subleading powers contribute fast terms or O(z^(s+1)) with logs, also
in the same form domain. The finite-r part is O(z^(s+1)). At the upper
radial end the support T>=z and the locally integrable front powers
give exponential decay after Laplace transformation. Therefore Y_hat
belongs to the complete radial form domain used by frozen T12--T13.

Those identities identify its homogeneous equation with the Euclidean
Fourier fiber, by the same fixed Wick similarity. The Euclidean form gap
forces Y_hat=0, and Laplace injectivity gives g=0. Hence C_s is injective
and, being square, invertible. This proves both existence and uniqueness
of FR11 at each finite level. It extends the frozen
[corner selection proof](holographic_bulk_corner_evolution_action_review_20261026.md)
and [first-descendant selection](holographic_bulk_tangential_corner_action_review_20261026.md),
using the same
[reflecting-domain T12--T13](holographic_bulk_reflecting_tensor_domain_review_20261025.md).

Only homogeneous differences use the form-gap uniqueness argument.
The inhomogeneous coefficient profiles are not assigned an unrelated
free scalar boundary condition. Uncut polynomial radial model data need
not have global finite energy; an upper radial localization outside the
causal past of the observation supplies the same local interpretation
as in the frozen model. This finite coefficient existence theorem is
not existence of the complete physical cap in the desired norm.

## 6. Sobolev consequence for the exact residual

For p>0, a cut-off one-sided |t|^p log^k|t| with smooth tangential
coefficients belongs locally to H^b whenever b<p+1/2. One direct proof
uses a smooth dyadic partition near t=0: the annulus |t|~2^-j has H^b
norm bounded by C(1+j)^k 2^-j(p+1/2-b), and the resulting sum converges
strictly below the stated threshold. The same scaling proof applies to
FR8 with its finite log bound and differentiated estimates.

Since alpha_9=alpha_10=11/2, both terms of R_10 in FR2, and both terms
of the original residual FR1, are H^b_loc across r=1 for every b<6.
This proves in particular

```text
R_10 in H^(5+sigma)_loc across {T=z>0},
0<sigma<sqrt(5)-2.                                    (FR13)
```

Smooth multiplication by the z powers and the change of coordinates
(T,z,x) to (1-T/z,z,x) preserve this local statement where z>0. It holds
in spacetime and on fixed positive-time spatial slices. There is no
implicit uniform constant as T,z approach zero: the parent's scaling
estimate is needed there. Boundary repairs supported at r>=2 do not
change FR13. The same elementary estimate gives no such guarantee for
N=9, because f_8 in its residual can start at 9/2; no assertion that N=9
actually fails after all slot cancellations is intended.

## 7. Independent higher source jets and the actual scope

Changing the finite initial data at level j while fixing earlier levels
adds a homogeneous solution starting no earlier than j+1/2. Its propagated
contribution at level n>=j has power at least

```text
j+1/2+ceil((n-j)/2).                                  (FR14)
```

This follows from the same two-step induction. In particular a new
level-two coefficient contributes no earlier than 13/2 to f_9 or f_10,
so arbitrary compatible higher data cannot spoil FR13. They need not be
proportional to derivatives of the original U. Nor is their analytic
part itself singular across the front.

For FR2 the initial tensor data are exactly

```text
Q_N|0=sum_n z^(3+n) A_n(x),
partial_T Q_N|0=sum_n z^(2+n) V_n(x).                  (FR15)
```

Thus A_n with n>=2 begins at z^5, while V_2 begins at z^4. In particular
the actual independent mixed velocity -u_yy(0,x) z^4/2 is represented
by the V_T slot of V_2, with any separately retained families kept
separate. It is not identified with U'' or erased by setting higher
profile derivatives to zero. The frozen source/Ward calculation TA10
shows why this distinction matters.

The order-five trace bilinear B is outside this five-slot tracefree
hierarchy; so are the independently retained a,c,gamma families unless
explicitly decomposed and included. Their own residuals and initial
remainders remain separate obligations. FR14 addresses finite integer
levels in FR2, not every possible fractional radial family. Compatibility
of selected actual jets with the original Ward root must be checked
using those full families; reflecting selection does not supply missing
source data. No source, preparation term, contact Z, normalization or
physical action face has been changed.

## 8. Parent review and verification receipt

Read the full [parent argument](holographic_bulk_forced_parametrix_argument_20261026.md),
including the clarified matrix derivative in FP1 and positive-order joint
spectral dilation in FP7, at SHA256

```text
1b25c24384907e5a5e9699d695e9d9d55e424c9a32b5c3f043cba9256ebaf500
```

No scope correction is required for that version. FP5 is an estimate on
the completion of the SAME compatible tensor-injection core, with the
induced scalar contacts retained. Its density step for concrete profiles
requires both the strict boundary margin and the proved front regularity;
a weighted component L2 bound alone would not suffice. FR13 supplies the
front condition. Sections 4--5 supply finite selected-profile existence
and analytic matching. The parent correctly keeps the actual-source
assembly and compact physical interaction outside its conclusion.
The strongest injection rows agree with frozen FM12; their full algebra
and corner scaling are the parent's responsibility, not a second complete
independent symbolic audit here.

The parent's proposed additional L6 consequence is also valid for the
selected finite family, provided its coefficient functions have the stated
finite spatial norms and the boundary repair preserves the common reflecting
realization. At infinity f_n grows at most r^(n+1) times finite logs, so
z^(3+n)f_n(T/z) is bounded by z^2 T^(n+1) times those logs for z<T.
At the front the profiles are bounded, and for T<z they are analytic on
fixed pre-front subintervals. These bounds give local L6(z^-3 dT dx dz)
on a finite wedge, including T=z=0. For a repair T^b rho^m times logs,
with rho=z/T<1/2, its sixth-power integral is bounded by a finite sum of
integrals of T^(6b-2)rho^(6m-3) times logs. The stated b=N+4+j and m>=3
have strict integrability margins in both variables.

Accordingly, once the boundary review proves the remaining residual
hypotheses, Q_app-Duhamel(LQ_app) solves the homogeneous tensor equation
with exactly Q_app's selected-family initial values and velocities. The
Duhamel term has zero tensor Cauchy data; its scalar contacts are induced,
not reset independently. The common reflecting realization and uniqueness
identify this with the selected-family evolution. Its TD8 tail is then
controlled by the admitted L6 tail pairing for Q_app and parent FP5 for
the error. This is a conditional consequence for that initial family;
it does not silently absorb the missing a,c,gamma or trace/source families.

A small exact symbolic calculation checked the full five-slot indicial
and analytic-jump determinants, and the finite recursion FR7/FR14 through
N=10. No old tests, numerical ODE, new source campaign, scripts or nested
agents were used. Frozen files were read only.

Operational: direct guards at 13:19:31, 13:20:45, 13:21:53, 13:22:41,
13:24:22 and 13:25:55 reported 42%,42%,42%,42%,41%,41%; the 13:28:39
guard reported 41%. Own 45-second watcher session 26977 was confirmed
live and inspected. The 13:25:55 to 13:28:39 and 13:28:39 to 13:31:59 direct-check intervals
exceeded the two-minute requirement despite the live watcher; this is
not represented as full cadence compliance. The 13:31:59 guard reported
41%; final guard at 13:32:54 and watcher reading at 13:32:44 reported
40%, above the stop threshold. The proof and review receipt were saved
before the 13:34 deadline. Watcher shutdown is recorded below.

Own watcher session 26977 was stopped at 13:33:48 UTC; exit 130
confirmed the interrupt. Its last reading at 13:33:31 reported 40%.
Markdown fences balance and all local links resolve. No research agent
was launched, and only this assigned review file was written.
