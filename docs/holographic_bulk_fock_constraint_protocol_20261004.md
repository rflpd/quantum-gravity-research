# Scalar Pair Matrix Elements and Metric Constraints

October 4, 2026. Prospective next physical-field test. The previous turn
was verified progress: actual-source metric constraints and a global
one-graviton selection rule, not an identification of the physical cut.

## Independent Route

Use canonical real scalar modes from the frozen source derivation,
Delta=3/2, m^2=-3/4, energy omega=Delta+p+q, spin ell=p-q,
n=min(p,q). Radial modes have the existing Jacobi normalization and phase.
Use the ACTUAL compact-source Laplace moment M(E), not the earlier
noncompact Bessel moment. The ket tangent is

    |psi1> = (1/2) sum_ab K_ab a_a^dagger a_b^dagger |0>,
    K_ab = -sqrt(2) c_a c_b M(omega_a+omega_b) delta_(ell_a+ell_b,0).

For the canonical vacuum-normal-ordered stress tensor, its aa coefficient
is S_ab(u,v)=sym(du dv)-g_ab[(du.dv)+m^2 uv]/2. Hence the linear ket+bra
response is 2 Re sum_ordered K_ab S_ab. Do not insert a further identical-
particle factor. This construction must NOT call the auxiliary Hessian
formula H[F] to generate its stress.

At shell k, enumerate p,q=0..k and partner (k-p,k-q). Include every radial
and angular pair, not merely ell=0 modes. Independently check
delta<:phi^2:>=-F_J/(sqrt(2) pi). Compare the stress with the previously
fixed kappa H[F_J]/(16pi), kappa=-3/sqrt(2).

## Operator Constraints and Controls

In the angularly averaged sector define the leading matter-dependent
metric coefficient C[T] by regular-center/fixed-boundary-clock constraints:

    a(t,r) = -16pi integral_0^r ds s T_tt/A,
    b(t,r) = -8pi integral_r^infinity ds s (T_rr+T_tt/A^2),
    C_rr = -a/A^2, C_tt = -a-2A b, A=1+r^2.

This is an operator-valued-distribution statement on a specified free
matter domain, not the full nonlinear metric or a globally local gauge-
invariant observable. Test finite vacuum-pair matrix elements and the
smooth prepared tangent. Renormalized vacuum-normal-ordering is fixed
only at this leading order.

The total operator mass obeys a(infinity)=-8 H_free. Its vacuum-pair
matrix elements vanish, but the one-particle diagonal matrix element
must give -8 omega. Check this positive-energy counterexample separately.
It prevents promoting the actual tangent's zero energy derivative to an
operator identity or discarding the matter constraint sector.

## Frozen Numerical Gates

Use the same12 points t=0,.17,.3 and r=.2,.8,2,5. Record pair-shell
cutoffs8,16,24,32; require24-to32 stress change below1e-8 and independent
full-source stress/phi-square agreement below1e-8. Compare radial metric
integrals with the frozen areal response below1e-7. Refine radial64/96 and
source64/96 independently below1e-7. Use norm denominators with1e-12 floor.
One-particle energy controls (n,ell)=(0,0),(1,0),(0,1),(1,2) must agree
with omega below1e-9; diagonal number states are not the source tangent.
Keep negative controls for a missing bra factor and missing ell!=0 pairs.
Source preparation is gapped; shell refinement is not a certified bound
on an interacting entropy. Any failed gates remain recorded.

Parallelize independent points up to28workers, BLAS1. No old report,
source, protocol or review is to be overwritten. Independent internal
review addresses normalization, domain and the paper's actual operator
identification, not a duplicate numerical implementation.

## Decision and Scope

If successful, this identifies the constrained leading metric matrix
element in the actual matter tangent, rather than only solving for an
abstract conserved H source. It still does not supply the full graviton
two-point function, off-shell diagram, SK initial interaction terms,
surface charge, order-G state map or full entropy sum. Use the review to
choose the smallest next missing physical-field equality; do not claim
the published diagram reproduced by this matrix-element test alone.
