# Continuum Preparation: Independent Bounded Review

2026-10-15. Static source review and independent algebra only. No production
jobs, numerical tests, tensor convolutions, or parent outputs were run or
certified. Only this document was written; code was not changed.

## Findings and scope

No sign, normalization, cap-reflection, or index-factor error was found in
the requested formulas. The implementation agrees with the existing U,V,W
tail construction. `source_trace` is C/2, not the full extra trace. The
runner really differentiates the returned tensor, rather than substituting
the target for the measurement.

The substantive qualification is that a successful preparation Ward check
does not establish conservation of the numerically assembled total stress.
Exact external sources and finite Fourier scalar legs have different
effective sources until inversion converges. The runner's explicit
pointwise scope is appropriate; neither a global source certificate nor a
full metric result follows from its gates.

Reviewed against the [collar results](holographic_bulk_continuum_collar_results_20261015.md),
[tail argument](holographic_bulk_preparation_tail_argument_20261015.md),
[independent trace review](holographic_bulk_trace_domain_independent_review_20261015.md),
and [finite-regulator domain review](holographic_bulk_finite_regulator_tt_domain_review_20261015.md).
Supporting code inspected includes the collar, tail, tail-divergence,
Dirichlet cross-kernel, collar weight, cap filter, mask derivative, source
grid, scalar stress, and new preparation tests. Their numerical results
are not independently reproduced by this review.

## Verified tensor and external sources

Use g_ab=z^-2 delta_ab, coordinate order (z,x,y), N=sqrt(2*pi), and
kappa=-sqrt(2)*N. For each source b write q=P(z,D)f, u=U f, v=V f,
t=W f. The source weights are summed only after these per-source products.
The imported moments imply

    U_z = -w'(z)[z P_z + P/2],
    V_z = -w'(z)P,
    W_z = -2z V.

The last identity has no lower-end contribution because r^2-z^2 vanishes
at r=z. Lines 39-46 of `holographic_bulk_continuum_preparation.py` give

    Tzz = kappa sum_b weight_b [f u + div_X(f grad_X t)/2],
    Tzi = kappa z sum_b weight_b f partial_i v,
    Tij = 0.

The product rule includes both f Delta_X t and grad_X f dot grad_X t.
The spatial derivatives supply +ik, +iq and hence the negative squared
momenta for the Laplacian. The existing tail helper returns Tzi/z; the
new full covariant matrix correctly restores z. Symmetric off-diagonal
entries are not an additional factor of two in the source contraction.
N is already present in P, and the explicit N in kappa is required by the
second contraction, consistent with the tail implementation.

With ell=.16, lines 17-24 use exactly

    H_b = exp(-[(x-bx)^2+(y-by)^2]/(2 ell^2))/(2 pi ell^2),
    f_b = H_b chi_s(y),
    partial_x f_b = -(x-bx) f_b/ell^2,
    partial_y f_b = -(y-by) f_b/ell^2 + H_b chi_s'(y).

The inherited source ordering is all ket centers followed by their
reflections. Thus repeating each mask n times is correct. The bra mask
is chi_-( -y), whose derivative is -chi_-'(-y); the minus sign in line 20
is necessary and present. Both caps retain their original weights, with
no extra doubling or averaging. Exact f and its gradient vanish in the
central gap.

The internal Fourier factors contain dk/(2*pi) and dq/(2*pi) once each.
The x Gaussian and phase match H_b; the y amplitude is the normalized
Gaussian times cap transform. Completing the Gaussian integral above
-GAP gives the inherited half-line subtraction

    exp(-a^2/2 + i q GAP) erfcx((a+i ell q)/sqrt(2))/2,
    a=(-GAP-by)/ell.

Adding the transition integral restores the capped source. Reflection
conjugates that transform for real q. These are correct transform
conventions, but transition and momentum quadratures remain approximations.
Only the external position-space source factors are exact formulas here.

## Verified divergence and trace

For a symmetric covariant tensor in this three-dimensional metric,

    D^b := nabla_a T^{ab}
         = z^4 sum_a partial_a T_ab - z^3 T_zb
           + z^3 delta_bz sum_a T_aa.

This follows by raising both indices, using sqrt(g)=z^-3, and retaining
the Christoffel term on the free index. Runner lines 23-30 implement
precisely this expression. It is the divergence with an upper free index;
the lower-free-index divergence is D^b/z^2. `np.trace(center)` in this
formula is the coordinate diagonal sum, not the geometric trace.

