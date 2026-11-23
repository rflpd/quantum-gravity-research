# Original source mode decomposition protocol

2026-10-24. Previous turn: progress; the original fixed-regulator radial
response and boundary completion were qualified, with32 checks and two
completed model reviews. The next target is the raw opposite-cap mean
Euclidean pairing B(T_minus,T_plus), with G=1 and the original source.
It is the sum of the two opposite-cap orders in the mean ledger's
(1/2) integral J(b)J(c) B(T_bb,T_cc). It is not the full modular Hessian,
the selected cap/fold diagram or the crossed sector.

This preparatory test changes the basis used to evaluate the positive
finite source quadrature; it does not introduce a different physical
source. For one ket cap let f_b=cap(y) H_ell(X-b), ell=0.16, J_b>0.
The continuous L2 Gram is

```
G_bc=sqrt(J_b J_c) exp(-|b-c|^2/(4ell^2))/(4pi ell^2)
     * E[cap(Y)^2],
Y ~ Normal((b_y+c_y)/2, ell^2/2).
```

Compute the full-support part by the normal CDF at -GAP and the compact
transition by Gauss-Legendre quadrature. Diagonalize G=V diag(lambda) V^T,
descending eigenvalues, and set g_n=sum_b sqrt(J_b)V_bn f_b. Orthogonality
gives the exact finite-quadrature source identity sum J_b O(f_b)^2
=sum_n O(g_n)^2, including its original preparation variation.
No division by small eigenvalues is needed. Retaining all modes is an
exact basis change; truncation is an approximation with additional errors.

Use source orders8 and12, Gram transition orders48/80. Check symmetry,
eigendecomposition and positive semidefiniteness to normalized tolerance
1e-12 (small negative roundoff eigenvalues are reported, not hidden).
At bulk points (0.06,0.1,-0.4) and (0.6,0.2,-0.35), use the frozen refined
continuous Fourier source (x order12/cut48, y order16/cut512), original
radial-kernel order36, cap transition64 and preparation tail order36.
Compare the full source-mode tensor, including preparation, against direct
original source summation below1e-11 relative error. The scalar quadratic
product must agree below1e-11 too. All input hashes must remain unchanged.

Record ranks16/32/64 and all modes: discarded L2 trace, source and
preparation tensor discrepancies, and full-source residual. No acceptance
of truncation is based on these point values or L2 eigenvalue tails alone;
the source/response norm needs the independent derivative-norm review.
Run four independent configurations, at most four workers with one numeric
thread each, retaining arrays/eigenvectors for reuse in subsequent finite
quadrature rather than repeating the eigendecomposition.

Write exclusively to data/derived/holographic-bulk-source-modes-v1.
These controls supply neither an integrated response nor a continuum
error bound for the original center integral.
