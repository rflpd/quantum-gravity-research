# Prospective mixed-preparation pilot

2026-10-24. Freeze this protocol, argument and script in the run receipt.
Use a new output directory and preserve any failed gates. No dense field
production and no input from the frozen replica coefficient. This tests
the leading mixed-state preparation and accounting, not full order G.

1. Smooth compact uniform angular ket B_T of the argument, Delta=1.5;
   T=0.5,1,2,3; Gauss time orders48,64,96; mode endpoints N=16,32,64.
   Retain all36 rows, coefficient arrays, fidelity/trace-distance estimate,
   analytic omitted-mode bound and quadrature weights including underflow.
   Weights must be nonnegative with positive total, not all strictly positive
   in binary64. At fixed T,N, order64/96 Zbar change must be <1e-10.
   Tail upper bound at N64 must be <1e-40 for every T.
2. Independent direct-cylinder normalization at T=0.5,1,2,3, with
   (time,angle) orders(32,64),(48,96),(64,128). Finest comparison to the
   mode route must be <1e-9 relatively. This numerical agreement is not
   an interval bound or a uniform entropy-error estimate.
3. Eight finite Schmidt systems: q=0.4,0.7, n=12,20; excitation coefficients
   (alpha,beta)=(1,0) or (sqrt(.6),sqrt(.4)(.6+.8i)). Define finite ladder
   matrices and normalized Schmidt vacuum explicitly. The truncation is
   part of these controls, not an assertion of a continuum CFT cutoff.
   Form C1=(alpha b_R^dagger+beta b_L^dagger)C0 and C2 by a second
   application. Compute exact finite Z=||C1||^2, z2=||C2||^2. Do NOT replace
   finite Z,z2 by their infinite-oscillator limits.
4. Check normalized polynomial preparation equals the affine reduced state
   and a flag purification for lambda=.01,.1,.5, relative error<1e-12.
   Verify the identity for the normalized cross-cut Hessian subtraction
   within1e-11, and retain the wrongly omitted -1/2 result as a control.
5. For h=1e-3,5e-4,2.5e-4, use central differences of direct spectral entropy
   and relative entropy on the faithful reduced states. Check affine,
   lambda-normalized linear, and the second-order cross-cut exponential
   expressed in p. The polynomial through lambda^2 suffices for derivatives
   through second order; it is not the full exponential at finite source.
   Finest scaled curvature errors must be <1e-3. Require a nonzero (>1e-3)
   predicted exponential/affine entropy-curvature difference in every case.
   Check normalization acceleration by direct density second differences,
   finest relative error<1e-4. Negative central steps are only local analytic
   extensions on the faithful reduced matrices, not positive global mixtures.
6. Save arrays and hashes. Replay R1 and R2 partial traces using scalar
   complex fsum, without BLAS contractions, for all8 finite systems;
   relative discrepancy<1e-12 and all input/array hashes unchanged.
7. Separate model review challenges the pure/mixed contour transfer and
   supplies a concrete next derivation. Parent resolves findings in a
   supplement rather than overwriting frozen scientific inputs.

Run one BLAS thread. The pilot is too small to benefit from32 processes;
the distinct contour review runs concurrently. Exact finite identities,
analytic continuum mode tail, numerical quadrature evidence and missing
gravitational terms must be reported separately.
