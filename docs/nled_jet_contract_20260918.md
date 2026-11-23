# Frozen batch: off-background curvature action and mixed local Hessian

Previous batch: PROGRESS, background only. This batch implements the same
Bastianelli/Davila/Schubert0812.4849v1 Eq4.6 on general local metric/gauge
jets, instead of restricting to the magnetic slice before varying.
Primary source https://arxiv.org/abs/0812.4849v1, retained PDF and accepted
magnetic evaluator are hash-pinned dependencies. No acquisition needed.

## Algebra and scope

Input: positive Euclidean g_ab, its first/two coordinate derivatives, and
first/second/third derivatives of A_a. Construct F=dA, covariant D=nabla F,
H=nabla nabla F and Riemann from these actual jets. This enforces the field
Bianchi and derivative-commutator constraints. Transform all lower-index
tensors to an orthonormal frame via Cholesky. No metric dependence or field
derivative group in Eq4.6 may be dropped.

Use full4x4 field matrix functions. A real Euclidean antisymmetric F has
two skew frequencies. Spectral projectors evaluate both blocks, including
zero-frequency removable limits and exact equal-frequency values. This
is not a Lorentzian electric-field pole prescription. Small-frequency
Bernoulli/Euler expansions prevent cancellation during differentiation.
Check against direct matrix-exponential source formulas when F is invertible.

Remove the field-independent Newton insertion only: the renormalized
proper-time kernel is det*correction+t*R/12. Include sqrt(det(g)) when
differentiating its local coordinate density. This corresponds to keeping
the renormalized Einstein coefficient fixed, not setting unknown R^2 or
higher pure-gravity coefficients to zero. mRplus1000 throughout the pilot.

Base jets: Euclidean RN at r1.5,theta=pi/2,eta1/2, A_phi=-chi_h*cos(theta).
The equatorial Taylor coefficients are implemented analytically. Three
independent perturbation amplitudes are varied BEFORE evaluation:

1. Radial electric direction: delta A_tau=r0^2/r, giving delta F_tau r=1
   at the point. This is a local calibration direction, not an ell2 wave.
2. Transverse gauge direction: delta A_phi=r0*sin(k.x+phase), with
   sin(phase)=4/5,cos(phase)=3/5, physical Euclidean k=(1/2,1/3,2/5,0).
3. Metric shear: delta g_tau theta=sqrt(f0)*r0*sin(k.x+phase), symmetric.
   Coordinate momenta use the UNPERTURBED coframe; perturbations remain
   fixed coordinate functions as amplitudes vary. No hidden amplitude-
   dependent redefinition of k or polarization.

These directions include both field invariants and a genuine mixed
metric/gauge block. They do NOT span the full ell2 quadratic action.

## Frozen checks and resources

- Reproduce magnetic F,D,H,R and full kernel from the accepted evaluator.
- Generic weak-field kernel reproduces all Eq5.1 contractions after
  scaling every gauge jet by1e-5, to relative1e-8. Explicitly check the
  SI/DH total-divergence identities using the computed D,H,R tensors.
- Pure-gradient gauge additions leave F,D,H and the action unchanged.
  A volume-preserving linear-coordinate shear transforms ALL jets;
  local density and its gauge derivatives must be invariant. Do not
  call this a complete arbitrary-diffeomorphism Ward proof.
- Check field-matrix functions against direct matrix formulas, rank-two
  magnetic reduction, and orthogonal covariance to1e-30 at50 digits.
- Mixed Hessian pilot: chi_h0.01/100, t0.7/1.3, six upper-triangle entries
  for each3x3 matrix.50 digits, amplitude steps0.002,0.001,0.0005,
  central diagonal/mixed differences, two successive Richardson estimates.
  Worldline u quadrature orders24/40 with1/z,10/z endpoint subdivisions
  for both frequencies. Compare estimates and orders to relative1e-7
  with entry scale max(abs(reference),t^3/(mRplus)^2*1e-6).
  Record unresolved small entries instead of treating numerical noise as
  a signal. No fitting of coefficients, clipping or post-hoc tolerance change.
- Independent mpmath differentiation and direct tensor-contraction controls
  on selected holdouts; primitive-jet geometry tests independent of the
  spectral matrix-function tests. Preserve failed runs and amendments.

Up to24 actual single-native-thread workers,1800s wall budget,20MB derived
ceiling,100GiB disk reserve. No downloads, installation, paid jobs, author
code, observations, outreach or deletion. Counted acquisition remains
2,181,846,815bytes. Exact replay and full main tests required.

## Interpretation gate

Output is a mixed local PROPER-TIME KERNEL Hessian, not the integrated
Lorentzian action, dispersion relation, complete wave operator or scattering
correction. Proper-time integration, full mode projection, background shifts,
order reduction, horizon/flux matching and all omitted EFT remainders remain
necessary. Density ratios still cannot certify earlier absorption results.
Do not confuse implementation of known one-loop physics with a discovery,
observation, quantum-gravity evidence or a unique final theory.
