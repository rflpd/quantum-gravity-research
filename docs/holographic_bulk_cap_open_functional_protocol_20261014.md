# Nonzero-Join Source-Linear Cap Functional

At a fixed finite regulator and fixed coordinate integration variables,
H=[[A,B],[B^T,E]] is positive definite and S has interior support.
Set D=A^-1,K=-DB,N=E-B^TDB,c=Tr(SD),Q=K^TSK.
The exact Gaussian integral with source lambda/sqrt(2)*(x^TSx-r) has

    log Psi_lambda(phi)=-.5 log det(A+sqrt(2)*lambda*S)
      -.5 phi^T[E-B^T(A+sqrt(2)*lambda*S)^-1B]phi+lambda*r/sqrt(2),

up to a source-independent integration constant. Hence its source-linear
coefficient is F=-(c-r+phi^TQphi)/sqrt(2).

Vary H,S,r independently in seeded symmetric matrix directions, holding
nonzero phi fixed. Test analytic Fdot against a mixed central difference
of the EXACT finite-lambda integral, not merely the same expansion.
Require scaled discrepancy<1e-5. Check scalar source-linear momentum
sqrt(2)*Qphi by mixed lambda/field differences at the same tolerance.

Under phi=(I+epsilon*T)chi, test the additional Q chart terms
T^TQ+QT against the exact integral in moving coordinates. The half-density
term+.5 log det(I+epsilon*T) is lambda-independent and must not be counted
as a new source-linear term. Require the chart correction to be nonzero
in at least one case, demonstrating that it cannot generally be omitted.

Use five fixed seeds with interior dimension5,join dimension3. Test
source/reference derivatives separately. This regulated identity does
not determine an on-shell gravitational extension, canonical time
momentum, measure renormalization or contour signs for the real model.
