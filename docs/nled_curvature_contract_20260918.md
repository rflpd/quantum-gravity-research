# Frozen batch: magnetic RN curvature/gradient action audit

This batch advances the omitted-heavy-field gate, before the unimplemented
cross-scattering identity. It does not extend the scattering parameter scan.
It evaluates the COMPLETE leading-curvature/two-gradient spinor integrand
of Bastianelli/Davila/Schubert0812.4849v1 Eq4.6 on Euclidean magnetic RN.
The retained PDF SHA256 is
c0ba0b57f459cd03fa9ec36234e58e64acd214ab570d577806307b01cbf66071.
Eq4.6 was checked against the rendered PDF page19; Green functions are
Appendix B.3/B.4, weak-field calibration is Eq5.1. Charge is absorbed in F.
Primary source: https://arxiv.org/abs/0812.4849v1 .

## Scope and conventions

Rplus=1, f=1-(1+eta)/r+eta/r^2. Use orthonormal Euclidean frame
(tau,r,theta,phi), F23=chi_h/r^2 in units of m^2. Riemann convention
[nabla_mu,nabla_nu]V^lambda=R_mu nu ^lambda _rho V^rho, R>0 on spheres.
The frame is defined only at r>1. No coordinate-frequency horizon cutoff.
Classical RN is the leading background; substituting loop-corrected f in
this one-loop insertion would change higher orders. mRplus=1000.

Retain ALL terms: F second derivatives, Ricci, F-Riemann, remaining
Riemann contractions, and the complete F-gradient squared worldline
integral. In particular the middle gradient product is dB*B*dB, not
dB*dB*dB. Delta(0) cancellations are performed as in the source.
The field is not covariantly constant, even for a flat monopole field.

With t=m^2 T use R/m^2, nabla F/m^3, nabla nabla F/m^4 and F/m^2.
The determinant is z*coth(z), z=t*chi_h/r^2. The background-density
insertion is -1/(8*pi^2) integral exp(-t)*det*correction/t^3 dt.
R=0 on RN, so the field-independent Newton term -t R/12 vanishes.
This is the local string-inspired (SI) density; total derivatives mean
it need not equal the Drummond-Hathrell local density pointwise.

## Checks and frozen numerical settings

1. Rational frame tensors and independent coordinate-Christoffel tensors
   at eta1/2, r3/2,3,10, and a holdout eta1/3,r7/4. Geometry max error
   <1e-25 at 50 digits. Bianchi, Ricci, divergence and Appendix A.3-A.5
   identities checked. The exact gradient norm is12*f*B^2/r^2.
2. Weak-field integrand at chi_h=1e-5, t=0.7,1.3 reproduces Eq5.1
   coefficient within relative1e-8. The coefficient is
   -R F^2/72+RicciFF/180+RiemannFF/36-D^2/180+F box F/36.
   No coefficients fitted to this check. Check B.12 Green-function series,
   Green-function exchange symmetry, and direct vs projected contractions.
3. Actual density cases: eta1/2, radii1.5,3,10, chi_h0.01,1,100.
   50-digit arithmetic; t Gauss-Legendre orders24/40 over panels
   [0,0.001,0.01,0.1,1,10,40,80]. u orders24/40 over [0,1] with
   additional breakpoints1/z,10/z and their reflections when interior.
   All integrand pieces retained separately. Tail control80..120 at order40.
   Compare orders with relative tolerance1e-6 using total absolute piece
   magnitude as scale. Tail contribution <1e-20 of that scale. These are
   empirical integration controls, NOT rigorous quadrature/tail bounds.
4. Compute the standard subtracted magnetic Euler-Heisenberg density only
   as context. Ratio of local densities is not an operator/remainder bound.
   Negative control deletes derivative terms and records the change.
   Test exact mRplus^-2 scaling of the complete insertion.

Use up to9 independent single-native-thread workers, 1800s numerical wall
budget, 10MB derived ceiling, 100GiB disk reserve. No new downloads,
installs, paid jobs, outreach or deletion. Counted acquisition remains
2,181,846,815bytes. Preserve failures, exact scientific replay and tests.

## Limits on interpretation

This is background action calibration, not a scattering prediction.
Full two-invariant off-background variation, metric/gauge mixed Hessian,
kinetic and background shifts, order reduction, boundary terms, horizon
matching, omitted higher derivatives/curvatures/loops and pure-gravity
coefficients remain open. Euclidean local evaluation does not calculate
retarded propagation, quantum-state dependence or black-hole lifetime.
Do not use the density ratio to certify the earlier0.004883 absorption
contrast. No observation, novelty, quantum-gravity evidence or final theory
is claimed. All such validation fields remain null/false in the ledger.
