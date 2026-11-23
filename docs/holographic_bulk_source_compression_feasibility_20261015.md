# Source-index compression: bounded mathematical feasibility review

2026-10-15. Independent derivation only; no compression implementation,
numerical spectrum, timing, response computation, or production-code edit.
The parent's pending96-job momentum refinement and driver review remain
the active route. This optional future acceleration does not replace them.

## Verdict and reference problem

A complete real orthogonal rotation of the weighted source legs preserves
every stated bilinear sum exactly in exact arithmetic. This includes the
analytic external cap/Gaussian factors, their derivatives, and the internal
finite-Fourier fields, without assuming Fourier inversion reconstructs the
external source. A truncated rotation generally does not preserve the
source covariance or the state exactly. It can approximate the original
finite-quadrature response with an unfitted, observable-specific error
bound if the discarded modes are controlled in an appropriate feature or
graph norm. Ordinary L2 or finite-Fourier Gram eigenvalue decay alone is
insufficient. No useful rank, acceleration, or novelty is established here.

Read against:

- `../scripts/holographic_bulk_continuum_preparation.py`: exact `source`,
  multiplier `contract`, preparation tensor and `source_trace`.
- `../scripts/holographic_bulk_continuum_plane_blas.py`: paired source
  loop, scalar jet, preparation contractions and `extra`.
- `../scripts/holographic_bulk_continuum_collar.py`: source duplication,
  reflected Fourier amplitudes, finite momentum prescription.
- `../scripts/holographic_bulk_heat_realspace.py`: `stress_from_jet`.
- `../scripts/holographic_bulk_collar_response_run.py`: linear response
  contraction, raising/volume factors and trace inverse sign.
- `holographic_bulk_collar_weak_form_review_20261015.md` and the latest
  source64/panel section of `../AGENT_HANDOFF.md`.

Fix all source, momentum, cap-transition, radial-moment and response
quadratures, observations, domain, regulator and normalizations. For the
unpartitioned constructor, source64 has 2*64*(2*64)=16384 real legs.
Write f_b=chi_b H_ell(.-b), ell=.16, with original positive w_b, and
g_b=sqrt(w_b) f_b. Both reflected caps remain included. Source partitioning
is merely summation over disjoint original indices, not a new covariance.

## Exact rotation identity

Let O be a real N by N matrix with O^T O=I and define

    h_j = sum_b O_jb g_b.

For any two fixed real-linear leg maps A,B (possibly different maps, at
different points, or component-valued), expansion gives

    sum_j (A h_j)(B h_j)
      = sum_bc (O^T O)_bc (A g_b)(B g_c)
      = sum_b w_b (A f_b)(B f_b).                         (1)

Thus the source kernel sum_b w_b f_b(X)f_b(Y) is unchanged, including at
unequal points. Any bilinear functional follows by linear contraction or
integration of (1); no symmetry, positivity of that functional, or
commutation of A and B is needed. Positive weights permit the real square
root; signs in the stress are coefficients of the observable, not negative
source weights. A complex unitary change with unconjugated products is not
the same identity. Use real O and the real fields used by the code.

The same O must act on BOTH legs of every product. Rotating only internal
fields, rotating analytic and Fourier data differently, or adding sources
first and taking one square creates incorrect cross terms. Rotated legs
already contain sqrt(w_b); their products are summed with unit weights.
There is no second application of original weights or mass renormalization.
O is independent of the evaluation coordinates when derivatives are taken;
a coordinate-dependent rotation would introduce derivatives of O.

In this code the finite cap-transform and Fourier quadratures can be
treated as linear maps on the original source dictionary, extended by
linearity to h_j. Exact analytic source evaluation is a separate linear
map. Equation (1) therefore also holds for the actual discrete maps even
if the Fourier reconstruction of f_b is inaccurate. For a rotated leg the
correct stored Fourier amplitude is the weighted sum of the ORIGINAL
amplitudes, and the correct analytic value/gradient is the weighted sum
of the ORIGINAL analytic values/gradients. No inversion substitution is
licensed by the identity.

At a fixed collar depth s, set kappa=-sqrt(2)*NORMAL, p=P_s f,
phi=sqrt(s)*p, d=(partial_s phi,partial_X phi,partial_Y phi),
u=U_s f, v=V_s f, t=W_s f. Let a'(s)=weight.base(s)[1]. Per-leg formulas
whose weighted sums are invariant are

    Tscalar_ab = -[2 d_a d_b
                   - delta_ab (sum_c d_c^2 - 3 phi^2/(4s^2))]/sqrt(2),
    S = -sqrt(2) phi^2,
    Tprep_zz = kappa [f u + (f Delta t + f_X t_X + f_Y t_Y)/2],
    Tprep_zi = Tprep_iz = kappa s f v_i,     Tprep_ij = 0,
    C/2 = (kappa/2) s^3 a'(s) f p,
    F = C/2 + s^2 Tprep_zz.                               (2)

