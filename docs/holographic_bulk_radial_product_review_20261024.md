# Independent review of radial kernel product integration

2026-10-24. **Accept the proposed formula and the frozen implementation for
the stated finite-window, saved-stress diagnostic. No unresolved mathematical
or code defect was found in the audited rule or its real-tensor contraction.**
The exact scalar matrix is strictly positive definite. The moment and boundary
reuse are correct. Neither this positivity nor agreement of orders8/12
certifies the physical continuum response or an entropy observable.

This review owns only this document. Read-only inputs were the
[mean quadrature review](holographic_bulk_mean_quadrature_review_20261024.md),
[symmetric form](holographic_bulk_radial_symmetric_form_20261024.md), frozen
[rectangular script](../scripts/holographic_bulk_mean_rectangular.py),
[product script](../scripts/holographic_bulk_radial_product.py), frozen
[product protocol](holographic_bulk_radial_product_protocol_20261024.md),
[controls report](../data/derived/holographic-bulk-radial-product-controls-v1/report.json)
and completed
[product report](../data/derived/holographic-bulk-radial-product-window-v1/report.json).
The four source/script/protocol hashes in the controls report were independently
verified. Small matrix and synthetic tensor checks used one numerical thread,
disabled bytecode writing, and wrote no artifacts. No field computation,
multicore work, production rerun, or frozen-file change was performed.

**Exact target and matrix.** Let the positive-length panels partition [0,Z].
Extend each real cardinal polynomial ell_i by zero off its own panel, calling
the resulting function phi_i. For windowed tensors A=chi T_minus and
B=chi T_plus, let p=I_n A and q=I_n B denote their panelwise interpolants.
Different panel orders are allowed in the formulas below. With conjugation
on the first tensor, define

```text
P A = I tr(A)-A,
R(A,B) = -kappa integral_0^Z dz dt K(z,t) <A(z),P B(t)>_X,
K(z,t) = min(z,t)/max(z,t),
M_ij = integral_0^Z dz dt phi_i(z) K(z,t) phi_j(t),
R(p,q) = -kappa sum_ij M_ij <A_i,P B_j>_X.                 (1)
```

The spatial inner product is Frobenius, including twice the xy component.
It can instead be the fixed spatial grid inner product with measure hx hy;
that version describes the actual postprocessor. M already contains **both**
radial integration measures. There are no extra w_i or w_j in (1).

On a single panel [a,b], set F_i(t)=integral_a^t z ell_i(z) dz. Splitting
the square into its two triangles gives exactly

```text
M_ij = integral_a^b [ell_j(t) F_i(t)+ell_i(t) F_j(t)]/t dt. (2)
```

The diagonal has zero two-dimensional measure. There is no extra half,
no diagonal point mass, and no subtraction of a nodal diagonal term.
For i on a lower panel and j on a higher panel,

```text
M_ij = alpha_i beta_j,
alpha_i = integral_lower z ell_i(z) dz = w_i z_i,
beta_j  = integral_higher ell_j(t)/t dt,
M_ji = M_ij.                                              (3)
```

In general beta_j is **not** w_j/z_j. Thus a correction restricted to
same-panel blocks would not implement the full product rule. The actual
script correctly constructs the off-panel reciprocal moments as well.

For a=0, F_i is divisible by t^2, so F_i/t is a polynomial of degree at
most n and the integrand in (2) has degree at most 2n-1. An n-point
Gauss rule already integrates this first-panel expression exactly in exact
arithmetic. There is no endpoint singularity to regularize. However, the
first-panel interpolant need not satisfy p(0)=0, even when A(z)=O(z).
Its standalone integral p(t)/t can therefore diverge. The first panel is
never the higher disjoint panel, and the script correctly sets its unused
reciprocal moment to None. Do not reconstruct R2 from that interpolant or
claim the interpolated tensor is itself a new globally admissible conserved
source. Equation (1) and its finite moment remain well defined.

**Strict scalar positivity and the norm bound.** For any complex scalar
f in L2(0,Z), put H_f(s)=integral_0^s t f(t) dt. The identity

```text
K(z,t) = z t/Z^2
         + 2 z t integral_0^Z 1_{z<=s} 1_{t<=s} ds/s^3
```

