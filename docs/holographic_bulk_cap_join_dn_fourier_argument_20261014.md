# Removing the Spatial Wall by Fourier Transform

This is the reviewed next formulation, not a numerical result. Retain
finite y box (-T,T), the actual source, and radial factor exp(-Ez).
Fourier convention:

    f(x,y)=integral_R dk/(2*pi) exp(ikx) fhat(k,y).

For each source center b, its x Gaussian supplies
exp(-ik bx)*exp(-ell^2 k^2/2). Let Fy_n(b) be the projection of
chi_minus(y)*Gaussian_ell(y-by) on normalized y sine mode n.
Because the probe is x-independent, k is diagonal in the quadratic
form. The phase cancels separately for each source, not between sources.

    W_nm = (1+p_n p_m) sum_b sw_b Fy_n(b) Fy_m(b),
    p_n = (-1)^(n+1).

Use the same y-coupled form matrix with kx=k and decaying radial factor.
The response prefactor -2*pi cancels the Fourier measure:

    response = -integral_R dk exp(-ell^2 k^2) sum_nm W_nm form_nm(k)
             = -2 integral_0^infinity dk exp(-ell^2 k^2) sum_nm W_nm form_nm(k).

W already includes both reflected caps. No additional cap factor or
coherent source-amplitude average is permitted. Source weights still
depend on both coordinates and must be integrated as before.

## Uniform Fourier Tail

The radial-envelope proof integrated from zero to infinity gives,
for each fixed k and arbitrary y bottom datum,

    |a_k(Pf,Pf)| <= Cstar ||f||_2^2,
    Cstar = sqrt(pi)/2 * (exp(-2)+3/4).

This follows by Parseval and (Ez)^2 exp(-2Ez)<=exp(-2), including both
normal and tangential gradients, with |eta|<=1. The coefficient is
independent of k, y-mode count and T. Filtering, box restriction and
exact orthogonal projection cannot increase the Gaussian y norm,
which is 1/(2*sqrt(pi)*ell). Both-cap source mass is less than261.
Consequently

    |omitted response for |k|>K|
      <= 261*Cstar/(2*ell^2) * erfc(ell*K).

This bounds the exact source/integral tail, not numerical projection
or quadrature errors. The previously derived radial integration tail
remains valid. No y-wall removal or entropy coefficient follows.

Hypatia independently checked Fourier normalization, phase cancellation,
both-cap factor and tail algebra. Next freeze quadratures/refinements
and test this against increasing finite x boxes without fitting.
