# Fixed-boundary normal-jet diagnostic

Prospective independent probe of the linear variational principle, not
another on-shell covariance check. Keep wall zeta=.04 and induced metric
fixed; vary g=z^-2[dz^2+exp(2epsilon*a(z))*delta_ij dx^i dx^j], with
a(z)=kappa*(z-zeta)*exp(-beta*(z-zeta)), kappa1,beta3. This is a smooth
off-shell collar perturbation, not an Einstein family. Delta K=-2zeta*kappa
while intrinsic boundary curvature and metric variation vanish.

For the same minimal scalar and phi=sqrt(z)*psi, scalar CT cancels the
integration-by-parts endpoint and the action derivative is
integral[a*(psi_z)^2-a'*psi^2/(2z)]. The Born DN variation at momentum r is

    d(r)=integral_0^infinity exp(-2r*s)
              [2*a(zeta+s)*r^2-a'(zeta+s)/(zeta+s)] ds
        =kappa*[2r^2/q^2-(1+beta*zeta)*exp(q*zeta)*E1(q*zeta)+beta/q],
    q=2r+beta.

After subtracting the declared radial contact, the covariance finite part
is -2pi*DN. Heat and boundary normalization do not vary in this probe.
At large r, d(r)=kappa/2+c1/r+O(r^-2), c1=-kappa*(beta+1/zeta)/2.
The plane trace per source mass therefore has

    F'=kappa/(8pi*ell^2)-kappa*(beta+1/zeta)/(8sqrt(pi)*ell)+O(log ell).

The old graph K counterterm cancels the first term, but its remaining
intrinsic/log terms have zero variation in this uniform fixed-metric
probe. A nonzero ell^-1 remainder diagnoses missing off-shell information;
it is not a physical anomaly or evidence against GR.

Verify d(r) against independent radial quadrature at r1,3,10,100 (<1e-9
absolute normalized by max(1,|d|)). Independently solve the exact warped
scalar ODE at r1,3,10 and epsilon +/- .001,+/- .0005. Boundary psi(0)=1,
psi'(L)+r*psi(L)=0 at L=max(12,20/r); the collar tail is exponentially
small there. BVP tolerance1e-10, finite derivative discrepancy<1e-5
relative to max(1,|d|). Record solver success explicitly.

Trace residual: ell .001,.0003,.0001,.00003,.00001. Integrate the
leading-subtracted integrand directly to avoid subtracting ell^-2 totals.
Require finest ell*(F'-leading) within1% of the analytic nonzero ell^-1
coefficient and monotonically decreasing coefficient error. No fitted
finite counterterm. This tests old-counterterm incompleteness only in
this off-shell extension; no complete replacement action is claimed.