implies

```text
integral dz dt conjugate(f(z)) K(z,t) f(t)
 = |H_f(Z)|^2/Z^2 + 2 integral_0^Z |H_f(s)|^2 ds/s^3.     (4)
```

The endpoint is harmless: |H_f(s)|^2 <= (s^3/3) integral_0^s |f|^2.
If (4) is zero, H_f is zero almost everywhere and hence everywhere by
continuity, and H_f'(s)=s f(s) forces f=0 almost everywhere. A nonzero
nodal coefficient vector defines a nonzero piecewise polynomial. Therefore
M is real symmetric and **strictly positive definite**, also as a Hermitian
matrix on complex coefficients. Cardinal functions can change sign; this
argument does not require entrywise positivity.

This is a scalar statement. P has eigenvalue +1 on the trace part and -1
on traceless tensors. For a normalized trace tensor S, R(fS,fS) is
-kappa times (4); for a normalized traceless S it is +kappa times (4),
when kappa>0. Neither the tensor radial pairing nor a reflected cross
pairing has a scalar positivity conclusion. The conformal boundary term
does not acquire an entropy positivity theorem from M.

The proposed Schur bound is correct for measure dz:

```text
r(z) = integral_0^Z K(z,t) dt = z/2+z log(Z/z),
max r(z) = Z exp(-1/2), attained at z=Z exp(-1/2),
||K||_(L2(dz)->L2(dz)) <= C_Z := Z exp(-1/2).              (5)
```

Use r(0)=0 by continuity. This is an upper bound, not an assertion of the
exact operator norm. The logarithmic-coordinate convolution uses a different
measure; its unweighted norm must not be substituted for (5).

There is a useful discrete consequence. Let W=diag(w_i). Gauss exactness
for products of degree n-1 polynomials gives

```text
integral_0^Z |sum_i c_i phi_i(z)|^2 dz = c* W c,
0 < W^(-1/2) M W^(-1/2) <= C_Z I.                         (6)
```

Thus eigenvalue checks should preferably use this mass scaling. Strict
positivity gives no order-independent lower eigenvalue bound. An approximate
matrix passing a loose PSD gate is evidence, not a proof of construction
accuracy; merely symmetrizing a matrix does not establish either property.

**Construction quadrature is a separate, controllable error.** The code
builds cardinal functions in a Legendre basis using discrete orthogonality,
then forms the exact polynomial antiderivative in the mapped coordinate.
The factor half=(b-a)/2 in the primitive correctly converts dx to dz.
Its `triangular + triangular.T` is (2), and its lower/higher outer products
are (3). Orders32/48 exceed the polynomial degree requirement for n=8/12.
Only positive panels retain a rational remainder in the outer integral.

An exact correction identity makes that remainder explicit. Define

```text
c_i = ell_i(0),
H_i(t) = integral_0^t z ell_i(z) dz,  F_i(t)=H_i(t)-H_i(a),
L = log(b/a),  L_m = sum_k v_k/u_k,
delta_m = L-L_m,
```

where u_k,v_k are an m-point Gauss rule on [a,b], a>0. Polynomial
division of ell_i(t)/t and of (ell_j F_i+ell_i F_j)/t gives, for m>=n,

```text
beta_i = sum_k v_k ell_i(u_k)/u_k + c_i delta_m,
M_ij = sum_k v_k [ell_j(u_k)F_i(u_k)+ell_i(u_k)F_j(u_k)]/u_k
       - [c_j H_i(a)+c_i H_j(a)] delta_m.                 (7)
```

In particular, with m=n the reciprocal moment is
beta_i=w_i/z_i+c_i[log(b/a)-sum_k w_k/z_k]. These identities are analytic
controls, not a request to change the frozen implementation. Evaluation of
ell_i(0) far outside a positive panel and subtraction of large polynomial
terms can be ill conditioned in double precision; the code's local
Legendre evaluation avoids that particular global-monomial strategy.

The Gaussian quadrature remainder gives the explicit bound

```text
0 < delta_m <= ((b-a)/a)^(2m+1) (m!)^4
                         / [(2m+1) ((2m)!)^2].            (8)
```

