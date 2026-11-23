# Prospective local state-rank pilot

Date: 2026-10-24. Fixed before numerical execution. Supplement to the
[argument](holographic_local_state_rank_argument_20261024.md).
Output: data/derived/holographic-local-state-rank-v1. Refuse overwrite.

## Scientific scope

Check the positive-source Gram matrix using the ideal G=0 kernel and
independently verify the affine/source covariance factors in a finite
Fock model. These are controls for the analytic obstruction, not a full
state reconstruction, a proof of a numerical continuum error bound, or
an entropy calculation. Do not use frozen replica targets or change any
old source/production files. Record any failed gate without tuning it away.

## Fixed input

Use source_grid(ns,2ns) from holographic_bulk_metric.py, the already fixed
compact cylinder source mapped by w=i(zeta-1)/(zeta+1). Weights integrate
the lower half-plane; bra reflection is a separate factor of two.
Delta=1.5, kernel K=[z/(z^2+(x-b)^2+tau^2)]^1.5/sqrt(2 pi).
Centers are (z,x)=(0.2,-0.12),(0.2,0),(0.2,0.12), inside the ball of
radius tan(pi/8).

Source orders: 32,48,64,96. At each use point kernels as a diagnostic,
and square-product smooth bumps of halfwidth 0.01 and 0.02. Each 1D bump
is proportional to exp[-1/(1-v^2)] for |v|<1 and zero outside, integrated
with Gauss-Legendre order 12,20,28. Normalize its quadrature weights to one.
Smearing is with dz dx; relative to the proper spatial measure the test
function includes the compensating z^2. This changes no local support.
Evaluate in small source chunks to keep peak memory modest; a 32-worker
pool would add overhead to this small pilot and is not required.

Save all source coordinates/weights, smeared kernels and full Gram matrices
in NPZ files, and a JSON report with eigenvalues, determinants, controls,
quadrature comparisons, exact parameters and SHA256 input/output receipts.
Record Python/NumPy versions. Hash the script, argument, protocol and
imported local source-module dependency chain before and after execution.

## Gates and limits

1. All source weights positive, source times negative and supports inside
   the intended domain. Every bump lies strictly inside the target ball.
2. Every three-center Gram is symmetric and numerically positive definite;
   smallest/largest eigenvalue >1e-9. This is a numerical resolution gate,
   not an interval-certified positive lower bound.
3. At source96, the smallest eigenvalues of bump orders20 and28 differ by
   <1e-5 relatively. At bump28 (and for the point diagnostic), source64
   and96 smallest eigenvalues differ by <1e-5 relatively. Source masses
   at64 and96 differ by <1e-7 relatively. Retain coarse-grid changes too.
4. A single-source-node Gram and repeated-observable Gram must each have
   only one numerically nonzero eigenvalue at threshold1e-12 of the largest.
   They prevent the rank claim being applied without its independence
   assumptions.
5. Independently compute covariance derivatives using three truncated
   oscillator modes with occupation cutoffs4 and5. Fixed real field mixing
   M=[[1,.2,.4],[.3,1,.5],[.1,-.2,.9]], normalized one-particle coefficients
   c=(1+.2i,.3-.6i,-.7+.4i). Compare against
   2 Re[(M c)(M c)^dagger], including its rank-at-most-two property.
   Source oscillator vectors V=[[1,.2,.1],[.1,1,-.2],[.3,.1,1]], weights
   (0.3,0.5,0.2), and ket tangent -sum_b w_b (V_b.a^dagger)^2|0>/sqrt(2)
   must give -2sqrt(2) M V^T diag(w) V M^T when both bra and ket are
   included. Relative matrix agreement threshold1e-12, cutoff agreement
   threshold1e-12. Deliberately using the single-ket factor must disagree
   by >0.1 relatively. These are algebra controls, not a bulk regulator.
6. Replay saved contractions independently with scalar math.fsum and compare
   at relative1e-12. Verify receipts before trusting the replay. Agreement
   is an arithmetic check, not independent physics or continuum convergence.

The analytic proof and a separate adversarial review decide the scoped
state-matching conclusion. Numerical gates alone never establish novelty,
full reduced-state agreement/disagreement at G>0 or a completed entropy.
