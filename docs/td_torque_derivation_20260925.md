# Gaussian TD Torque-Noise Derivation

## Scope And Conventions

Conditional on the nonrelativistic least-decoherence generator audited in
`td_original_model_audit_20260925.md`. Gaussian density width sigma is a
coordinate standard deviation. Rigid-body small angular displacements about
z are assumed. This is a derivation from an existing model, not new physics.

Write physical mass density as mu_theta(x), and a(x)=d mu_theta(x)/d theta at
zero angle. Smearing both factors is equivalent to the kernel
F_sigma(r)=erf(r/(2 sigma))/r. Define

    I_sigma = integral dx dy a(x) a(y) F_sigma(|x-y|)
    D[rho] = -G I_sigma/(2 hbar) [theta,[theta,rho]].

Using Fourier convention mu_tilde(k)=integral dx exp(-ik.x) mu(x):

    I_sigma = integral d^3k/(2pi)^3 * 4pi/k^2 * exp(-sigma^2 k^2)
              * |d mu_tilde_theta(k)/d theta|^2 >= 0.

The zero-wavevector limit is integrable for finite mass and moments. For
points x_j with masses m_j, the derivative is
-i sum_j m_j k.(z_hat cross x_j) exp(-ik.x_j).
For an exactly axisymmetric continuous density, rotation leaves mu unchanged,
so a=0 and I_sigma=0. A finite discretized ring is NOT exactly this continuum.
Atomic structure and rotations away from the symmetry axis require separate
treatment; do not generalize this null to all physical rotating objects.

## Diffusion And PSD

For [theta,L]=i hbar in the local small-angle description,
[theta,[theta,L^2]]=-2 hbar^2. Therefore the dissipator gives

    d <L^2>/dt = Q_tau = G hbar I_sigma.

A classical white torque with covariance Q_tau delta(t-t') gives the same
momentum diffusion. Define the two-sided angular-frequency PSD as the Fourier
transform of that covariance: S_two(omega)=Q_tau. With variance represented
as integral S_two d omega/(2pi), the one-sided PSD is S_one=2 Q_tau. Likewise
a per-Hz one-sided PSD defined by variance=integral_0^infinity S_f df equals
2 Q_tau for white noise. State the measure; do not insert an extra 2pi.
Units of Q_tau are torque^2*time. Noise is not a coherent mean torque.

The torque budget must be compared with the SAME convention and mechanical
transfer function. No thermal subtraction or data bound is made here.

## Independent Position-Space Control

Let B(theta)=sum_ij m_i m_j F_sigma(|x_i-R_theta x_j|). Rotational invariance
makes the self overlaps equal, so the density-difference quadratic form is
2[B(0)-B(theta)] = I_sigma theta^2 + O(theta^4).
This is evaluated with 40-digit arithmetic separately from Fourier integration.
For a single point at cylindrical radius b,

    I_sigma = m^2 b^2/(6 sqrt(pi) sigma^3).

It also follows from the existing small-separation decoherence formula with
branch distance 2b sin(theta/2), which fixes the factor of two in the generator.

Fixed dimensionless checks (sigma=1, arbitrary consistent mass/length units):
one point at radius1, one point on the axis, two asymmetric points. Fourier
integration uses Gauss-Legendre radial/polar and periodic azimuth quadrature,
q=k sigma in [0,9], orders24/40. Position differences at .001 and .0005 radians
use Richardson extrapolation. These smooth small fixtures do not validate
high-frequency wedge integration or atomic-scale continuum approximations.

## Primary Comparison

The PDF of https://arxiv.org/pdf/2402.13057v2 was inspected: p2 Eq2 likewise
uses an angular double commutator; its PSD definition is a two-sided Fourier
transform. Its CSL density kernel is not the inverse-k-squared TD kernel.
We do not copy its bound or normalization. The document's printed date is
19 June 2024; the arXiv v2 submission is 18 June 2024, not the HTML render date.

Next: verify noise PSD and mechanical-loss convention against the Lee thesis
noise chapter; then decide if its published total-noise information can support
even a conservative model-specific budget. No force replay is reopened.