Here scalar d_s includes sqrt(s)*(P'_s f + P_s f/(2s)), as implemented.
Above R, the preparation and C terms vanish by the existing prescription.
The complete linear G2 contraction and trace inverse preserve (1), with
the original factors 16*pi*ds*s and -ds/s^3 respectively in the cited
runner. Mixed tensor components are contracted with both zi and iz; C/2
is retained once. Local S needed for the physical conformal response must
also be included once. These are algebraic preservation statements, not
claims that an incomplete integration domain is the full response.

## Reflection, caps and representation cost

Let J swap each ket index with its equal-weight reflected bra index.
Reflection in Y maps g_b to g_(Jb). A full O preserves the covariance
regardless of whether individual rotated legs have definite reflection
parity. Caps remain inside each linear combination: a rotated leg is
generally signed and is not one Gaussian times a newly chosen cap.

Reflection symmetry alone is too weak for the preparation dictionary.
Order the weighted dictionary as g=(g_-,g_+), with g_+ the reflected ket
dictionary. The original bilocal source kernel is

    K(X,Y) = g_-(X)^T g_-(Y) + g_+(X)^T g_+(Y).

For a truncated projector P, the kernel is g(X)^T P g(Y). Its off-diagonal
blocks P_-+ and P_+- produce cross-cap bilocals. Such terms vanish on the
pointwise diagonal because the caps are disjoint, but not for X and Y on
opposite caps, nor after nonlocal multiplier maps. They cancel in a FULL
rotation because P=I; they need not cancel after truncation.

For example, retain only h_e=(g_-+g_+)/sqrt(2) from one reflected pair.
Its kernel contains (g_-(X)g_+(Y)+g_+(X)g_-(Y))/2. This projector commutes
with the reflection swap J and is positive semidefinite, yet it introduces
cross-cap terms. Independently truncating even and odd sectors, or merely
symmetrizing a feature Gram as (G+J G J)/2, does not prevent this. In parity
coordinates the off-diagonal cap block is (P_even-P_odd)/2: cancellation
requires the same retained projector in both sectors, not just equal rank.
Thus the earlier reflection-only criterion is insufficient for this task.

Prefer O=diag(O_0,O_0), with paired reflected modes and matched retained
indices, so P=diag(P_0,P_0). This simultaneously preserves cap support of
each leg, reflection, and the absence of cross-cap bilocals in the source
kernel. Positivity follows from P_0 being an orthogonal projector. Original
weights remain absorbed in g; no reweighting is introduced. These are
structural properties of the represented quadratic source, not proof that
its truncated version prepares the original state.

The physical L2 Gram has precisely disjoint support blocks. The actual
`cap_filter` is zero for Y>=-GAP/2 on the ket and for Y<=GAP/2 on the bra.
Consequently <g_-,b,g_+,c>_L2=0 despite Gaussian tails, and reflection makes
the two diagonal Gram blocks identical under the paired indexing. One
can diagonalize the ket block and copy its modes to the bra. Even an exact
full L2 eigensolver can mix the two copies within degenerate eigenspaces;
truncating those arbitrary eigenvectors is unsafe for cap separation.
Exact L2 block structure does not cure the observable-norm problem below.

Finite Fourier Grams generally have cross-cap entries: finite spectral
sampling does not reproduce the full Parseval inner product of the exact
capped functions. Response-feature Grams can also have cross-cap entries,
since propagated fields from opposite caps overlap. Their eigenvectors
alone certify neither cap separation nor the original state dictionary.
To use a feature Gram G=Z^T Z under the recommended constraint, identify
paired indices and diagonalize the within-cap matrix G_--+G_++ to choose
P_0, then use P=diag(P_0,P_0). This minimizes the total squared feature
residual among projectors of this matched block form at the specified
per-cap rank. Cross-cap Gram blocks do not enter that trace objective.
Always evaluate the residual certificate for the actual constrained P.

Independent assessment of state scope: cross-cap truncation generally
fails the original pure Euclidean ket-preparation plus reflected-bra
dictionary; reflection and positivity do not establish its factorization.
Matched block truncation removes this specific obstruction, but changes
the within-ket bilocal kernel whenever nonzero modes are discarded. It
therefore does not establish equality of the prepared ket, normalized
density operator, or all correlators. Nor does the quadratic-response
identity by itself characterize the full preparation functional. Global
state or renormalization equivalence would require separate control of
that functional, normalization/sewing, all relevant observables, and the
specified regulator/contact/counterterm prescription. No such equivalence
is derived here. Even zero error in the selected finite features is only
equality of those observables; it is not a license to redefine the state.

The BLAS plane evaluator exploits a product of an x factor and a y factor
for each ORIGINAL source. A generic rotated Fourier amplitude is a sum
of such products, not the product of separately rotated x and y factors.
That latter construction would introduce cross-source terms even before
stress formation. Rotation can destroy this useful separability and can
require expensive dense amplitude storage or original-leg evaluation.
A full rotation alone reduces no leg count. Compression cost, construction
cost, storage and reuse would all need measurement; none is assessed here.

## Truncation and the necessary norm

Retain orthonormal source directions v_1,...,v_r, P=sum_j v_j v_j^T,
Q=I-P. Complete them to an orthonormal basis and denote discarded physical
legs by h_j, j>r. For any quadratic observable R(f)=B(f,f),

    R_full - R_r = sum_(j>r) B(h_j,h_j).                  (3)

There are no retained/discarded cross terms in this covariance identity.
The discarded covariance is positive semidefinite, but a stress component
or signed response error need not have a sign. Unless all discarded legs
vanish as functions, the truncated covariance differs from the original.
Even a zero response error for selected observables does not prove exact
state equality. The defensible interpretation is a certified approximation
to the unchanged target state, not a new definition of that state.

If H is a Hilbert space and a demonstrated bound

    |B(f,g)| <= M ||f||_H ||g||_H

holds on the relevant source span, then the Gram
G_bc=<g_b,g_c>_H has nonnegative eigenvalues lambda_j and its eigenbasis
gives

    |R_full-R_r| <= M sum_(j>r) lambda_j.                 (4)

M must be derived from the declared observable and norm, not fitted to
observed response differences. This is a sufficient bound; signed
cancellation cannot be used to assert a smaller unknown tail.

Why a convenient Gram can fail:

- L2 smallness on the plane does not control point values or derivatives.
  For a smooth compact bump eta in two dimensions, eta(nX,nY) has L2 norm
  proportional to 1/n while its central value stays fixed; derivative
  values can grow. Stress contains derivative squares and preparation
  contains exact external f and grad f. Multiplier smoothing only helps
  those legs for which its operator bounds are actually established.
- A Gram of finite Fourier samples controls only those samples. An input
  in their nullspace can have nonzero analytic external value/gradient.
  On this particular finite source span it is possible that a Fourier
  feature map is injective, but external control then requires a proven
  reconstruction/conditioning constant. Small sample eigenvalues alone
  supply neither that constant nor a source inversion error bound.
- Even an internal finite-Fourier point bound needs the derivative
  powers, multiplier values, phases and quadrature normalization in its
  dual norm. A small unweighted Fourier tail is not such a bound.

A sufficient continuum alternative is an output graph norm controlling
f in H^t with t>2, W_s f in H^t with t>3, V_s f in H^t with t>2,
U_s f in H^t with t>1, and phi and each of its three jet components in
H^t with t>1, on two-dimensional spatial domains with appropriate embedding
constants. These strict thresholds control the point derivatives needed
in (2). For all s, the constants and radial weights must also be controlled
or integrated; a fixed finite node set avoids that uniform requirement.
Use local norms on a fixed neighborhood of the nodes if finite Fourier
sums are not globally L2. An input-only Sobolev norm is sufficient only
after proving boundedness of all these maps, including the implemented
Fourier sampling maps: point evaluation in Fourier space is not supplied
automatically by a whole-plane spatial Sobolev norm. This review does not
claim those continuum operator constants or a global bound.

## Finite-feature certificate for the actual discrete response

There is a simpler sufficient construction for a declared finite set of
quadrature nodes n. For each n in the collar, collect the following 13
real linear features of each leg:

    ell_n(f) = (phi, d_s, d_X, d_Y,
                f, f_X, f_Y, u, v_X, v_Y, Delta t, t_X, t_Y).       (5)

This set is sufficient, not a claim of minimum algebraic dimension.
C/2 uses p=phi/sqrt(s), so no extra p feature is necessary for s>0.
Outside the collar only the four scalar-jet features are needed. Include
phi at any additional observation where local S is assembled. Any desired
derivative diagnostic requires its additional features; (5) does not
automatically certify differentiated Ward residuals.

Stack X_(n,a),b=sqrt(w_b)*ell_(n,a)(f_b). Every real component of the
fixed discrete output can be written

    R_mu = tr(A_mu X X^T),
    R_mu,r = tr(A_mu X P X^T),
    E = X Q X^T >= 0.                                    (6)

A_mu is a known real symmetric matrix of observable coefficients. At
ordinary response nodes it is block diagonal in n. It includes all
quadrature measures, the complete tensor kernel, factors from (2), trace
inverse sign, mixed-component multiplicities and any physical assembly.
For a monomial c ell_a ell_b with a!=b its two symmetric entries are c/2;
for c ell_a^2 the diagonal entry is c. This fixes the trace convention.
Signed response quadrature weights are allowed in A_mu.

Let epsilon_i=||(X Q)_i,:||_2. Since Q is an orthogonal projector,

    |E_ij| <= epsilon_i epsilon_j,
    |R_mu-R_mu,r| <= sum_ij |(A_mu)_ij| epsilon_i epsilon_j.        (7)

Equation (7) uses residual norms of ALL original columns, including exact
external features. It is deterministic and unfitted for any chosen P.
No omitted spectrum estimate or cancellation assumption is required.
It may be conservative. Component bounds combine in quadrature to bound
the Frobenius tensor error, counting both mixed entries if both are output.

To obtain a spectral version, choose fixed positive feature scales D
(diagonal), set Z=D X, and diagonalize G=Z^T Z. For its leading r source
eigenvectors,

    ||Z Q||_F^2 = sum_(j>r) lambda_j,
    |R_mu-R_mu,r|
      <= ||D^(-1) A_mu D^(-1)||_op sum_(j>r) lambda_j.             (8)

The proof writes the error as tr(B_mu Z Q Z^T) with positive semidefinite
Z Q Z^T. A computable rigorous upper bound on the operator norm suffices.
Scales can reflect units and predetermined observable coefficients; they
must not be fitted to force agreement with a desired response. For a
symmetry-constrained projector use ||Z Q||_F^2 directly; do not substitute
an eigenvalue tail from a different Gram. A trace-minus-retained-energy
calculation needs care when subtracting nearly equal numbers.

Equations (7)-(8) are exact-arithmetic bounds relative to the specified
discrete reference. A numerical certificate must add bounds for feature
evaluation, nonorthogonality, residual/spectrum errors and accumulation
roundoff, or explicitly be labeled a floating-point diagnostic. An
approximate eigensolver's returned small eigenvalues alone do not certify
the uncomputed tail. A rigorous certificate can use enclosed residual
norms and coefficient bounds without certifying every eigenvector.
Relative error needs a nonzero denominator: if |R-R_r|<=E and |R_r|>E,
then |R-R_r|/|R|<=E/(|R_r|-E); for cancelling or zero outputs report
absolute bounds or a predeclared external normalization.

## Smallest defensible future test

Use one fixed collar depth and one separated observation, with one small
reflection-closed set of spatial nodes and declared quadrature weights.
Keep the full source64 dictionary and its paired weights, caps, regulator,
momentum and radial-moment settings. This is a small finite observable,
not the already validated panel integral or a new convergence gate.

1. Form only the features (5), their weighted source columns and known
   response coefficients. Retain scalar/preparation tensor, S, C/2 and F
   as separate controls alongside the contracted tensor and trace output.
2. Check a complete paired cap-block rotation against the original feature
   products. This checks weights, both external and internal legs, and
   reflection signs. Do not replace a rotated leg with a single Gaussian.
3. Choose P=diag(P_0,P_0) using the declared within-cap scaled Gram sum;
   retain matched reflected modes and inspect a few per-cap ranks. Verify
   zero off-diagonal cap blocks, as well as reflection. Compute (7) from
   the full residuals for
   each output, and compare with the actual finite-reference difference.
   Retain C/2 and its cancellation with s^2 Tprep_zz in every comparison.
4. Record absolute error bounds, reflection defects, ranks, residuals and
   arithmetic uncertainty. Choose any acceptance budget before inspecting
   the response differences. No fitted amplitude or renormalized weights.

This test may find no useful truncation. Building the features already
requires original-leg work and does not demonstrate acceleration. A later
proposal would have to reuse a basis cheaply AND certify every node of
the intended finite response, including added local-S observations. New
depths, panels, momentum rules, exterior nodes or kernel treatments need
new residual bounds or a proven encompassing norm; a few test points
cannot certify them. A basis learned on a subset can still be used, but
its residuals must be bounded on the entire target feature set.

The strong-form feature set avoids a change of spatial discretization.
If the earlier weak form is used instead, include its four outer-face
features and coefficient derivatives. Strong and weak integrals agree
analytically with those faces, but their finite quadratures are different
reference problems; compression bounds do not bound that difference.

No result here bounds source quadrature error relative to a continuum
source, momentum/cap-transform error, spatial or radial quadrature error,
missing tails, exterior response, coincidence treatments, or the full
metric/entropy. All remain on the parent's existing ledger. Only this
document was written; no production jobs, driver changes or tests were run.
