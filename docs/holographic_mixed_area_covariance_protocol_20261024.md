# Prospective mixed-area covariance protocol

2026-10-24. Freeze this file, argument and implementation before execution.
Output data/derived/holographic-mixed-area-covariance-v1 must not exist.
Preserve failed gates and artifacts. Corrections require a new record.

Use the actual preceding wavepacket and Einstein-constraint routines:
D=1.5, alpha=pi/4, T labels0(primary),1,2,3,4, source quadrature96,
mode cutoff24. For each state evaluate five configurations:

1. Compact-theta Gauss64, radial Gauss64, modes24.
2. Compact-theta Gauss96, radial Gauss96, modes24 (reported result).
3. Proper Y Gauss96 on [0,10], radial96, modes24.
4. Proper Y Gauss128 on [0,12], radial96, modes24.
5. Compact-theta Gauss96, radial96, modes16.

All use evenness exactly and retain quadrature nodes, full-line weights,
radius, potential a and h_YY in compressed NPZ files. Use up to32processes,
one numerical-library thread each. With25jobs, at most25workers are useful.
Record source file/report hashes, runtime, environment and every case hash.
Both radial rules integrate the finite-mode polynomial exactly in exact
arithmetic; their difference mostly tests floating-point assembly.

Gates fixed before observing the new coefficients:

- Every Gamma finite and positive.
- Compact64/96 relative change below1e-8.
- Proper-Y L10 and L12 each agree with compact96 below1e-8.
- Modes16/24 relative change below1e-8 (not a rigorous tail certificate).
- Primary pointwise numerical metric versus known exact h below1e-11
  in relative Euclidean norm, and integrated exact-h versus constraint
  result below1e-11 on each grid.
- For p=.25,.5,.75 and G=.004,.002,.001, the finite two-branch diagnostic
  has negative area gap. Direct subtraction and rationalized gap agree
  within5e-6 relative (roundoff sensitive; stable form authoritative).
- Its coefficient -gap/[G p(1-p)] approaches Gamma with smallest-G
  relative discrepancy below.01. Successive halving error ratios lie
  between.35and.65. Linear Richardson extrapolation using .002,.001
  agrees within1e-5 relative.

The analytic covariance cancellation is an algebraic identity; do not
count substituting the same Gamma with opposite signs as an independent
numerical validation. Store its separate coefficients for the ledger.
Do not fit Gamma to any boundary/replica/shape result.

After run: scalar math.fsum replay of all saved quadrature contractions,
independent geometric contraction hrr(er)^2 from saved a/r/Y versus h,
and fresh hash verification. Require relative replay/geometry errors
below1e-12 and unchanged inputs. The analytic reviewer supplies a separate
exact-primary integral and scope challenge; compare its prediction in a
supplemental record without revising the frozen protocol or original run.
No external human review is implied. Finish with a ledger decision about
what remains at fixed X, not additional grids for digits.
