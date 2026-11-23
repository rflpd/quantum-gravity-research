# Euclidean source map and pair amplitude restrictions

October 1, 2026. Leading free-field derivation for the fixed source in the
[protocol](holographic_bulk_source_protocol_20261001.md). This moves from
arbitrary finite matrices to an explicit admissible smooth source tangent,
but does not yet identify its interval reduction with the affine target.

## Boundary and bulk normalization

The cylinder two-point function factors as
exp(-Delta T)(1-exp(-T+i phi))^(-Delta)
times (1-exp(-T-i phi))^(-Delta). Expanding each binomial gives one-particle
energy Delta+p+q, spin p-q and positive coefficient
c_pq=sqrt((Delta)_p(Delta)_q/(p!q!)). It fixes the primary amplitude c_00=1.

Independently, the global-AdS radial Klein-Gordon equation has the Jacobi
modes specified in the protocol. With u=sin^2(chi), its norm measure is
tan(chi)dchi=du/[2(1-u)]. Jacobi orthogonality yields the stated N_nl.
The boundary value P_n^(l,Delta-1)(-1)=(-1)^n(Delta)_n/n!, combined with
the mode's phase, gives sqrt(2pi) times the boundary radial coefficient
equal to c_(n+l,n). Thus the boundary expansion is consistent with the
canonically normalized real bulk field, not an independently chosen scale.

## Source to ket tangent

The first derivative of the normalized ket is
-integral_(tau<0) d tau d phi J(tau,phi) T2(tau,phi)|0>.
Normal ordering removes its vacuum component, so first-order normalization
does not change it. Only the creation-creation term acts on vacuum. With
T2=:O^2:/sqrt(2) and |psi_1>=(1/2)sum K_ab a_a^dagger a_b^dagger|0>,
the ordered pair sum gives K_ab=-sqrt(2)c_a c_b times the Fourier-Laplace
moment of J at the pair's total energy and angular momentum. This factor
must not be inferred from a distinguishable-particle calculation.

Uniform J=j/(2pi) imposes ell_a+ell_b=0. For s=-tau-gap, its remaining
moment is exp(-E gap) integral_0^infinity exp(-(a+E)s-1/s) ds.
The standard defining integral for modified Bessel K gives the formula
in the protocol. Smoothness at s=0 follows because every inverse power of
s is dominated by exp(-1/s). This source is zero in a neighborhood of the
preparation slice, not a delta-function insertion on that slice.

## Norm and continuum tail

Bosonic contraction gives ||psi_1||^2=(1/2)sum_ab |K_ab|^2. With spin zero,
p_a+p_b=q_a+q_b=k and total energy 2Delta+2k. The convolution identity
sum_(p=0)^k (Delta)_p(Delta)_(k-p)/(p!(k-p)!)=(2Delta)_k/k!
gives the norm series in the protocol. It sums ALL radial and angular
pairs at each energy shell, not only l=0 modes.

For Delta=3/2, define
U_k=[(k+1)(k+2)/2]^2 exp[-2(3+2k)gap]/(a+3+2k)^2.
The true positive term is <=U_k. If partial sum ends at N, every later
ratio is bounded by eta=((N+4)/(N+2))^2 exp(-4gap). When eta<1,
the omitted norm is <=U_(N+1)/(1-eta). The actual denominator ratio only
improves this bound. For any fixed gap>0 one can choose N with eta<1;
polynomially weighted energy moments likewise converge. This proves a
finite-norm leading source tangent, independently of numerical truncation.
It does not bound an interacting order-G entropy or construct a full
finite-lambda state in the presence of composite-source UV counterterms.

The boundary route is a reflected-source integral of <T2 T2>=G_cyl^2.
Angular integration projects equal left/right descendant levels and gives
exp(-3T) sum_k binom(k+2,2)^2 exp(-2kT). Summing that geometric-polynomial
series gives F(T) in the protocol; direct angular quadrature provides a
check that does not use this mode sum. The two-source quadrature uses
F(2gap+s1+s2) and the two independent smooth profiles.

The bound for the omitted domain uses positive integrands, exp(-1/s)<=1,
and a union bound on s1>10 or s2>10. The two routes share the physical
two-point normalization, but not their integration/truncation algorithm.
Their agreement is not independent confirmation of a complete AdS/CFT model.

## Restriction and what it does not prove

For a fixed local derivative-free double trace, any source J has the same
Fourier-Laplace moment whenever two pairs have equal total energy and
angular momentum. After stripping c_a c_b, those pair coefficients are
equal. An arbitrary quadratic generator or arbitrary Gaussian purification
need not satisfy these equalities. The first batch's sandwich construction
therefore does not by itself supply a realizable source.

This is only a necessary condition on global pair amplitudes. It is not
a complete range theorem with smoothness/support constraints, nor a
no-go theorem for the affine REDUCED tangent. Partial trace loses information
and purifications are not unique. In particular, differing global parity
or global energy response cannot alone exclude one-region tangent matching.
For the pure source, the first global energy derivative is zero because
the tangent is orthogonal to the vacuum and the vacuum is an energy
eigenstate. For the affine primary mixture it is Delta. Exact equality of
the global families is thus excluded, but the original local question remains.

The selected published diagram uses the pure Euclidean-source family.
Our normalization and cylinder-to-ball source transformation must be
translated before using its coefficients. Even a successful G=0 local
match would still leave reference/tangent corrections at O(G), the common
regulator, gravitational dressing and the counterterm ledger to determine.
