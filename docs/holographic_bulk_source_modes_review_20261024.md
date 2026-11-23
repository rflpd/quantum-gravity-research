**Bounded analytic source-mode compression review — 2026-10-24**

Accept the proposed continuous L2 Gram, with the Gaussian normalization
and variance stated below, and the complete positive source-mode
decomposition. A truncated decomposition is a different quadratic source.
Its L2 eigenvalue tail does not by itself certify source derivatives or
the regulated response. A sufficient certificate is a discarded-subspace
H6 trace together with a spatially weighted L2 trace controlling L1.
No useful numerical truncation certificate or compression rank is
established by this review.

This review fixes the parent's finite original positive ket quadrature,
heat width ell=.16, cap and radial preparation prescription. It compares
representations of that finite source, not the quadrature with a continuous
center integral. Inputs checked directly are
[the original source grid](../scripts/holographic_bulk_metric.py),
[cap_filter](../scripts/holographic_bulk_heat_preparation.py),
[the continuous cap transform](../scripts/holographic_bulk_continuum_collar.py),
and [the exact external source](../scripts/holographic_bulk_continuum_preparation.py).
The response assumptions are those of the
[regulated-coincidence review](holographic_bulk_regulated_coincidence_review_20261024.md)
and [Gaussian-ledger review](holographic_bulk_regulated_gaussian_ledger_review_20261024.md).
The earlier [compression feasibility review](holographic_bulk_source_compression_feasibility_20261015.md)
supplies relevant cap-separation and finite-feature cautions.

Write a=GAP=float(tanh(.25)), chi_-(y)=cap_filter(y,-1), and
chi_+(y)=chi_-(-y). In the lower transition, t=(-y-a/2)/(a/2) and
chi_-=expit(1/(1-t)-1/t). Thus chi_- is one for y<=-a, zero for
y>=-a/2, and smooth and flat at both joins. The ket centers satisfy
b_y<=-a. Retain the original J_b>0 without unit-mass renormalization;
an exactly zero weight can simply be omitted. Define

```text
H_ell(X-b) = exp(-|X-b|^2/(2 ell^2))/(2 pi ell^2),
f_b(X) = chi_-(y) H_ell(X-b),       u_b = sqrt(J_b) f_b.
```

For m=(b+c)/2, completing the square gives

```text
H_ell(X-b) H_ell(X-c)
 = exp(-|b-c|^2/(4 ell^2))/(4 pi ell^2)
     * exp(-|X-m|^2/ell^2)/(pi ell^2).
```

The last factor is a normalized two-dimensional Gaussian of covariance
(ell^2/2)I. Integrating x therefore proves exactly

```text
G_bc = <u_b,u_c>_L2(R2)
     = sqrt(J_b J_c) exp(-|b-c|^2/(4 ell^2))/(4 pi ell^2)
         * F_-(m_y),
F_-(m) = E[chi_-(Y)^2],       Y ~ Normal(m,ell^2/2).
```

In particular the candidate's denominator 4 pi ell^2, separation
exponent 1/(4 ell^2), and variance ell^2/2 are all correct. The cap is
squared inside the expectation: neither E[chi_-] nor (E[chi_-])^2
is the Gram factor. Nor is the Gaussian variance ell^2. The diagonal
is J_b F_-(b_y)/(4 pi ell^2), and the uncapped value of
||H_ell||_2^2 is 1/(4 pi ell^2).

With sigma=ell/sqrt(2) and rho_m(y)=exp(-(y-m)^2/ell^2)/(sqrt(pi)ell),
the original cap has the following exact half-line/transition split:

```text
F_-(m) = Phi((-a-m)/sigma)
           + integral_{-a}^{-a/2} chi_-(y)^2 rho_m(y) dy
       = erfc((a+m)/ell)/2 + the same transition integral.

F_+(m) = Phi((m-a)/sigma)
           + integral_{a/2}^{a} chi_+(y)^2 rho_m(y) dy
       = F_-(-m).
```

