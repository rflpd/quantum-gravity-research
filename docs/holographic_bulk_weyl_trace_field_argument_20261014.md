# Full Spatial Weyl Density at Fixed Regulators

## Adjoint reduction

This supplies a trace field for the declared finite-smear comparator, not
a selected physical reference scheme or a complete gravitational tensor.
Conventions: delta W=int B_ij delta g_ij, with NO factor1/2. For Weyl
delta g_ij=2sigma delta_ij, the density paired with sigma is 2 tr B.

At one ket source b, let a=ell^2/2, H_t=exp(t Delta),
f=chi H_a delta_b, g=chi C_fp f, p_t=H_(a-t)g, q_t=H_t delta_b.
Using self-adjoint heat and Laplacian, delta L=-{sigma,Delta} gives

    D_heat(b)=2w_b integral_0^a [-p_t Delta q_t-q_t Delta p_t] dt.

There is no spatial quadrature factor in this density; apply d^2 when
pairing with sigma. The covariance transport contributes

    D_cov(b)=2w_b [f(R-Delta J)f-grad f dot J grad f].

R and J here are Fourier multipliers, NOT the external source J(x,y).
Keep their notation distinct in further implementations. The gradient
product must not be replaced using a discrete product rule. Its symmetrized
Fourier kernel is R_k+R_l+(k-l).(k J_k-l J_l), matching the derived transport.

For candidate curvature reference r_R=c_R Tr(S R_boundary),
c_R=7pi epsilon/8, delta R_boundary=-2 Delta sigma gives

    D_ref(b)=-2 c_R w_b Delta(f^2).

Sum ket source points, then add the y-reflected density. Reflection is
index (-arange(n))%n on coordinates j*d-L/2, not reversed array order.
Do not just double the ket field; that only preserves even-probe pairings.

    identity_trace=-(D_heat+D_cov)/(2sqrt(2))
    curvature_trace=identity_trace+D_ref/(2sqrt(2)).

These are tr B in the convention above. For conventional stress defined
with delta W=(1/2)int T delta g, tr T=2 tr B. Never mix the conventions.

## Numerical meaning

Heat adjoint identity is exact for the symmetric periodic discrete
Laplacian with matched time quadrature; it needs no product rule.
The reference identity pairs Delta_h sigma, whereas the direct Gaussian
probe uses an analytic sampled Laplacian. Their difference is an actual
resolution check, not an exact algebraic identity. Odd grids avoid the
even-grid Nyquist ambiguity in real spectral gradients.

Coarse tests compare direct heat, covariance and reference separately,
and check both-cap reflection and zero integrated curvature reference.
These do not establish spatial convergence of the actual trace field.
Pointwise densities can be more resolution sensitive than smooth pairings.

Internal reviewer Hubble independently confirmed the factors, signs,
reflection indexing, reference operator caveat and stress convention.
This is internal AI review, not an external validation or novelty claim.

## Source derivatives still needed

At flat background under the identity-subtracted comparator, define
A=Tr[J H chi C_fp chi H], W=-A/sqrt(2) before separate references.
Formal fixed-flat scalar variations give

    W_J(b)=-[H chi C_fp chi H](b,b)/sqrt(2)
    W_chi(x)=-sqrt(2) [C_fp chi H J H](x,x).

Reference derivatives must be added with the opposite sign. Kernel
diagonals require the same regulators and measures as the trace calculation.
These equations follow by varying the two chi legs and one J insertion;
they do not supply the metric variation of the covariance a second time.
At a flat base a covariant curvature reference vanishes as a functional
of J,chi, but that observation alone does not establish its complete
covariant/embedding prescription. Do not assume it resolves renormalization.

Combine these with the already implemented Cartesian source gradients
and cap gradients only after checking the common regulator's diffeomorphism
transformation. Ward products are convolutions in Fourier space. Their
force plus the full trace would determine nonzero-q B; zero/infrared
conditions and regular bulk domain must still be supplied independently.
