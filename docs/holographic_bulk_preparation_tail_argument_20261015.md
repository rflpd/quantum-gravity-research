# Actual Preparation Tensor and Corrected Trace Equation

## Radial moments

Use the existing fixed-g0 geodesic extension, compact w(r), N=sqrt(2pi),
minimal mass squared=-3/4. For each boundary source f_b=chi H delta_b,
write psi_b=P(r,D)f_b and L_b=sqrt(r)psi_b. Both caps and their original
source weights are included. Define Fourier multipliers

    U(z,k)=integral_z^R w'(r)[r P_r(r,k)+P(r,k)/2]dr
    V(z,k)=integral_z^R w'(r)P(r,k)dr
    W(z,k)=integral_z^R (r^2-z^2)w'(r)P(r,k)dr.

Swapping the operator-vertex tails with the connected contractions yields
the covariant, lambda-stripped preparation stress:

    Tprep_zz=-sqrt(2)N sum_b weight_b {
        f_b U f_b + (1/2)div[f_b grad(W f_b)] }
    Tprep_zi=-sqrt(2)N z sum_b weight_b f_b partial_i(V f_b)
    Tprep_ij=0.

Here U f_b means applying the Fourier multiplier, not pointwise multiplication
by a scalar. Differentiate quadratic products via their individual legs,
as established by the aliasing audit. This constructs the actual tensor,
not only its divergence. It is tied to the declared extension, not every
possible off-background definition of the regulated operator.

The z=0 calculation returns the finite limit of Tzz and of Tzi/z. It is
NOT evaluating a bulk tensor at the conformal boundary. At finite spatial
bandlimit, P(r,k)=O(r) as r->0, P_r finite; all three radial moments converge.
Consequently Tzz=O(1), Tzi=O(z), trace(Tprep)=z^2 Tzz=O(z^2).
All moments vanish exactly at z=R. For z>R the preparation tensor is zero,
by its compact upper-support definition. These are local endpoint facts,
not a proof of global filling/domain compatibility or a UV continuum limit.

## Trace correction that must not be omitted

The older cap trace formula in holographic_bulk_cap_constraint_results_20261013.md
assumes each scalar leg solves the HOMOGENEOUS KG equation. Compact normal
smearing instead gives, inside the radial support,

    j_b=(Box-m^2)L_b=N z^(5/2)w'(z)f_b.

Let c=-sqrt(2), S=c sum_b weight_b L_b^2, and
C=c sum_b weight_b L_b j_b. The exact minimal scalar identity is

    tau_bulk=-(Box-3)S/4 + C/2
    C/2=-sqrt(2)N z^3 w'(z) sum_b weight_b f_b(P f_b)/2.

This follows by expanding Box(L^2)=2(grad L)^2+2L Box L and using
tr T[L]=-(grad L)^2/2-3m^2 L^2/2. It does not assume on-shell homogeneity.
The full trace includes the explicit preparation tensor:

    tau_total=-(Box-3)S/4 + C/2 + z^2 Tprep_zz.

For h_conf=2 psi_metric g and tr E[h_conf]=2(Box-3)psi_metric,
the trace equation therefore requires

    psi_metric=-pi G S + psi_extra
    (Box-3)psi_extra=4pi G [C/2 + z^2 Tprep_zz].

Do not reuse psi_metric=-pi G S as the complete particular solution for
this regulated source. Do not add an extra physical trace a second time
through the auxiliary TT projector. The old homogeneous-leg result is
retained with its actual domain of validity; it has not been disproven.

At fixed bandlimit C/2=O(z^4), whereas the preparation trace is generically
O(z^2). If Tprep_zz tends to B(X), the leading particular solution is
psi_extra=-(4pi G/3)B(X)z^2, since (Box-3)z^2=-3z^2 at leading order.
Thus this leading trace term can leave the leading boundary metric fixed;
it is not by itself evidence that the complete metric is in the accepted
regular domain. Homogeneous solutions and the filling remain to be fixed.

## Numerical protocol

Actual source8, spatial129, length10, compact epsilon.04,R.4, inner radial
order36; outer tail orders24/36. Compute all three scaled tensor fields at
z=0,.03,.16,.28, plus C/2 and their extra-trace combination. Require maximum
tensor refinement below1e-6; retain complete fields and failures.

Check the actual tensor divergence with radial steps1e-5/5e-6 at three
positive depths. Use product-rule spatial divergence, not aliased stress
derivatives or the desired Ward identity. Compare all components against
sqrt(2)z^5 A/2 with a1e-6 threshold. The scalar-stress cancellation was
separately measured in the earlier dealiased calculation.

Source/domain/spatial/regulator convergence are NOT asserted here. Before
the metric solve, qualify these sources under the fixed leading metric
and vacuum filling used by the accepted inverse; a finite computational
torus is not permission to change the physical filling. Then solve the
corrected physical trace and TT remainder once, before entropy assembly.