Here Phi is the standard normal CDF. The analytic half-line terminates
at -a for the ket, not -a/2 or zero. For a Legendre rule (t_j,w_j) on
[-1,1], the ket transition uses y_j=-a+(t_j+1)a/4 and weights aw_j/4.
Its integrand contains the original cap_filter squared. This is the same
split geometry as cap_transform, with the new product Gaussian and cap
square; reusing its unsquared cap integral would be incorrect. The
displayed integral is exact; any finite transition quadrature still has
an approximation error. There is no x cutoff or Fourier quadrature in
this continuous Gram formula.

The cap supplies useful normalization checks:

```text
Phi((-a-m)/sigma) <= F_-(m) <= Phi((-a/2-m)/sigma) <= 1.
For ket-pair midpoints m<=-a:              1/2 <= F_-(m) <= 1.
```

These scalar inequalities imply entrywise bounds between one half and
one times the uncapped positive Gram entries. They do not justify the
matrix inequality G >= G_free/2: signed linear combinations require
quadratic-form control, not entrywise bounds. Valid matrix inequalities
are G_{y<=-a} <= G <= G_{y<=-a/2} <= G_free in the positive-semidefinite
order, where each matrix integrates the same uncapped weighted dictionary
over the indicated region. In particular G<=G_free is valid. The
corresponding upper-cap CDF bounds have (m-a) and (m-a/2) as numerators.

This G is the ket block only. A reflected bra with identical original
weights supplies another identical block, not an extra factor two in
each ket entry. Its cross-cap L2 block is exactly zero because the masks
have disjoint support. Thus the combined Gram is diag(G,G), after paired
indexing, and its trace is twice the ket trace. Cross-cap propagated
covariances need not vanish. A general different-cap overlap uses the
product of the two masks, not the same-cap square above.

For the exact real symmetric Gram choose a real orthogonal matrix V with

```text
G = V diag(lambda_n) V^T,       lambda_n >= 0,
g_n = sum_b V_bn u_b = sum_b sqrt(J_b) V_bn f_b.

<g_n,g_m>_L2 = lambda_n delta_nm,
sum_b J_b f_b(X) f_b(Y) = sum_n g_n(X) g_n(Y).
```

The second identity follows from VV^T=I, independently of the choice
of Gram used to select V. It holds at unequal X,Y and implies, for any
common linear prepared operator O at each fixed metric,

```text
sum_b J_b O(f_b)^2 = sum_n O(g_n)^2.
```

The g_n already carry their square-root source weights and have squared
L2 norm lambda_n. They are generally signed functions, while their
squares give a positive quadratic form. If orthonormal spatial modes
e_n=g_n/sqrt(lambda_n) are used instead, the formula is
sum_n lambda_n O(e_n)^2. Multiplying O(g_n)^2 by lambda_n again, or
dividing by lambda_n and keeping unit weights, changes the source.
An exact zero eigenvalue gives the identically zero smooth mode and can
be omitted. A small computed eigenvalue is not an exact null mode.

Equivalently, with Uv=sum_b v_b u_b, the source kernel operator is
K=UU*=sum_n |g_n><g_n|. Its truncation to retained modes R satisfies
K-K_R>=0 and, for a true eigenbasis ordered by decreasing eigenvalue,

```text
tr(K-K_R) = sum_{n in D} lambda_n,
||K-K_R||_HS^2 = sum_{n in D} lambda_n^2,
||K-K_R||_op = max_{n in D} lambda_n,
```

where D denotes discarded modes. These are continuous L2 statements.
Positivity of this source kernel does not make the gravitational response
form positive, and does not imply monotonicity of a signed response.

For both caps, diagonalize the ket block and reflect its modes, retaining
matched indices. A full orthogonal rotation can mix the degenerate cap
blocks without changing the complete quadratic source. A truncation of
such mixed modes can introduce cross-cap bilocals. For example, retaining
only (g_-+g_+)/sqrt(2) introduces
[g_-(X)g_+(Y)+g_+(X)g_-(Y)]/2. Reflection symmetry and positivity alone
do not exclude this term. The matched block projector diag(P_R,P_R)
preserves the cap separation; it still changes the within-cap source
whenever it discards a nonzero mode.

