# Boundary completion finite-part verification

The previous turn verified the conditional weak contour selection. The
next physical step requires the asymptotic completion, not additional
arbitrary contour choices. Test the unresolved Bessel finite parts in
boundary_completion_next, keeping distinct the finite-heat family.

For Fourier source amplitude1 and p>0, use independent radial integrals
of K2 for A and B, versus the K1/K0 identity for A. Work at35 decimal
digits. Samples p=.5,2 and z=.08,.04,.02,.01. Frozen limits:

    AFP=-pi^2*p/8; B0=3pi^2/(8p)
    (A-pi/(2z)-AFP)/z -> pi*p^2/8
    (B-B0)/z -> -pi

The exact compensating PBH vector predicts the compact radial tensor

    qxx=C[F-A+AFP-p^2/2*(B-B0+z^2*AFP)]
    qyy=C[F-A+AFP], C=3/sqrt(2).

After removing linear z jets, (qxx,qyy)/z^2 should have limit0.
No z^2 ordinary FG stress term is predicted. This is not the full
renormalized stress functional on source support.

Gates: A identity relative error<1e-25; A and B leading-rate relative
errors at finest z<.02 and strictly decrease; compensated quadratic
residual norm decreases at each halving and finest is <.4 of coarsest.
Noncompensated boundary constant must be nonzero (>1e-4 norm).
Numerical quadrature is not proof of source-multiplier convergence.
Request independent analytic bounds and retain review limitations.

No finite-heat remainder substitution, regulator interchange, global
admissibility, physical inverse identification or QES result is licensed.
