# Bilocal alternative: prospective numerical controls

Date: 2026-10-24. Freeze before execution. Read the accompanying
[argument](holographic_bilocal_state_argument_20261024.md).
Output data/derived/holographic-bilocal-state-v1; refuse overwrite.
Do not change earlier frozen source, state or production artifacts.

## Local primary field and momentum

Use Delta=1.5, f0=cos(chi)^Delta/sqrt(2pi), dSigma=sin(chi)/cos(chi)^2
dchi dphi, n^t=cos(chi). A smooth product bump is centered at
(chi,phi)=(1.1,0.1), halfwidth0.04 in both coordinates. Its factors are
exp[-1/(1-v^2)] for |v|<1 and zero outside. Normalize with dSigma.
It must satisfy sin(chi)cos(phi)>cos(pi/4) over its complete support,
placing it inside the bulk region of the saved boundary interval.

Compute A=integral g f0 dSigma and B=Delta integral g cos(chi) f0 dSigma
at tensor Gauss orders12,20,28,40. The final28/40 relative changes in A,B
must be below1e-5. These are numerical grid comparisons, not certified
continuum errors.

Use direct oscillator matrices with cutoffs5,8, Q=A(a+a^dagger),
P=iB(a^dagger-a). Compare the affine vacuum/one-particle covariance tangent
and the pure pair tangent (kappa/2)a^dagger^2|0> for kappa=1,-1,1+0.4i
against the matrices derived in the argument, to relative1e-12. Retain
all2x2 covariance matrices. At kappa1 field variances must match while
the momentum variances have opposite signs and equal magnitudes. This
is an expected rejection of the proposed same-mode state identification,
not an implementation failure. Complex kappa checks mixed correlations.

## Full reduced tangent in a finite Schmidt model

Use q=0.2,0.4,0.7 and occupation cutoffs16,32,64,96. Represent pure states
by their coefficient matrices C_RL, avoiding full tensor-product operators.
Vacuum coefficients are normalized truncated sqrt(1-q) q^(n/2).
Define b_R/L and the pair tangent exactly as in the argument.

Test two excitations: (alpha,beta)=(1,0), and
(sqrt(0.6),sqrt(0.4)*(0.6+0.8i)). Normalize the finite one-particle state
before reducing. Compare its affine reduced tangent with the right partial
trace of |dPsi><Omega|+|Omega><dPsi|. Remove any finite real vacuum
overlap from the approximate pair tangent to enforce normalization.
Report that overlap and raw one-particle norm; do not hide cutoff effects.

At each finite cutoff also construct the exact sandwich purification
Cdot=(sqrt(rho) B)/2 with B=rho^(-1/2) d rho^(-1/2). This route must
match the full reduced tangent to relative1e-12. The explicit infinite-mode
pair formula need only match at cutoff96 to relative1e-8. Retain coarse
cutoff residuals and compare the right Q/P covariances too. Deliberately
using Cdot=(sqrt(rho) conjugate(B))/2 in complex cases must give a full
tangent error greater than1e-3 at cutoff96.

For alpha1,beta0 the exact infinite-oscillator pair norm is1/(4q).
Record this at q=1e-2,1e-4,1e-6 to expose lack of a uniform q->0 bound.
Do not interpret finite Schmidt matching as an admissible continuum
boundary source or as a counterexample to spatial analytic continuation.

## Evidence and checks

Save all finite matrices needed to reproduce reduced-state comparisons
in compressed NPZ, and JSON rows with parameters, formulas, gates and
SHA256 input/output receipts. Hash script, argument and protocol before
and after execution. Record Python/NumPy versions. Replay receipts and
full partial-trace contractions from saved matrices with scalar complex
sums, requiring relative1e-12 agreement with their originally stored values.
This is an arithmetic replay, not independent physics. Original failed
gates must remain visible. No replica coefficient is an input.

An independently challenged analytic argument, not these numerical
controls, must decide the general smooth time-gapped bilocal-source claim.
All full order-G, selected-diagram and novelty claims remain false.