The exact source and all of its spatial derivatives must use the same
constant coefficients sqrt(J_b)V_bn. So must the scalar legs, normal
operator variations, preparation terms, and any original Fourier
amplitudes. A mode is a sum of capped Gaussians, not one new Gaussian.
The product of separately rotated x and y factors is generally not the
rotation of their products. Complete orthogonal rotation also preserves
the parent's fixed discrete linear maps algebraically; this does not
prove their agreement with the continuous maps.

To obtain derivative control, fix the Fourier convention
fhat(k)=integral exp(-ik.X)f(X)d2X and define, for integer s>=0,

```text
||f||_Hs^2 = (2 pi)^(-2) integral (1+|k|^2)^s |fhat(k)|^2 d2k,
G^(s)_bc = <u_b,u_c>_Hs
 = sqrt(J_b J_c) sum_{p+q<=s} s!/[p!q!(s-p-q)!]
       * integral (partial_x^p partial_y^q f_b)
                  (partial_x^p partial_y^q f_c) d2X.
```

These multinomial coefficients are required by the chosen Hs norm;
an unweighted derivative sum is only an equivalent norm with different
constants. Let P_D=I-P_R=V_D V_D^T. Then the relevant derivative trace is

```text
D_s := tr(P_D G^(s) P_D) = tr(P_D G^(s))
     = sum_{n in D} ||g_n||_Hs^2.
```

G^(0)=G, so D_0 is the discarded L2 eigenvalue sum. For s>0 this is
the projection of the derivative Gram onto the actually discarded
subspace, not the eigenvalue tail of another independently diagonalized
Gram. The individual derivative Grams similarly give exact squared
derivative residual sums. Spatial differentiation in y includes all
Leibniz terms

```text
partial_x^p partial_y^q f_b
 = sum_{j=0}^q binom(q,j) chi_-^(j)(y)
       partial_x^p partial_y^(q-j) H_ell(X-b).
```

Gaussian derivatives are Hermite polynomials times the same Gaussian.
Consequently these derivative Grams can also use analytic x moments,
analytic truncated Gaussian moments on y<=-a, and transition quadrature
with the actual cap derivatives. Flatness eliminates endpoint delta
terms. A numerical H6 certificate would need validated derivatives
through order six and controlled integration errors. The prior explicit
H0--H3 bounds do not supply those higher-order numerical constants.

Small L2 energy does not generically bound high derivatives: a real
smooth compactly supported envelope times k^(-6)cos(kx) has L2 norm
tending to zero while its H6 norm need not. On this particular finite
source span the norms are equivalent, but exploiting that fact requires
a certified constant, for example G^(6)<=kappa_6 G on the nonnull
span. Only then does D_6<=kappa_6 D_0 follow. A generalized eigenvalue
bound could supply kappa_6; finiteness alone says nothing about its useful
size. It cannot be silently replaced by one or inferred from ell=.16.
There is no exact finite bandlimit after applying the cap.

The prior global source estimate requires more than H6:

```text
q(f) = ||f||_H6 + ||f||_L1,
||T(f,h)||_L2(H3) <= K_T q(f) q(h),
||-sqrt(2) L_f L_h||_H2(H3) <= K_S q(f) q(h).
```

Here T includes both bulk and preparation terms; the constants depend
on the fixed preparation data. On R2, H6 alone does not control L1.
Nor can the original nonnegative bound ||f_b||_1<=1 be applied to
arbitrary signed modes with unit weights.

An explicit sufficient addition is a fixed spatial length L>0 and
weight w_L(X)=(1+|X|^2/L^2)^2. Cauchy--Schwarz and direct polar
integration give

