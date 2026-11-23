# Boundary completion and the surviving collar

The interior bridge is verified, but R0 alone changes the boundary metric.
This follow-up records analytically checked completion coefficients and
the remaining tests. It is not a completed physical state identification.

## Specified finite parts

With p=|P| and the existing Fourier convention,

    Fhat=pi*p^2*z*K2(pz)*Jhat/4,
    Ahat=pi*p/4*[2K1(pz)-integral_pz^infinity K0(u)du]*Jhat,
    A_FP=lim_z->0[A-pi*J/(2z)],
    A_FP_hat=-pi^2*p*Jhat/8,
    B0hat=3pi^2*Jhat/(8p).

The A identity follows from K2=-2K1'-K0. Integrating the standard
positive integral representation of K0 gives integral K0=pi/2;
similarly integral u^2*K2=3pi/2. The 1/p multiplier is locally
integrable in two momentum dimensions. Across source support these are
distributional definitions, not the divergent ordinary boundary kernels.

For C=3G/sqrt(2), choose the compensating radial-gauge vector with

    sigma_b=-C*A_FP/2,
    epsilon_b=-C*grad B0/4,
    sigma_b_hat=C*pi^2*p*Jhat/16,
    epsilon_b_hat_i=-3i*C*pi^2*P_i*Jhat/(32p).

Its boundary compact Lie tensor is minus
q0=-C*A_FP*I+(C/2)Hess B0. These coefficients agree with the independently
derived outer finite terms, without fitting.

## The normalizable difference, not normalizable source metrics

The source expansions in the interior bridge argument give, for
gamma=eta+(C/2)grad F+xi_b in a collar where the cutoff is1,

    gamma^z=O(z^4 |log z|),
    gamma^i=(2Cb/3)*z^3*partial_i Delta J+O(z^5 |log z|), b=pi/8.

These are CONTRAVARIANT coordinate components. The compact gauge-tensor
components are O(z^3|log z|) normal, O(z^2) mixed and O(z^3|log z|)
tangential, with corresponding differentiated control. For smooth compact
J these give local tensor-H1 integrability near the conformal boundary.
The sourced metric itself retains its known non-H1 leading data; only
the difference is normalizable. Internal reviewer Banach independently
checked these coefficients and the cancellation, not a global charge theorem.

## Match the regulated family without changing its wall data

At zeta=0, exact scaling relates the prior small-momentum coefficients
to the fixed-momentum ell->0 limit. The local divergent outer coefficient is

    sigma_div=-G*pi*sqrt(pi)*J/(2sqrt(2)*ell).

After it is separated, the finite outer vector tends to xi_b. This uses
wall removal first at fixed ell. An unrestricted joint limit can retain
the zeta/ell^2 term, so its order cannot be omitted. Actual-source
multiplier convergence still needs the relevant domination estimates,
especially for derivatives and boundary pairings.

At FINITE positive regulators write the exact outer vector as
xi_ell,zeta=xi_div+xi_rem. Instead of subtracting xi_div from the metric,
replace its cutoff patch by

    Lie_(chi_ell*xi_div+chi*xi_rem) g.

Both cutoffs equal1 in a wall collar; chi_ell has shrinking radial support,
while chi retains fixed support. The change from the old patch is the
FULL Lie derivative of (chi_ell-chi)*xi_div, zero throughout a wall collar.
It preserves every wall jet at finite regulators and lies in the already
controlled homogeneous gauge class. Keep all cutoff-derivative normal
components. Crucially xi_rem must be the exact regulated remainder, not
its limit xi_b substituted early.

The shrinking term disappears on compact interior sets but need not
disappear in weighted norms or boundary-sensitive action pairings. Thus
this construction is not permission to erase its contact contribution.

## Next tests and unchanged endpoint

1. Verify the Bessel finite parts and outer finite-limit matching
   independently, with actual-source derivative control and explicit order
   of regulator removal. Keep the local divergent term in the record.
2. Evaluate the shrinking collar against the boundary-normal-jet probes
   in the common gravitational/scalar action scheme. Determine its
   distributional contribution, including the source/reference contacts,
   rather than dropping it because it vanishes pointwise in the interior.
3. Audit global admissibility and the actual modular/QES surface current
   for the resulting metric map. Only then identify the published mixed
   response and assemble the unchanged full order-G entropy ledger.

The analytic follow-up review supports this route. It does not supply
the unevaluated collar functional, full physical charges, or the target
entropy correction. No independent numerical finite-part production run
has yet been performed for this follow-up.