This follows from the usual remainder coefficient
h^(2m+1)(m!)^4/[(2m+1)((2m)!)^3] and
(d/dt)^(2m)(1/t)=(2m)!/t^(2m+1). The underlying Gaussian exactness and
remainder normalization agree with [NIST DLMF §3.5(v)](https://dlmf.nist.gov/3.5#v).
Equations (7)-(8), rather than the difference of two quadrature orders,
bound exact-arithmetic construction error.

For example, form an entrywise error envelope E: its same-panel entries
are (|c_j H_i(a)|+|c_i H_j(a)|) times the right side of (8), and its
lower/higher entries are |alpha_i c_j| times that higher-panel bound.
The first-panel self error is zero. Then

```text
||W^(-1/2) Delta_M_quadrature W^(-1/2)||_2
 <= [sum_ij E_ij^2/(w_i w_j)]^(1/2).                     (9)
```

Evaluation of this conservative formula on the specified panels, using
70-digit arithmetic, gives the following rounded values. They concern
ideal Gauss nodes and exact polynomial arithmetic, excluding floating-point
error in the actual construction; the decimal evaluations are not interval
enclosures.

| Interpolation n | Construction m=32 | Construction m=48 |
| --- | ---: | ---: |
| 8 | 1.987e-21 | 4.659e-35 |
| 12 | 1.380e-16 | 3.234e-30 |

The double-precision construction error must still be measured or bounded
separately. For any approximate matrix M_tilde, define
epsilon_M=||W^(-1/2)(M_tilde-M)W^(-1/2)||_2. For tensor samples,

```text
|R_Mtilde(p,q)-R_M(p,q)| <= |kappa| epsilon_M N_A N_B,
N_A^2 = sum_i w_i ||A_i||_X,F^2 = ||p||_L2(z,X;F)^2,     (10)
N_B^2 = sum_i w_i ||B_i||_X,F^2 = ||q||_L2(z,X;F)^2.
```

These sample norms are exactly the interpolant norms in exact arithmetic,
so (10) can be used without new radial field evaluations. A relative
Frobenius difference between matrices is not itself epsilon_M, nor is it
a relative error bound on a cancellation-sensitive completed response.

**Interpolation error for windowed Frobenius tensors.** Here use either
H=L2(R2; symmetric tensors with Frobenius norm), or its fixed spatial-grid
version. Let e_A=||A-p||_L2(0,Z;H), e_B=||B-q||_L2(0,Z;H). Since P is
an isometry, (5) gives the directly usable estimate

```text
|R(A,B)-R(p,q)|
 <= |kappa| C_Z [e_A N_B + N_A e_B + e_A e_B].            (11)
```

For reflected legs on this symmetric window, N_A=N_B and e_A=e_B, so
the bracket reduces to 2 N_A e_A+e_A^2. This bound does not presume the
sign of the contraction.

A concrete conditional bound for e_A is available panel by panel. Let
h=b-a, let n be that panel's interpolation order, and assume a bounded
nth radial derivative in H on the panel, with
D_A,n=sup_z ||partial_z^n A(z)||_H. The Hilbert-valued divided-difference
remainder and the monic Legendre polynomial give

```text
omega_n(z) = product_i(z-z_i)
           = h^n/binom(2n,n) P_n((2z-a-b)/h),
||A(z)-I_n A(z)||_H <= D_A,n |omega_n(z)|/n!,
integral_a^b |omega_n(z)|^2 dz
           = h^(2n+1)/[(2n+1) binom(2n,n)^2],
e_A^2 <= sum_panels D_A,n^2 h^(2n+1)
                    /[(n!)^2 (2n+1) binom(2n,n)^2].      (12)
```

The norm inequality remains valid for complex tensors; it does not require
a common point at which every component attains its scalar remainder.
If only r<=n derivatives are controlled, midpoint Taylor approximation
and the Lebesgue constant Lambda_n of the Gauss cardinal functions give
the weaker but explicit alternative

```text
e_A,panel <= sqrt(h) (1+Lambda_n) D_A,r (h/2)^r/r!.        (13)
```

Neither high derivatives nor their constants were measured by the frozen
controls. A=O(z) alone supplies no bound of order n. The panel splits at
the radial-profile joins .2 and .4 help, but do not by themselves prove
the needed one-sided derivative bounds. The original profile's finite
global regularity must not be replaced by an assumption of global
analyticity. Equations (12)-(13) specify what remains needed for a
numerical interpolation certificate; two-order agreement does not supply it.

Field/source errors at nodes are distinct from (12). If saved samples
differ from true samples by eta_i, their interpolants differ by exactly
[sum_i w_i ||eta_i||_H^2]^(1/2) in radial L2 norm. This quantity can be
added to the interpolation bound before applying (11), provided the
nodal errors themselves have been bounded. Interpolating saved stress is
not the same operation as interpolating scalar legs and rebuilding stress.

**Moments and boundary reuse.** The claimed identity is exact for every
n>=1, since z ell_i has degree n<=2n-1:

```text
Q[p] = kappa integral_0^Z z P p(z) dz
     = kappa sum_i w_i z_i P A_i.                         (14)
```

P, the fixed spatial mask, and spatial reflection commute with radial
interpolation. The saved rectangular arrays are unwindowed stresses;
`process()` multiplies by the same mask once, and its two-leg pairing
therefore contains chi^2. Reusing the original boundary output evaluates
the same discrete Fourier functional of the same finite moment (14).
It is appropriate to copy that output instead of introducing a second
moment formation with slightly different floating-point summation.

Equation (14) does **not** assert Q[p]=Q[A] for the unknown continuous
field. For the continuum conformal boundary form,

```text
C(U,V) = (1/(2kappa)) integral d2p/(2pi)^2
                     p^2 conjugate(Pi:Uhat) (Pi:Vhat),
Pi_ij = delta_ij-p_i p_j/p^2,
|C(U,V)| <= ||grad U||_2 ||grad V||_2/(2|kappa|).
```

Writing d_A=||grad Q[p]||_2, eta_A=||grad(Q[A]-Q[p])||_2, and likewise
for B, the boundary interpolation error is bounded by

```text
E_C <= (eta_A d_B+d_A eta_B+eta_A eta_B)/(2|kappa|),
eta_A <= |kappa| sqrt(Z^3/3)
                  ||grad_X(A-p)||_L2(z,X;F).              (15)
```

Apply (12) or (13) to grad_X A when their hypotheses hold. If the
available error is in the unwindowed stress T, then
grad(chi delta_T)=chi grad(delta_T)+(grad chi)delta_T;
both terms are required. Spatial projection still acts on the transform
of the masked Q; it does not commute through the mask. Norms on the fixed
spatial grid certify that discrete spatial functional only. Plane
quadrature and the continuum boundary Fourier approximation remain
separate errors.

**Audit of P and reflection in the actual code.** In packed order
(xx,xy,yy), reflection by D=diag(1,-1) gives

```text
reflect(A)(x,y) = [Axx,-Axy,Ayy](x,-y),
P reflect(A)(x,y) = [Ayy,Axy,Axx](x,-y),
conjugate(A):P reflect(A)
 = conjugate(Axx) Ayy_ref + 2 conjugate(Axy) Axy_ref
   + conjugate(Ayy) Axx_ref.                              (16)
```

Thus `PB=A[:,[2,1,0],:,::-1]`, the component weights [1,2,1], the
single hx hy factor, and the leading -kappa are correct. The actual saved
stress is real, so the code's unconjugated `einsum` is correct on its stated
domain. A future extension to complex stress would require conjugating
the first leg; this is not a defect in the real-source implementation.
The radial mask is even in y, so its placement is consistent with (16).
There is no missing opposite-cap factor two or half.

**Independent analytic and adversarial controls.** These distinguish
correct kernel integration from small changes between selected orders.

For monomials represented by the interpolants, direct triangle integration
gives

```text
J_rs(0,Z) = Z^(r+s+2)/(r+s+2) [1/(r+2)+1/(s+2)],
J_00=Z^2/2,  J_01=5 Z^3/18,  J_11=Z^4/6.                 (17)
```

The r,s<=n-1 restriction matters. The script's five tested pairs satisfy
it for both orders. A one-node rule on [0,Z] illustrates the kernel issue
without any interpolation error: for the constant interpolant product
integration gives Z^2/2, whereas w^2 K(z_1,z_1)=Z^2. Diagonal nodal
sampling is not an exact integral even of that constant interpolant.

A positive-panel logarithm control is

```text
J_00(a,b) = (b^2-a^2)/2-a^2 log(b/a),
J_00([a,b],[c,d]) = (b^2-a^2) log(d/c)/2,  b<=c.          (18)
```

The second expression is for one oriented off-panel block, not both
transposed blocks. The first tends to b^2/2 as a tends to zero.

For a full independent matrix comparison, write each cardinal polynomial
as sum_r c_ir z^r at 70-digit precision. Its same-panel monomial integral is

```text
J_rs(a,b) = [1/(r+2)+1/(s+2)] H_(r+s+1)
           -a^(r+2) H_(s-1)/(r+2)-a^(s+2) H_(r-1)/(s+2),
H_k = (b^(k+1)-a^(k+1))/(k+1), k!=-1;
H_-1 = log(b/a), a>0.                                    (19)
```

At a=0 omit the two zero-coefficient terms before forming H_-1. Contracting
(19) with the cardinal coefficients and using exact polynomial/log moments
off panel checks every matrix entry, including combinations invisible to
the five global monomial tests. The independent reference used high-precision
Gauss nodes at the stated decimal panel endpoints; comparisons also include
double-precision node and arithmetic differences.

| Quantity | n=8 | n=12 |
| --- | ---: | ---: |
| Relative Frobenius difference from exact-integral reference | 1.473e-14 | 2.036e-14 |
| Maximum absolute entry difference | 1.062e-15 | 7.599e-16 |
| Mass-scaled difference operator norm | 3.234e-14 | 4.959e-14 |
| Smallest mass-scaled eigenvalue | 3.861e-5 | 9.201e-6 |
| Largest mass-scaled eigenvalue | 2.179543930444126 | 2.179543930444127 |

Both maxima are below C_4=2.426122638850534. These are independent
numerical checks, not interval-certified floating-point error bounds.
They support arithmetic error near the observed floor, rather than a
material outer-quadrature error at order48.

For the smooth control f=z exp(-a z), g=z exp(-b z), define

```text
E2(c,Z) = 2/c^3 [1-exp(-cZ)(1+cZ+(cZ)^2/2)],
J(f,g) = (1/a+1/b) E2(a+b,Z)
         -exp(-bZ) E2(a,Z)/b-exp(-aZ) E2(b,Z)/a.           (20)
```

This follows by reversing the integration order on each triangle. At
a=1.3,b=.7,Z=4 it is
0.4582869626484303577763007638526541906310315700196.
It independently confirms the script's adaptive reference and its product
errors 1.938e-15 and 4.846e-16. The adaptive tolerance alone would not
have certified those particular last digits. The sampled-rule discrepancies
for this control are about .001356 and .0006272, respectively.

For an adversarial tensor sign control, take a real scalar f(z), a spatial
profile u with u(x,-y)=sigma u(x,y), sigma=+1 or -1, and a normalized
constant tensor S. Let E_f be (4). With B=reflect(A), A=f u S, the
radial answers are

```text
S=I/sqrt(2):                    -kappa sigma E_f ||u||^2,
S=diag(1,-1)/sqrt(2):            +kappa sigma E_f ||u||^2,
S=[[0,1],[1,0]]/sqrt(2):         -kappa sigma E_f ||u||^2.  (21)
```

The shear case tests both sign reversals and the Frobenius factor two;
odd u reverses all three answers. An additional tiny random real-tensor
check compared the script's packed expression against explicit full 2x2
matrices, applying D A(x,-y) D and then P. For seeds20261024+n and a
3x5 spatial grid the relative differences were zero at n=8 and
2.111e-15 at n=12. No actual stress array was evaluated in these checks.

There is also an exact counterexample to interpreting order agreement as
an interpolation certificate. Choose two nonzero nonnegative smooth bumps
g_1,g_2 supported inside one panel, vanishing at the union of its n8 and
n12 nodes; multiplying arbitrary disjoint interior bumps by the square
of that union's nodal polynomial constructs them. Put

```text
f = g_1 - c g_2,
c = integral z g_1(z) dz / integral z g_2(z) dz.
```

Both saved nodal arrays of f are zero, its exact first moment is zero,
but f is nonzero and (4) is strictly positive. Scaling f makes that
radial self-pairing arbitrarily large while both interpolants and the
boundary moment remain unchanged. The bumps vanish near z=0, so they
also respect the elementary O(z) endpoint bound. This is a counterexample
for generic smooth tensors, not a claim that the fixed physical source
family realizes arbitrary bumps. It shows precisely why source-specific
derivative or approximation estimates are still needed.

**Completed results and their scope.** The controls report passes all
seven gates; its maximum tested monomial discrepancy is 3.968e-15 and
its maximum 32/48 construction difference is 2.339e-14. The completed
postprocessing report passes its three gates. With boundary padding64,

| Scalar period | Product sum n=8 | Product sum n=12 | n12 minus n8 |
| --- | ---: | ---: | ---: |
| 32 | -1.371345990634942e-6 | -1.371345989762266e-6 | 8.72676e-16 |
| 48 | -1.377232680939017e-6 | -1.377232680063744e-6 | 8.75273e-16 |

The corresponding original order differences were -3.22730e-9 and
-3.21218e-9. This strongly supports the radial kernel quadrature diagnosis
for these saved data. The improvement is not a measured continuum error.
Even here the radial pieces separately differ by approximately -1.55e-15
and -1.53e-15, while boundary changes are approximately +2.42e-15 and
+2.40e-15: the completed differences include cancellation.

At scalar period48, n=12, padding64 the pieces are

```text
radial     =  6.005481020718103e-6,
boundary   = -7.382713700781848e-6,
completed  = -1.3772326800637444e-6.
```

The scalar-period32/48 completed discrepancy remains 5.88669e-9, or
0.42743% by the report's relative convention. For this L48,n12 case,
boundary padding32 to64 changes the sum by about 1.336e-13; padding48
to64 changes it by about 1.925e-14. These boundary-padding probes do
not control the scalar-field period discrepancy. The parent additionally
reports that its terminal inward-window comparisons change the answer by
about 6.5e-7 when Z is reduced from4 to3.2. That result was communicated
by the parent, not independently recomputed here. It further rules out
treating the small radial-order discrepancy as global convergence.

**Error ledger and final disposition.** A consistent telescoping comparison
to the original finite-window continuum target keeps separate terms for
matrix construction quadrature, matrix arithmetic, interpolation of the
chosen stress, field/source approximation, spatial quadrature, and the
boundary Fourier approximation. Equations (9)-(10) handle matrix error;
(11)-(15) handle field/interpolation changes in both radial and boundary
pieces. Do not count the induced Q error twice. Field/source error includes
center quadrature, radial-kernel and cap-transform quadrature, Fourier
band truncation, images/sampling, and arithmetic in producing stress.
All-mode retention removes rank truncation only. The limits removing the
radial and spatial windows are additional comparisons, with mixed retained/
omitted radial regions and derivatives of the spatial mask included as in
the earlier mean-quadrature review. Inward-window shifts are sensitivity
measurements, not tail bounds. None of these deterministic errors should
be combined as independent statistical variances.

The physical entropy ledger is a different issue, not a further Gaussian
quadrature remainder. This result remains the raw original opposite-cap
mean, with its stated coefficient one and conformal boundary completion.
It does not supply the selected modular cap/fold placement, the full
same-cap mean and crossed contributions, QES surface terms, C2/contact
completion, or the remaining preparation/quantum entropy pieces. No
global periodic H3 source or altered regulator is justified by the rule.

The bounded review therefore accepts the frozen product integrator and
its reported finite diagnostic. No code correction is requested. The
necessary qualifications are mathematical scope: scalar SPD does not
imply tensor positivity; the first-panel reciprocal moment must stay
unused; unchanged discrete moments do not prove exact continuum moments;
and two radial orders do not bound interpolation, field, window, or
missing physical contributions. Only this review file was written.