```text
integral_R2 w_L^(-1) d2X = pi L^2,
||f||_1^2 <= pi L^2 integral w_L |f|^2 d2X.

M_bc = <u_b,w_L u_c>_L2,
D_w = tr(P_D M) = sum_{n in D} integral w_L |g_n|^2 d2X,
sum_{n in D} ||g_n||_1^2 <= pi L^2 D_w.
```

M is a positive Gram with finite entries because the dictionary is
Gaussian times a bounded cap. Its polynomial spatial weight permits
the same analytic-moment/transition split. L is an auxiliary norm scale,
not a regulator change or a source reweighting. No finite spatial box
is substituted for the weighted integral.

For any mode subset A, define

```text
H_A = tr(P_A G^(6)),       W_A = tr(P_A M),
epsilon_A = [sqrt(H_A) + sqrt(pi L^2 W_A)]^2.
```

The triangle inequality in the finite mode-index Euclidean norm proves
sum_{n in A} q(g_n)^2 <= epsilon_A. Thus epsilon_D, computed or
enclosed for the discarded projector, is a sufficient source norm
certificate. The simpler 2[H_D+pi L^2 W_D] is also valid. All-mode
H_A and W_A are the corresponding full traces and are independent of
the orthogonal basis. This is a sufficient criterion, not a claim of
sharpness or a necessary condition for accurate response.

If center or other source-parameter derivatives are requested, freeze
the chosen V and construct these same two Grams from the differentiated
dictionary. For center differentiation, partial_b acts on H_ell and
not the fixed cap; it is not minus the spatial derivative of the whole
capped function in the y direction. Mixed differentiated quadratic
terms are bounded using Cauchy--Schwarz across mode indices, for example
K_T sqrt(epsilon_D^(alpha) epsilon_D^(beta)). If a parameter-dependent
truncation projector is differentiated instead, its derivatives give
additional terms; the fixed-projector bound does not cover them.

To propagate the certificate, let A=sum_n T(g_n,g_n),
A_R=sum_{n in R} T(g_n,g_n), and A_D=A-A_R. The accepted continuous
Euclidean response R and form B(T,U)=<T,R(U)> obey

```text
C_R = 16 pi |G_N|,
||R(T)||_2 <= C_R ||T||_2,
|B(T,U)| <= C_R ||T||_2 ||U||_2.
```

Therefore

```text
||A_D||_2 <= K_T epsilon_D,
||R(A)-R(A_R)||_2 <= C_R K_T epsilon_D,
||S-S_R||_H2 <= K_S epsilon_D,
```

where S=-sqrt(2)sum_n L_(g_n)^2. These are full geometric norms
on H3, with the original volume and tensor-component conventions.
They do not give a pointwise metric estimate. A bounded linear response
observable gains its own operator norm as an additional factor.

The quadratic ledger requires separate mean and crossed bookkeeping.
For two positive source collections, with weighted modes g_n and h_m,
write A_g=sum_n T(g_n,g_n) and A_h=sum_m T(h_m,h_m). The source-integrated
first-variation contributions are exactly

```text
Mean = (1/2) B(A_g,A_h),
Cross = sum_{n,m} B(T(g_n,h_m),T(g_n,h_m)).
```

There is no factor 1/2 in Cross. It is not obtained by pairing the two
separately summed diagonal stresses, nor by squaring a sum of modes.
L2 orthogonality does not diagonalize the scalar covariance or the
bilinear source tensor. Retaining only n=m changes the crossed sector.
For identical collections a reduction to unordered pairs must count
off-diagonal pairs twice and diagonal pairs once.

Let epsilon_(g,D), epsilon_(g,R), epsilon_(g,all) and the analogous
h quantities be the above bounds for the chosen retained/discarded
subspaces. Partition missing pairs into D_g times all_h and R_g times
D_h. Bilinearity and the response estimate give

```text
E_pair = epsilon_(g,D) epsilon_(h,all)
           + epsilon_(g,R) epsilon_(h,D),
|Mean-Mean_R| <= (C_R K_T^2/2) E_pair,
|Cross-Cross_R| <= C_R K_T^2 E_pair.
```

