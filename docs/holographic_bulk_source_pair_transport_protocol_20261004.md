# Physical Pair Transport and Scale Controls

October4,2026. Supplement specified after the source-transport report
passed; no frozen artifact is changed. Verify that the logarithmic source
correction represents an admissible physical FREE scalar-pair tangent,
not only an auxiliary-primary field.

For physical one-particle coefficients c_pq at Delta_phi=3/2, total
descendant levels P=p_a+p_b,Q=q_a+q_b, and E=3+P+Q, use
K_ab^L=-sqrt(2)c_a c_b L(E,P-Q). Enumerate ordered pairs, including
identical pairs and all spins, to compare their norm (1/2)sum|K_ab|^2
with the primary-module sum
sum_PQ (3)_P(3)_Q/(P!Q!) L(3+P+Q,P-Q)^2.
The physical source correction is -K_binding times this tangent.
Check P,Q cutoffs8,16,24,32,48 and require1e-10 representation agreement.
Retain the nonzero-spin fraction, not just the spin-zero projection.

For a norm tail outside the square P,Q<=N, use its containment in
P+Q>N, |log Omega|<=C on the compact support, and
M(E)<=exp(-E/2)/(E+1). Vandermonde gives total-level weight (6)_n/n!.
Bound the omitted norm by U_(N+1)/(1-r_N), where
U_n=C^2 binom(n+5,5) exp(-(3+n))/(4+n)^2 and
r_N=exp(-1)(N+7)/(N+2)<1. Verify each positive-shell norm lies below
this bound in tested refinements. Numerical evaluation is not outward
rounding; the algebraic bound, not floating decimal endpoints, is proved.

At separated points verify symbolically the renormalized operator map:
T_plane(mu)=Omega^(-3)T_cyl(Omega mu), equivalently a primary weight D
when the same numerical mu is held in both charts. The effective cylinder
source coefficient for fixed plane source is
a1/4-K log(mu)-K log(Omega). Running J_mu with derivative K G J_mu
cancels the scale variation of the physical coupling. These controls do
not prove a chosen prescription equals the paper's unspecified finite one.

Record exclusive report, upstream hashes, focused tests and replay.
This source-induced free-pair correction is not the interacting Hamiltonian,
vacuum-reference or gravitational-dressing contribution to the full state.
