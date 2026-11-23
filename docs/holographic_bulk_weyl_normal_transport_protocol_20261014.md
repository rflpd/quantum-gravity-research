# Normal Field Under Boundary Weyl Transport

In a Fefferman-Graham collar, use the infinitesimal bulk pullback
xi^z=-z sigma(x), xi^i=z^2 partial_i sigma/2. It gives
delta g_zz=delta g_zi=0 and delta g_ij=2sigma delta_ij/z^2+partial_i partial_j sigma.
The boundary metric is generally curved when Delta sigma is nonzero.
For a minimal scalar phi=sqrt(z)psi, pull back the physical scalar:

    delta psi=-sigma psi/2-z sigma psi_z+z^2 partial_i sigma partial_i psi/2.

At a normalizable boundary, psi=z beta+..., so the extrapolated O has
delta O=-3sigma O/2. At finite exponential radial smear, additional
radial-scale and tangential-gradient terms survive. For sine modes
sqrt(2/pi) sin(pz) exp(ik.x), define t=ep and

    B=2p/(1+t^2), A=B[-3/2+2t^2/(1+t^2)],
    D=2e^2 p(3-t^2)/(1+t^2)^3.

The source Fourier sigma_Q maps k to k+Q with amplitude A-Q.k D.
Compute the covariance response by direct radial spectral integration,
including both legs and half-density factors. Compare to its independently
reduced rational formula. Test two noncollinear momentum pairs and
e=.08,.04,.02,.01; relative spectral discrepancy<1e-8, smaller primary-law
error at smallest e, error>1% at largest e, gradient term magnitude>1e-3.
These last controls detect terms that cannot be dropped at finite smear.

The uncut PBH vector is used algebraically at all z for the exponential
integrals. Its global coordinate/gauge domain has NOT been established.
This is a formal-extension calculation, not yet physical finite-smear
transport in a selected filling. A collar-supported smear or controlled
radial extension must resolve that gap. Tests cover local FG components,
radial mode amplitudes, and the independent gradient integral. They do not
establish counterterm locality or the full distributional Weyl identity.