For the preparation tensor its only diagonal entry is Tzz, so the last
two radial terms cancel. The W_z identity cancels the remaining spatial
product divergence against partial_i Tiz. Independently differentiating
the displayed tensor then gives

    D^z = -kappa z^4 w' sum_b weight_b f (z q_z + q/2),
    D^i = -kappa z^5 w' sum_b weight_b f partial_i q.

With L=sqrt(z)q and j=N z^(5/2)w'f, these are exactly

    D^b = sqrt(2) z^2 sum_b weight_b j partial_b L.

Thus lines 58-62 provide the correct analytic target, with all signs and
powers of z. The runner separately obtains D by centered differences of
`preparation`; this tests the tensor and moment quadrature against the
target, although both share P and its numerical implementation.

For the scalar stress with m^2=-3/4 and c=-sqrt(2), expansion of Box(L^2)
gives

    S = c sum_b weight_b L^2,
    C = c sum_b weight_b L j,
    tr_g Tbulk = -(Box-3)S/4 + C/2,
    C/2 = kappa z^3 w' sum_b weight_b f q/2.

Line 48 therefore returns C/2 with the correct sign and half. The full
extra physical trace source is

    F = source_trace + z^2 tensor[0,0].

Neither `source_trace` alone nor `source_trace + np.trace(tensor)` is F.
The runner records the ingredients but does not assemble or test the full
trace identity or solve its scalar response.

## Numerical and integration caveats

1. **Preparation Ward success is not total conservation.** Let f_Q be
   Fourier inversion using the actual finite momentum quadrature. Ignoring
   radial integration errors, its scalar leg obeys j_Q=N z^(5/2)w'f_Q.
   The preparation construction instead uses exact external f. Its Ward
   identity above still holds with the quadrature-defined q: the moment
   derivative identities require no equality f_Q=f. Consequently the
   combined scalar-plus-preparation divergence is

       sqrt(2) z^2 sum_b weight_b (j-j_Q) partial_b L,

   plus numerical radial/differentiation errors. The reported C/2 likewise
   uses j, whereas the exact trace identity of the approximate scalar leg
   uses its actual KG source. Inversion is therefore a necessary separate
   diagnostic, not a redundant check. Its absolute heat-peak normalization
   does not bound these weighted products relative to a small total signal.
   A directly differentiated total-stress/trace check remains unperformed.

2. **Refinement gates have limited coverage.** Runner lines 41-46 and 55-64
   compare source8/16, ky cutoff256/384, and tail order24/32 only at
   (.16,.3,.18). Ward checks cover the four baseline points and the cutoff
   variant, not the refined source and moment variants. There is no new
   independent kx cutoff, momentum order, inner radial order, or cap
   transition refinement. Earlier scalar-leg refinement evidence does not
   automatically bound the differentiated W products here. Vector/Frobenius
   norms can hide small-component relative errors; two difference steps
   are useful consistency checks, not rigorous error estimates. No gate
   outcomes are claimed in this review.

3. **Support is not yet a global evaluator contract.** At z=R the moments
   and w' vanish, and the returned tensor and C/2 are zero. For z>R the
   physical preparation stress is zero, but line 31 raises instead of
   returning that extension. This is consistent with a collar-only API;
   a future full-space assembly must explicitly supply the zero extension.
   A centered Ward stencil at R would cross this API boundary. Current
   production points do not. The conformal boundary z=0 is also excluded.

The continuous fixed-regulator domain arguments concern exact nonperiodic
sources. This review does not transfer their global estimates to a finite
momentum quadrature, certify regulator removal, or evaluate the gravitational
or entropy response. The new tests were read, not run; their source-gradient,
reflection, gap, and endpoint assertions do not replace the remaining checks.

## Reviewed snapshot

SHA256 at review time, to distinguish subsequent parallel parent edits:

    holographic_bulk_continuum_preparation.py
    e015a897abed5b96f766e64feea43a65ad95fa2aab319407b0ee6fcd8c8c2cba
    holographic_bulk_continuum_preparation_run.py
    86cff42bdafef4d321157f9e2a7984cce143008c2b9cfa3ef6d69fe878d11768
    holographic_bulk_preparation_tail.py
    60e78f4af74e704620af2d67b3592a9af7d5dce4c7f0a24668c3514d9908174e
