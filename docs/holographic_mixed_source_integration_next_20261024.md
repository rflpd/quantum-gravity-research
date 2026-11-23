# Next source-integration decision after convolution qualification

2026-10-24. The exact finite-lattice convolution now has successful
finite-case evidence and a separately reviewed mixed-precision assembly
correction. See the convolution results. It is available for bounded
pointwise pilots, with no uniform floating-error or full-source certificate.
The source-uniform exact-arithmetic Mellin/modular budget remains valid.

## Resource gate: do not expand the free quadrature to four legs

The existing free calculation's representative source grid uses16times
and24angles,384nodes per leg. Four independent legs mean384^4=
21,743,271,936tuples per modular node. At the measured approximate.1second
large-grid three-channel evaluation, even perfect32-worker scaling would
take about2.15years for ONE modular node. This is an illustrative estimate,
not a runtime prediction for a future batched/compressed implementation.
The free Wick pair reduction is not valid for the interacting correlator.
The FFT improvement by itself therefore does not qualify brute-force
source integration. Do not start that calculation.

## Smallest decision-changing mathematical task

Derive a source-smearing representation whose retained size and remainder
can be estimated BEFORE launching many four-leg values. Compare only:

1. A fixed-D global-descendant expansion of the actual wavepacket. The
   boundary coefficients and exact norm are already known; reuse them.
   Derive how the connected tree modular kernel acts on the retained
   descendants, then a bound on the omitted interacting contribution.
   A Hilbert-norm tail or the free Hessian tail alone is not a bound on
   this unbounded interacting modular observable. Any complexified-source
   Cauchy domain used for coefficients needs its own proof; the existing
   real-source disk/phase proof is not automatically that proof.
2. Positive-measure source integration or controlled compression of the
   existing four-leg kernel, using the exact bilocal normalization. Fix
   a deterministic or explicitly probabilistic error statement, including
   normalization and finite modular integration, with an evaluated sample/
   rank cost. Replicate agreement or an empirical variance alone is not
   a deterministic error certificate. Keep the explicit source dependence
   and all channels; do not reuse the free Wick factorization.

Begin with an analytic representation/error argument and a resource
estimate, not a large grid. If neither meets a practical finite budget,
record the exact obstruction and identify the smaller controlled limit
that changes the decision. A deeper T value may be a useful intermediate
check, but does not establish the result at T=1 or complete the actual
pure-source branch. Do not label a chosen easier state the completed goal.

The next numerical experiment, if justified, should have its normalization,
state, integration region, approximation/error criterion, retained size,
wrong-limit controls and failure condition fixed before evaluation.
Use the independently known primary limit as a control, never as a fit.
Pointwise estimates may be useful without a complete uniform roundoff
theorem, provided their actual evidence and missing numerical errors are
explicit; attach no total1e-8 claim to the partial analytic budget.

## Keep the physical completion requirements visible

The full primary and moving boundary tree results were completed earlier.
The finite-wavepacket source integral supplies a further boundary benchmark,
not the missing independent bulk state. A completed source integral still
would not construct the common interacting regional algebra, physical
area operator, complete regulator/gauge/counterterm/gravitational entropy
ledger or actual pure-source selected volume AND surface contribution.
Those original obligations remain part of the active goal. Further
precision on a boundary benchmark cannot be substituted for them.