For identical collections, the alternative bounds use
E_pair=2 epsilon_R epsilon_D+epsilon_D^2. The retained/discarded cross
terms are essential; the error is not merely proportional to
epsilon_D^2. These inequalities are absolute bounds, require no favorable
cancellation, and contain G_N only through C_R. They give no relative
accuracy when the target response may vanish or cancel. An additional
pair-dependent modular or contour weight must be retained and bounded
explicitly; these factored source sums do not authorize dropping it.

For the actual regulated Gaussian ledger, linearity at each fixed metric
and the same fixed reference imply the complete operator identity

```text
sum_b J_b [O(f_b)^2-C_0(f_b,f_b)]/sqrt(2)
 = sum_n [O(g_n)^2-C_0(g_n,g_n)]/sqrt(2).
```

The reference is the complete radially smeared covariance with its
declared contact prescription. Its source trace rotates together with
the quadratic operator; L2 eigenvalues are not reference variances.
The same coefficients must be fixed across metric variation. The modes
are linear combinations of observables of the same scalar field, not
new statistically independent scalar fields.

For two source collections the fixed-metric Wick identity, after the
complete source sums, becomes

```text
sum_{n,m} C_g(g_n,h_m)^2
 + (1/2) [sum_n (C_g-C_0)(g_n,g_n)]
           [sum_m (C_g-C_0)(h_m,h_m)].
```

Real orthogonal rotation preserves the double covariance square and
both diagonal traces. It likewise preserves the sums of C_1^2,
C_0 C_2, and 2 C_0 C_1[<h>] in the full derivative ledger, whenever
those terms have a common valid definition. For example the mixed
matrix of any covariance derivative transforms as V_g^T C V_h in
weighted source coordinates, so its Frobenius bilinear contractions
are invariant. Under analytic complexification these remain bilinear
squares, not newly inserted absolute squares; an arbitrary complex
unitary rotation is not the real quadratic-source identity.

This is exact basis invariance of the complete positive quadratic form
and its fixed reference. Dropping a nonzero mode also changes the
normal-ordered deformation, even if the reference is truncated with it.
The displayed H6/L1 certificate bounds the qualified first-variation
response sectors; it does not prove convergence of the full interacting
state, all correlators, or the entire Gaussian ledger. In particular the
previously unresolved metric-contracted C_2/contact trace, tadpole and
counterterm completion are not certified by this compression argument.
Formal basis invariance does not make an undefined contraction exist.

A numerical certificate would enclose the projected derivative and
weighted-moment traces, K_T (and K_S where used), quadrature errors,
orthogonality defects and accumulation error. Positive common transition
nodes preserve a positive Gram in exact arithmetic, but do not enclose
the exact continuous integrals. If a numerical transition Gram G_hat is
diagonalized, a complete exactly orthogonal V still preserves the source
algebraically; the true mode norms are the diagonal entries of V^T G V,
not automatically G_hat's eigenvalues. Negative roundoff eigenvalues
or small positive eigenvalues cannot be silently discarded as exact
null directions. Traces obtained by subtracting nearly equal full and
retained energies need their cancellation error controlled.

The parent independently evaluates the Gram and exact-source full-mode
and partial-mode controls. A full-mode agreement tests representation
and coefficients; a partial-mode agreement at finitely many observations
is a diagnostic for those observations. Neither alone bounds D_6, D_w,
the global response, source-center quadrature error, finite Fourier or
radial errors, or omitted integration regions. The present review does
not independently certify those numerical controls or report an
unevaluated spectrum. No useful numerical certificate is available here.

Only this review file was written. Small in-memory exact symbolic checks
verified the completed square, the 28 multinomial terms in the H6 norm,
and the coefficient 2 epsilon_R epsilon_D+epsilon_D^2. No parent module
was imported, no production or numerical Gram/mode/response computation
was run, and no tolerance, rank, physical matter amplitude, Lorentzian
identification or entropy result is claimed.
